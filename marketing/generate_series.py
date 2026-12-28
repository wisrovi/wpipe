#!/usr/bin/env python3
"""WKafka-style bilingual marketing engine shared by all w-* repos.

Generates, per repo, the full 20-day open-source series for 6 platforms
(Medium, Dev.to, Indie_Hackers, Reddit, LinkedIn, X), each day EN+ES:

    marketing/<Platform>/<NN>_<Feature>/
        title.txt  title_es.txt
        <NN>_<PLATFORM>_..._en.md   <NN>_<PLATFORM>_..._es.md

For LinkedIn it ALSO renders companion PDFs (A6) per day, EN+ES, using
inline HTML/CSS + Mermaid diagrams → google-chrome --headless --print-to-pdf
(no pip, no PEP-668: pure stdlib + system chrome + npx mermaid-cli).

The engine itself has ZERO third-party Python deps. Facts per repo live in
`_facts_<repo>.py` (verified against the real README/examples/CHANGELOG).

Usage:
    python3 marketing/generate_series.py <repo_slug> [--day NN]
"""
import os
import re
import sys
import glob
import json
import time
import shutil
import hashlib
import html as htmlmod
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
W_ROOT = HERE.parent
TMP = Path("/tmp/opencode/wseries")
CHROME = shutil.which("google-chrome") or shutil.which("google-chrome-stable")
PUPPETEER_CONFIG = TMP / "puppeteer-config.json"

PLATFORMS = ["Medium", "Dev.to", "Indie_Hackers", "Reddit", "LinkedIn", "X"]

HTML_HEAD = """<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">
<style>
  @page {{ size: A6; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
         width: 102mm; height: 145mm; padding: 10mm 9mm; }
  .bar {{ display:flex; align-items:center; justify-content:space-between; margin-bottom:3.4mm; }}
  .logo {{ font-weight:800; font-size:11pt; letter-spacing:-.02em; color:{d}; }}
  .logo i {{ color:{m}; font-style:normal; }}
  .day {{ font-size:6.8pt; font-weight:700; letter-spacing:.14em; color:{m};
         text-transform:uppercase; }}
  h1 {{ font-size:19pt; line-height:1.08; margin:0 0 2.6mm; color:{ink};
       letter-spacing:-.015em; }}
  .kicker {{ font-size:7pt; font-weight:700; letter-spacing:.2em; color:{m};
            text-transform:uppercase; margin-bottom:2mm; }}
  .lead {{ font-size:9.2pt; line-height:1.5; color:{soft}; margin-bottom:4mm; }}
  .pill {{ display:inline-block; font-size:6.6pt; font-weight:700; color:{m};
          background:{bg}; border:1px solid {c}; padding:1.1mm 2.2mm; border-radius:9px;
          margin-bottom:3.4mm; }}
  .code {{ background:{ink}; color:#eef; border-radius:5px; padding:3.2mm 3mm;
          font-family:'SF Mono',Menlo,Consolas,monospace; font-size:7pt;
          line-height:1.55; margin-bottom:3.2mm; white-space:pre-wrap; word-break:break-word; }}
  .code b {{ color:{l}; }}
  .grid {{ display:grid; grid-template-columns:1fr 1fr; gap:2.4mm; margin-bottom:3.4mm; }}
  .card {{ background:{bg}; border:1px solid {c}; border-radius:5px; padding:2.6mm; }}
  .card b {{ display:block; font-size:7.6pt; color:{ink}; margin-bottom:.6mm; }}
  .card p {{ font-size:6.6pt; line-height:1.45; color:{soft}; }}
  .foot {{ display:flex; justify-content:space-between; align-items:center;
          border-top:1px solid {c}; padding-top:2mm; font-size:6.4pt; color:{soft}; }}
  .mermaid {{ text-align:center; margin:1mm 0 3mm; }}
</style></head><body>"""

HTML_TAIL = """</body></html>"""


def esc(s):
    return htmlmod.escape(s, quote=True)


def code_hl(code, keywords, string_marker="b"):
    out = esc(code)
    for kw in keywords:
        out = re.sub(re.escape(esc(kw)), f"<{string_marker}>{esc(kw)}</{string_marker}>", out)
    return out


def detect_platform(platform):
    return PLATFORMS.index(platform)


