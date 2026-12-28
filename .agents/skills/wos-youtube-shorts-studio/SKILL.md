---
name: wos-youtube-shorts-studio
description: Studio v2 audiovisual pipeline for wOS episodic YouTube Shorts (1080x1920) and 16:9 web demos (1920x1080) with WordBoundary captions, Foley audio, split-screen real JSON charts, and scheduling CSVs.
---

# Skill: wOS YouTube Shorts & Studio v2 Pipeline

Defines the canonical workflow for generating, verifying, and scheduling engaging, non-repetitive episodic videos (`60–110 s`) for **wOS** (`wos.wisrovi.dev` and YouTube Shorts).

## 1. Core Scripts & Outputs
- **Spec Builder:** `scripts/build_v2_episode_specs.py` -> outputs `scripts/video_specs_v2_all.json` and `media/YOUTUBE_SHORTS_SCHEDULE.csv`.
- **Renderer:** `scripts/produce_studio_v2.py`:
  - `16:9` (`1920x1080 @ 30fps`) -> `media/marketing_v2/<slug>.mp4` + `.es.srt` + `.youtube.json` + `docs/assets/thumbs_v2/<slug>.jpg`.
  - `9:16` (`1080x1920 @ 30fps`, `--shorts`) -> `media/shorts/<slug>.mp4` + `.es.srt` + `.youtube.json`.
- **QA Verifier:** `scripts/verify_videos_v2.py` -> validates `h264`, audio stream presence, duration (`15–130 s`), `.es.srt`, and `.youtube.json` for every MP4 via `ffprobe`.

## 2. Anti-Boredom 4-Act Episodic Structure
Every long video (>2.5 min) is split into self-contained **2-episode series (`Ep. 1/2`, `Ep. 2/2`)** so viewers never feel lost even days apart:
1. **Hook (0–4 s):** Open directly with a real metric or technical challenge (`125.1x`, `0.073 ms`, `94.6 ms p99`). Never use generic intros.
2. **Micro-Recap (`Ep. 2+`, 4–9 s):** One-sentence context bridge (*"En la parte uno vimos X; hoy probamos Y"*).
3. **Dynamic Multi-Layout Demo (9–75 s):** Rotate every 8–12 s between progressive terminal output with highlight callouts and **Split-Screen real charts** rendered from `papers/**/evidencias/bench_paper_*.json`.
4. **Open Loop + End Screen (final 4–8 s):** Complete episode takeaway, 1-click `docker run` command, Zenodo DOI, and next-episode card.

## 3. Audio, Captions & Scheduling Rules
- **Audio:** `edge_tts` expressive neural voices with variable pauses (`0.14 s` quick turns, `0.35 s` scene shifts), `startup.wav` intro chime, procedural `whoosh` transitions, and `-14 LUFS` `loudnorm`.
- **Captions:** Sliding 10-word window driven by `edge_tts` `WordBoundary` timestamps + exported `.es.srt`.
- **Scheduling CSVs:** Both `media/YOUTUBE_SHORTS_SCHEDULE.csv` and `media/marketing_master_tracking.csv` (aligned with `wos-marketing-master`) must be updated whenever episodes are added, ending with the roadmap teaser (`99_Lo_Que_Viene_Despues_wOS_v0_2.mp4`).
