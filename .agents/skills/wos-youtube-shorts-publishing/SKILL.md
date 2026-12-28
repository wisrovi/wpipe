---
name: wos-youtube-shorts-publishing
description: Operational YouTube Studio & Shorts publishing protocol for wOS episodes using YOUTUBE_SHORTS_SCHEDULE.csv, marketing_master_tracking.csv, .youtube.json, and .es.srt.
---

# Skill: YouTube Shorts & Episodic Publishing Protocol

Defines the exact step-by-step procedure for scheduling and publishing the `wOS` Studio v2 episodes (`9:16` Shorts in `media/shorts/` and `16:9` demos in `media/marketing_v2/`).

## 1. Pre-Upload Verification Checklist
1. Confirm `python3 scripts/verify_videos_v2.py` passed (`0` failed videos).
2. Read the next `PENDING` row from `media/YOUTUBE_SHORTS_SCHEDULE.csv` and `media/marketing_master_tracking.csv` ordered by `day_num ASC` / `Dia_Campana ASC`.
3. Verify that all three artifacts exist for the episode:
   - `media/shorts/<slug>.mp4` (`1080x1920 @ 30fps`)
   - `media/shorts/<slug>.es.srt` (WordBoundary Spanish captions)
   - `media/shorts/<slug>.youtube.json` (SEO title, chapters, tags, pinned comment)

## 2. YouTube Studio Upload & Scheduling Steps
1. **Video File:** Upload `media/shorts/<slug>.mp4` (`1080x1920`).
2. **Title:** Copy `youtube_title` verbatim from `<slug>.youtube.json` (includes `#Shorts` and episode marker `Ep. X/Y`).
3. **Description:** Include:
   - 2-line technical hook + `docker run` command,
   - Chapters from `.youtube.json` (`00:00`, `00:XX`),
   - Official Zenodo DOI / ORCID (`0009-0005-0710-1861`) and `https://wos.wisrovi.dev`.
4. **Subtitles:** Upload `<slug>.es.srt` (Spanish) and auto-translate / attach English captions for international reach.
5. **Schedule:** Set visibility to **Scheduled** using `publish_date` at `16:30 CET` (`ES` slot per `wos-marketing-master`).
6. **End Screen (for `16:9` uploads):** Place **Next Episode** card + **Subscribe** element in the final `4–8 s` End Screen zone.
7. **Pinned Comment:** Immediately after publishing, pin `pinned_comment` from `<slug>.youtube.json` containing the 1-click `docker run` command and next-episode link.

## 3. State Transition
- Update `media/marketing_master_tracking.csv`: set `Estado` = `SCHEDULED` (or `PUBLISHED`), fill `URL_Publicacion`, and record timestamp in `Notas`.
- Respect a `600 s` cooldown between automated browser scheduling actions.
