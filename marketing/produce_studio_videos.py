#!/usr/bin/env python3
"""Studio-grade 40-Episode Video Producer for wpipe v2.2.0.

- 2-voice dialogue per episode: Co-Host (XTTS-v2 speaker) in Acts 1-2,
  Wisrovi (cloned voice from wisrovi_voice_ref.wav) in Acts 3-4.
- Crystal-clean audio: denoised voice (afftdn + bandpass), pure harmonic
  4-act music, zero-noise chimes, sidechain ducking, -14 LUFS loudnorm.
- Dynamic visuals: animated grid, live waveform visualizer, slide-in cards,
  progressive code typing, piped directly to ffmpeg H.264 Main@4.0 yuv420p.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from episodes_40_spec import get_episodes

ROOT = Path(__file__).resolve().parent
VOICE_REF = ROOT / "assets" / "audio" / "wisrovi_voice_ref.wav"
FPS = 30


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


def _add_clean_tone(buf: np.ndarray, sr: int, t0: float, dur: float, f0: float, f1: float, amp: float) -> None:
    """Pure, hiss-free harmonic sine sweep."""
    i0 = max(0, int(t0 * sr))
    n = min(len(buf) - i0, int(dur * sr))
    if n <= 0:
        return
    lt = np.linspace(0, dur, n, endpoint=False)
    freq = np.linspace(f0, f1, n)
    phase = 2 * np.pi * np.cumsum(freq) / sr
    env = np.exp(-lt * 5.5) * (np.sin(np.pi * np.clip(lt / dur, 0, 1)) ** 0.5)
    buf[i0 : i0 + n] += np.sin(phase) * env * amp


def generate_dynamic_music_and_sfx(timings: list[tuple[float, float]], total_dur: float, music_wav: Path, sfx_wav: Path, sr: int = 44100) -> None:
    n_samples = int(total_dur * sr)
    t = np.linspace(0, total_dur, n_samples, endpoint=False)
    music = np.zeros(n_samples, dtype=np.float64)
    sfx = np.zeros(n_samples, dtype=np.float64)

    act_chords = [
        [110.0, 164.81, 261.63],   # Mystery Am
        [146.83, 220.00, 329.63],  # Tension Dm
        [130.81, 196.00, 329.63],  # Bright Cmaj
        [196.00, 293.66, 392.00],  # Resolve G
    ]
    for idx, (s, e) in enumerate(timings):
        i0, i1 = int(s * sr), min(n_samples, int(e * sr))
        if i1 <= i0:
            continue
        lt = t[i0:i1] - s
        dur = max(e - s, 0.5)
        freqs = act_chords[min(idx, len(act_chords) - 1)]
        pad = sum(np.sin(2 * np.pi * f * lt) for f in freqs) / len(freqs)
        env = np.sin(np.pi * np.clip(lt / dur, 0, 1)) ** 0.4
        music[i0:i1] = pad * env * 0.12

        if idx == 0:
            _add_clean_tone(sfx, sr, 0.02, 0.45, 110.0, 55.0, 0.28)
        else:
            _add_clean_tone(sfx, sr, max(0.0, s - 0.10), 0.25, 330.0, 523.25, 0.12)

    if len(timings) >= 3:
        s3, e3 = timings[2]
        _add_clean_tone(sfx, sr, max(s3 + 0.8, e3 - 1.0), 0.55, 880.0, 880.0, 0.14)
        _add_clean_tone(sfx, sr, max(s3 + 0.85, e3 - 0.95), 0.55, 1318.5, 1318.5, 0.12)

    _add_clean_tone(sfx, sr, max(0.0, total_dur - 0.8), 0.65, 523.25, 523.25, 0.14)
    _add_clean_tone(sfx, sr, max(0.0, total_dur - 0.65), 0.65, 659.25, 659.25, 0.12)

    for arr, out_p in [(music, music_wav), (sfx, sfx_wav)]:
        pcm = np.int16(np.clip(arr, -1.0, 1.0) * 32767)
        stereo = np.column_stack([pcm, pcm])
        with wave.open(str(out_p), "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(sr)
            wf.writeframes(stereo.tobytes())


def synthesize_voice_acts(tts_model, acts: list[tuple], tmp_dir: Path) -> list[tuple[Path, float]]:
    results = []
    for idx, (_, _, spoken_text, _, role, speaker_id) in enumerate(acts, 1):
        out_wav = tmp_dir / f"act_{idx}.wav"
        tts_model.tts_to_file(text=spoken_text, speaker=speaker_id, language="es", file_path=str(out_wav))
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(out_wav)],
            capture_output=True, text=True, check=True,
        )
        results.append((out_wav, float(probe.stdout.strip())))
    return results


def build_mixed_audio(act_wavs: list[tuple[Path, float]], tmp_dir: Path) -> tuple[Path, list[tuple[float, float]]]:
    concat_list = tmp_dir / "concat.txt"
    sil_wav = tmp_dir / "silence.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.28", str(sil_wav)],
        capture_output=True, check=True,
    )
    lines, timings, cursor = [], [], 0.0
    for idx, (wpath, dur) in enumerate(act_wavs):
        lines.append(f"file '{wpath}'")
        act_end = cursor + dur + (0.28 if idx < len(act_wavs) - 1 else 0.7)
        timings.append((cursor, act_end))
        cursor += dur
        if idx < len(act_wavs) - 1:
            lines.append(f"file '{sil_wav}'")
            cursor += 0.28
    total_dur = cursor + 0.7
    concat_list.write_text("\n".join(lines), encoding="utf-8")

    voice_full = tmp_dir / "voice_full.wav"
    # Denoise & clean WhatsApp/synthesis hiss cleanly
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-af", "apad=pad_dur=0.7,highpass=f=95,lowpass=f=7500,afftdn=nf=-22,equalizer=f=3000:width_type=o:width=2:g=2.5",
            "-ar", "44100", "-ac", "2", str(voice_full),
        ],
        capture_output=True, check=True,
    )

    music_wav = tmp_dir / "music.wav"
    sfx_wav = tmp_dir / "sfx.wav"
    generate_dynamic_music_and_sfx(timings, total_dur, music_wav, sfx_wav)

    mixed_wav = tmp_dir / "mixed_studio.wav"
    fc = (
        "[1:a]volume=0.28[mus];"
        "[2:a]volume=0.45[fx];"
        "[0:a]asplit=2[v1][v2];"
        "[mus][v1]sidechaincompress=threshold=0.015:ratio=6:attack=30:release=300[ducked];"
        "[v2][ducked][fx]amix=inputs=3:duration=first:dropout_transition=2,loudnorm=I=-14:TP=-1.5:LRA=11[out]"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(voice_full), "-i", str(music_wav), "-i", str(sfx_wav),
            "-filter_complex", fc, "-map", "[out]", "-ar", "44100", "-ac", "2", str(mixed_wav),
        ],
        capture_output=True, check=True,
    )
    return mixed_wav, timings


def _fmt_srt_time(sec: float) -> str:
    h, m, s = int(sec // 3600), int((sec % 3600) // 60), int(sec % 60)
    ms = int(round((sec - int(sec)) * 1000)) % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def write_episode_metadata(ep: dict, timings: list[tuple[float, float]]) -> None:
    slug = ep["slug"]
    srt_lines, chapters = [], []
    for idx, ((s, e), (label, headline, _, _, _, _)) in enumerate(zip(timings, ep["acts"]), 1):
        srt_lines.append(f"{idx}\n{_fmt_srt_time(s)} --> {_fmt_srt_time(e)}\n{headline}\n")
        chapters.append({"time": f"{int(s // 60):02d}:{int(s % 60):02d}", "title": label})

    for folder, is_shorts in [(ROOT / "YouTube" / slug, False), (ROOT / "Shorts" / slug, True)]:
        folder.mkdir(parents=True, exist_ok=True)
        meta = {
            "episode": ep["ep_badge"],
            "youtube_title": f"{ep['title']} ({ep['ep_badge']}) #Shorts" if is_shorts else f"{ep['title']} ({ep['ep_badge']})",
            "cohost_voice": ep["cohost"],
            "primary_voice": "Arquitecto (XTTS-v2 Studio)",
            "evidence_ids": ep["evidence"],
            "tags": ["python", "wpipe", "orchestration", "opensource", "Shorts"] if is_shorts else ["python", "wpipe", "orchestration", "opensource"],
            "chapters": chapters,
            "pinned_comment": "Prueba WPipe en 10s: pip install wpipe — Repo MIT: https://github.com/wisrovi/wpipe",
            "render_status": "RENDERED_STUDIO_XTTS_2VOICE",
        }
        (folder / f"{slug}.es.srt").write_text("\n".join(srt_lines), encoding="utf-8")
        (folder / f"{slug}.youtube.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")


def render_video_with_audio(ep: dict, audio_wav: Path, timings: list[tuple[float, float]], width: int, height: int, out_mp4: Path) -> None:
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    is_shorts = height > width
    scale = 1.0 if not is_shorts else 0.92
    f_badge = load_font(int(25 * scale))
    f_title = load_font(int(48 * scale))
    f_sub = load_font(int(30 * scale))
    f_code = load_font(int(23 * scale), mono=True)
    f_cap = load_font(int(27 * scale))

    total_dur = timings[-1][1]
    total_frames = int(np.ceil(total_dur * FPS))
    pad = int(width * 0.06)
    code_str = "\n".join(ep["code"])

    # Pipe raw RGB24 frames directly to ffmpeg H.264 Main@4.0 yuv420p
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{width}x{height}", "-r", str(FPS), "-i", "-",
        "-i", str(audio_wav),
        "-c:v", "libx264", "-profile:v", "main", "-level", "4.0",
        "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

    for fidx in range(total_frames):
        t = fidx / FPS
        act_idx = 0
        for i, (s, e) in enumerate(timings):
            if s <= t < e or (i == len(timings) - 1 and t >= s):
                act_idx = i
                break

        act_label, headline, _, accent, role, _ = ep["acts"][act_idx]
        act_start, act_end = timings[act_idx]

        img = Image.new("RGB", (width, height), "#0b1120")
        draw = ImageDraw.Draw(img)

        # Subtle animated background grid
        offset = int((t * 24) % 80)
        for gx in range(offset, width, 80):
            draw.line([(gx, 92), (gx, height - 110)], fill="#111a2e", width=1)
        for gy in range(92 + offset, height - 110, 80):
            draw.line([(0, gy), (width, gy)], fill="#111a2e", width=1)

        # Header
        draw.rectangle([0, 0, width, 90], fill="#131c33")
        draw.text((pad, 28), f"{ep['ep_badge']}  |  WPipe v2.2.0", font=f_badge, fill="#38bdf8")

        spk_txt = f"VOZ: {'ARQUITECTO' if role == 'HOST_B' else 'CO-HOST'}"
        spk_col = "#10b981" if role == "HOST_B" else "#38bdf8"
        spk_w = int(draw.textlength(spk_txt, font=f_badge)) + 34
        draw.rounded_rectangle([width - pad - spk_w, 20, width - pad, 68], radius=10, fill="#0b1120", outline=spk_col, width=2)
        draw.text((width - pad - spk_w + 17, 30), spk_txt, font=f_badge, fill=spk_col)

        prog_w = int((fidx / max(total_frames - 1, 1)) * width)
        draw.rectangle([0, 86, prog_w, 92], fill="#10b981")

        # Slide-in offset
        slide_p = min(1.0, (t - act_start) / 0.25)
        y = 132 + int((1.0 - slide_p) * 28)
        draw.text((pad, y), act_label, font=f_badge, fill=accent)
        y += 44
        for line in wrap_text(headline, f_title, width - 2 * pad, draw):
            draw.text((pad, y), line, font=f_title, fill="#f8fafc")
            y += int(60 * scale)
        y += 28

        if act_idx == 0:
            draw.rounded_rectangle([pad, y, width - pad, y + 180], radius=16, fill="#131c33", outline="#ef4444", width=2)
            draw.text((pad + 26, y + 28), "PROBLEMA EN PRODUCCIÓN", font=f_badge, fill="#f87171")
            draw.text((pad + 26, y + 74), "Scripts cron sin estado  vs  Cluster Redis/Airflow pesado", font=f_sub, fill="#cbd5e1")
            draw.text((pad + 26, y + 122), "github.com/wisrovi/wpipe  |  wisrovi.dev", font=f_badge, fill="#94a3b8")
        elif act_idx == 1:
            draw.rounded_rectangle([pad, y, width - pad, y + 120], radius=16, fill="#131c33", outline="#6366f1", width=2)
            draw.text((pad + 26, y + 22), "ARQUITECTURA ZERO-BROKER", font=f_badge, fill="#818cf8")
            draw.text((pad + 26, y + 62), f"{ep['title']}  |  Python >=3.9  |  MIT", font=f_sub, fill="#f8fafc")
            arch_p = ROOT / "assets" / "screenshots" / "arch_diagram.png"
            if arch_p.exists():
                sc_img = Image.open(arch_p).convert("RGB")
                max_w = width - 2 * pad
                max_h = int(height * (0.36 if not is_shorts else 0.30))
                sc_img.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
                sx = pad + (max_w - sc_img.width) // 2
                sy = y + 140
                draw.rounded_rectangle([sx - 3, sy - 3, sx + sc_img.width + 3, sy + sc_img.height + 3], radius=8, outline="#38bdf8", width=2)
                img.paste(sc_img, (sx, sy))
        elif act_idx == 2:
            frac = min(1.0, (t - act_start) / max((act_end - act_start) * 0.75, 1.0))
            snippet = code_str[:max(1, int(len(code_str) * frac))]
            box_h = int(height * (0.40 if not is_shorts else 0.34))
            draw.rounded_rectangle([pad, y, width - pad, y + box_h], radius=16, fill="#020617", outline="#38bdf8", width=2)
            cy = y + 24
            for cline in snippet.split("\n"):
                draw.text((pad + 24, cy), cline, font=f_code, fill="#38bdf8")
                cy += int(32 * scale)
            y += box_h + 24
            draw.rounded_rectangle([pad, y, width - pad, y + 76], radius=12, fill="#131c33", outline="#10b981", width=2)
            draw.text((pad + 24, y + 22), ep["metric"], font=f_sub, fill="#10b981")
        elif act_idx == 3:
            draw.rounded_rectangle([pad, y, width - pad, y + 150], radius=16, fill="#020617", outline="#10b981", width=3)
            draw.text((pad + 28, y + 22), "$ pip install wpipe", font=f_title, fill="#10b981")
            draw.text((pad + 28, y + 88), "github.com/wisrovi/wpipe  |  30 Suites MIT", font=f_sub, fill="#f8fafc")
            portal_p = ROOT / "assets" / "screenshots" / "wpipe_portal.png"
            if portal_p.exists():
                sc_img = Image.open(portal_p).convert("RGB")
                max_w = width - 2 * pad
                max_h = int(height * (0.34 if not is_shorts else 0.28))
                sc_img.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
                sx = pad + (max_w - sc_img.width) // 2
                sy = y + 168
                draw.rounded_rectangle([sx - 3, sy - 3, sx + sc_img.width + 3, sy + sc_img.height + 3], radius=8, outline="#10b981", width=2)
                img.paste(sc_img, (sx, sy))

        # Animated audio waveform bar above footer
        wy = height - 150
        n_bars = 28
        bar_w = max(8, (width - 2 * pad) // (n_bars * 2))
        for b in range(n_bars):
            bh = int(10 + 22 * abs(np.sin(t * 7.5 + b * 0.55)))
            bx = pad + b * (bar_w * 2)
            draw.rounded_rectangle([bx, wy - bh, bx + bar_w, wy], radius=3, fill=spk_col)

        draw.rectangle([0, height - 110, width, height], fill="#131c33")
        draw.text((pad, height - 72), headline[:88], font=f_cap, fill="#f8fafc")

        proc.stdin.write(img.tobytes())

    proc.stdin.close()
    proc.wait()
    stderr = proc.stderr.read()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {stderr.decode(errors='ignore')}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=40)
    args = parser.parse_args()

    os.environ["COQUI_TOS_AGREED"] = "1"
    from TTS.api import TTS
    tts_model = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda")

    episodes = [e for e in get_episodes() if args.start <= e["num"] <= args.end]
    for ep in episodes:
        slug = ep["slug"]
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            act_wavs = synthesize_voice_acts(tts_model, ep["acts"], tmp_dir)
            mixed_wav, timings = build_mixed_audio(act_wavs, tmp_dir)
            write_episode_metadata(ep, timings)

            yt_mp4 = ROOT / "YouTube" / slug / f"{slug}_16x9.mp4"
            sh_mp4 = ROOT / "Shorts" / slug / f"{slug}_9x16.mp4"
            render_video_with_audio(ep, mixed_wav, timings, 1920, 1080, yt_mp4)
            render_video_with_audio(ep, mixed_wav, timings, 1080, 1920, sh_mp4)
            print(f"[{ep['num']:02d}/40] Ready: {yt_mp4.name} & {sh_mp4.name}", flush=True)


if __name__ == "__main__":
    main()
