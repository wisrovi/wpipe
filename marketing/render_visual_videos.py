#!/usr/bin/env python3
"""Render visual MP4 videos (16:9 YouTube & 9:16 Shorts) using Pillow + OpenCV.

Note: Rendered without audio track because ffmpeg/edge-tts are not installed
on this host. Uses crisp #0b1120/#131c33/#38bdf8/#10b981 branding.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FPS = 30

EPISODES = [
    {
        "slug": "ep01_code_first_orchestration",
        "title": "WPipe v2.2.0: Orquestacion Code-First",
        "hook": "¿Sigues levantando Redis y Celery para 5 pasos en Python?",
        "context": "cron falla sin trazabilidad. Airflow es excesivo para microservicios.",
        "code": [
            "from wpipe import Pipeline, step",
            "",
            "@step(name='extract')",
            "def extract(ctx):",
            "    return {'items': [1, 2, 3]}",
            "",
            "pipe = Pipeline(pipeline_name='etl_core')",
            "pipe.set_steps([extract])",
            "print(pipe.run({}))  # {'items': [1, 2, 3]}",
        ],
        "metric": "30 simbolos _LAZY_MAP  |  MIT  |  Python >=3.9",
        "cta": "pip install wpipe  |  github.com/wisrovi/wpipe",
    },
    {
        "slug": "ep02_parallel_3_9x_speedup",
        "title": "Aceleracion Verificada 3.9x I/O-Bound",
        "hook": "De 2.00s a 0.51s: 3.9x mas rapido sin levantar Celery",
        "context": "Multiprocessing en Python suele fallar con 'Can't pickle local object'.",
        "code": [
            "from wpipe.parallel import ExecutionMode, ParallelExecutor",
            "",
            "executor = ParallelExecutor(max_workers=4)",
            "for i in range(4):",
            "    executor.add_step(f'task_{i}', io_task, mode=ExecutionMode.IO_BOUND)",
            "results = executor.execute({})",
            "# Benchmark verificado: 2.00s -> 0.51s (3.9x speedup)",
        ],
        "metric": "3.9x Speedup Verificado  |  Fallback Proceso -> Hilo (v2.1.4)",
        "cta": "pip install wpipe  |  examples/20_benchmarks/",
    },
    {
        "slug": "ep03_sqlite_wal_checkpointing",
        "title": "SQLite WAL Thread-Safe y Checkpoints",
        "hook": "¿Cansado de 'OperationalError: database is locked'?",
        "context": "Abrir conexiones por paso anade ~300ms de sobrecoste en SQLite.",
        "code": [
            "# Pool thread-safe integrado en wpipe/__init__.py",
            "conn.execute('PRAGMA journal_mode=WAL')",
            "conn.execute('PRAGMA synchronous=OFF')",
            "conn.execute('PRAGMA busy_timeout=60000')",
            "",
            "from wpipe import CheckpointManager",
            "ckpt = CheckpointManager(checkpoint_dir='./checkpoints')",
        ],
        "metric": "~300ms -> <15ms (v2.1.2)  |  CheckpointManager",
        "cta": "pip install wpipe  |  github.com/wisrovi/wpipe",
    },
    {
        "slug": "ep04_async_fastapi_dashboard",
        "title": "PipelineAsync + Dashboard FastAPI",
        "hook": "Orquesta flujos async en FastAPI sin bloquear el event loop",
        "context": "Paridad 100% sincrona/asincrona + observabilidad local sin SaaS.",
        "code": [
            "from wpipe import PipelineAsync, step, start_dashboard",
            "",
            "@step(name='async_fetch')",
            "async def async_fetch(ctx):",
            "    return {'fetched': True}",
            "",
            "pipe = PipelineAsync(pipeline_name='api_flow')",
            "pipe.set_steps([async_fetch])",
        ],
        "metric": "PipelineAsync + FastAPI  |  PipelineExporter JSON/CSV",
        "cta": "pip install wpipe  |  github.com/wisrovi/wpipe",
    },
]


def load_font(size: int, mono: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"]
        if mono
        else ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap_text(text: str, font, max_width: int, draw: ImageDraw.ImageDraw) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textlength(test, font=font) <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_episode(ep: dict, width: int, height: int, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    is_shorts = height > width
    scale = 1.0 if not is_shorts else 0.92

    f_badge = load_font(int(26 * scale))
    f_title = load_font(int(52 * scale))
    f_sub = load_font(int(34 * scale))
    f_code = load_font(int(25 * scale), mono=True)
    f_cap = load_font(int(30 * scale))

    # 4 Acts: Hook (0-3s), Context (3-7s), Demo (7-17s), CTA (17-22s) => 22s @ 30fps = 660 frames
    total_sec = 22
    total_frames = total_sec * FPS

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(out_path), fourcc, FPS, (width, height))

    pad = int(width * 0.06)
    code_str = "\n".join(ep["code"])

    for frame_idx in range(total_frames):
        t = frame_idx / FPS
        img = Image.new("RGB", (width, height), "#0b1120")
        draw = ImageDraw.Draw(img)

        # Header bar
        draw.rectangle([0, 0, width, 90], fill="#131c33")
        draw.text((pad, 28), "WPipe v2.2.0  |  Zero-Broker Python Orchestration", font=f_badge, fill="#38bdf8")

        # Progress bar
        prog_w = int((frame_idx / max(total_frames - 1, 1)) * width)
        draw.rectangle([0, 86, prog_w, 92], fill="#10b981")

        y = 140
        if t < 3.0:
            act_label = "ACTO 1  |  HOOK"
            headline = ep["hook"]
            accent = "#38bdf8"
        elif t < 7.0:
            act_label = "ACTO 2  |  CONTEXTO"
            headline = ep["context"]
            accent = "#6366f1"
        elif t < 17.0:
            act_label = "ACTO 3  |  DEMO & METRICAS"
            headline = ep["title"]
            accent = "#10b981"
        else:
            act_label = "ACTO 4  |  PRUEBA EN 10 SEGUNDOS"
            headline = ep["cta"]
            accent = "#38bdf8"

        draw.text((pad, y), act_label, font=f_badge, fill=accent)
        y += 48
        for line in wrap_text(headline, f_title, width - 2 * pad, draw):
            draw.text((pad, y), line, font=f_title, fill="#f8fafc")
            y += int(64 * scale)

        y += 24
        if 7.0 <= t < 17.0:
            # Progressive typing effect inside code card
            frac = min(1.0, (t - 7.0) / 7.5)
            visible_chars = max(1, int(len(code_str) * frac))
            snippet = code_str[:visible_chars]
            box_h = int(height * (0.42 if not is_shorts else 0.36))
            draw.rounded_rectangle([pad, y, width - pad, y + box_h], radius=16, fill="#020617", outline="#38bdf8", width=2)
            cy = y + 26
            for cline in snippet.split("\n"):
                draw.text((pad + 24, cy), cline, font=f_code, fill="#38bdf8")
                cy += int(34 * scale)
            y += box_h + 28
            draw.rounded_rectangle([pad, y, width - pad, y + 76], radius=12, fill="#131c33", outline="#10b981", width=2)
            draw.text((pad + 24, y + 22), ep["metric"], font=f_sub, fill="#10b981")
        elif t >= 17.0:
            draw.rounded_rectangle([pad, y, width - pad, y + 110], radius=14, fill="#131c33", outline="#10b981", width=3)
            draw.text((pad + 28, y + 34), ep["metric"], font=f_sub, fill="#10b981")

        # Bottom caption bar
        draw.rectangle([0, height - 110, width, height], fill="#131c33")
        cap_text = ep["hook"] if t < 3.0 else (ep["context"] if t < 7.0 else (ep["metric"] if t < 17.0 else ep["cta"]))
        draw.text((pad, height - 72), cap_text[:90], font=f_cap, fill="#f8fafc")

        bgr = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        writer.write(bgr)

    writer.release()


def main() -> None:
    for ep in EPISODES:
        slug = ep["slug"]
        yt_mp4 = ROOT / "YouTube" / slug / f"{slug}_16x9.mp4"
        sh_mp4 = ROOT / "Shorts" / slug / f"{slug}_9x16.mp4"
        render_episode(ep, 1920, 1080, yt_mp4)
        render_episode(ep, 1080, 1920, sh_mp4)
        print(f"Rendered {yt_mp4.name} & {sh_mp4.name}")

    # Update YOUTUBE_SHORTS_SCHEDULE.csv
    sched = ROOT / "media" / "YOUTUBE_SHORTS_SCHEDULE.csv"
    with sched.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
        fieldnames = list(rows[0].keys())
    for r in rows:
        r["render_status"] = "VISUAL_MP4_READY_NO_AUDIO"
        r["notes"] = r["notes"] + " | Visual 16:9 + 9:16 MP4 rendered via OpenCV+PIL (no audio: ffmpeg/edge-tts missing)"
    with sched.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