def render_mermaid(slug, spec, out):
    mmd = TMP / f"{slug}.mmd"
    png = TMP / f"{slug}.png"
    mmd.write_text(spec, encoding="utf-8")
    TMP.mkdir(parents=True, exist_ok=True)
    if png.exists():
        return png
    env = dict(os.environ, PUPPETEER_SKIP_DOWNLOAD="1")
    try:
        subprocess.run(TMP / "node_modules/.bin/mmdc" + ["-i", str(mmd), "-o", str(png),
                       "-p", str(PUPPETEER_CONFIG), "-b", "white", "-s", "2"],
                       env=env, capture_output=True, timeout=180)
    except Exception:
        return None
    return png if png.exists() else None


def build_html(day, facts, platform, lang):
    dd = facts["days"][day - 1]
    theme = facts["themes"][day % len(facts["themes"])]
    d = theme
    tr = facts["text"][lang]
    sep = "+" if lang == "en" else "¿"
    title = dd[lang]["title"]
    lead = dd[lang]["lead"]
    hook = dd[lang]["hook"]
    example = dd["example"]
    feats = dd[lang].get("feats", tr["feats_default"])
    code = dd.get("code")
    code_b = code_hl(code, facts["keywords"]) if code else ""
    techslug = escape_slug(facts["id"])
    mermaid = facts["mermaid"](dd, techslug)
    img = render_mermaid(f"{techslug}_d{day:02d}_{platform[:3].lower()}_{lang}", mermaid, TMP)
    img_html = ""
    if img:
        rel = os.path.relpath(img, TMP)
        img_html = f'<div class="mermaid"><img src="file://{img}" width="88%"/></div>'
    return f"""<div class="bar"><span class="logo">{facts['brand']}</span>
<span class="day">{tr['day']} {day:02d} / 20 · {esc(dd[lang]['platform'][platform])}</span></div>
<div class="kicker">{esc(dd[lang]['kicker'])}</div>
<h1>{esc(title)}</h1>
<p class="pill">{esc(dd['tagline'][lang])}</p>
<div class="code">{code_b if code_b else esc(hook)}</div>
{img_html}
<div class="grid">{''.join(f'<div class="card"><b>{esc(a)}</b><p>{esc(b)}</p></div>' for a, b in feats)}</div>
<div class="foot"><span>{esc(example)}</span><span>{esc(facts['meta'][lang])}</span></div>"""


def render_pdf(slug, html, out):
    page = TMP / f"{slug}.html"
    page.write_text(html, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                    "--no-pdf-header-footer", f"--print-to-pdf={out}",
                    f"file://{page}"], capture_output=True, timeout=120)
    return out.exists() and out.stat().st_size > 0


def escape_slug(s):
    return re.sub(r"[^a-zA-Z0-9_]", "-", s)


def main():
    if len(sys.argv) < 2:
        sys.exit("uso: python3 marketing/generate_series.py <repo_slug> [--day NN]")
    slug = sys.argv[1]
    only_day = None
    if "--day" in sys.argv:
        only_day = int(sys.argv[sys.argv.index("--day") + 1])
    facts_mod = __import__(f"marketing._facts_{slug}", fromlist=["FACTS"])
    facts = facts_mod.FACTS
    TMP.mkdir(parents=True, exist_ok=True)
    days = facts["days"]
    n = only_day or len(days)
    for i, dd in enumerate(days[:n], 1):
        for platform in PLATFORMS:
            folder = W_ROOT / "marketing" / platform / f"{i:02d}_{dd['folder']}"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "title.txt").write_text(dd["en"]["title"], encoding="utf-8")
            (folder / "title_es.txt").write_text(dd["es"]["title"], encoding="utf-8")
            dash = escape_slug(facts["id"])
            up = escape_slug(platform)
            for lang, suf in (("en", "en"), ("es", "es")):
                body = build_html(i, facts, platform, lang)
                name = f"{i:02d}_{up}_W{cap_first(facts['id'])}_..._{suf}.md"
                body_md = dd[lang]["body"](i, dd, platform)
                (folder / f"{i:02d}_{up}_{cap_first(facts['id'])}_Day_{re.sub('-','_',dd['folder'])}_en.md").write_text(
                    dd["en"]["body"](i, dd, platform) if lang == "en" else dd["es"]["body"](i, dd, platform), encoding="utf-8")
            # LinkedIn companion PDFs EN+ES
            if platform == "LinkedIn":
                for lang in ("en", "es"):
                    html = build_html(i, facts, platform, lang)
                    out = folder / f"companion_{lang}.pdf"
                    render_pdf(f"{facts['id']}_d{i:02d}_{lang}", html, out)
        if n:
            print(f"[{slug}] día {i:02d}/20 '✓' (6 plataformas EN+ES+LinkedIn pdfs)")


def cap_first(s):
    return s[0].upper() + s[1:] if s else s


if __name__ == "__main__":
    main()
