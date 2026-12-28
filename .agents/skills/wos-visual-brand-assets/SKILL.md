---
name: wos-visual-brand-assets
description: Visual and sonic brand identity guidelines for wOS (logo.svg, animated splash.gif, 1920x1080 wallpaper.png, startup.wav chime, app icons, and docs/assets sync).
---

# Skill: wOS Visual & Sonic Brand Assets

Defines how to maintain and regenerate the unified visual and audio identity embedded in `wos-desktop` (`include_bytes!`) and mirrored to `wos.wisrovi.dev` (`docs/assets/`).

## 1. Canonical Asset Locations
- `python/wos_runtime/static/logo.svg`: Geometric `wOS` squircle vector mark (`#0b1120` → `#131c33` fill, `#38bdf8` → `#6366f1` → `#10b981` gradient stroke, legible at `16x16` and `512x512`).
- `python/wos_runtime/static/splash.gif`: `480x270` animated boot splash (`Rust PID 1 · musl/glibc · MCP Ready` with pulsing emblem and smooth progress bar).
- `python/wos_runtime/static/wallpaper.png`: `1920x1080` minimalist obsidian-navy desktop wallpaper with clean left-side negative space for desktop icons and zero text/watermarks.
- `python/wos_runtime/static/startup.wav`: `44.1 kHz` `1.45 s` polyphonic Cmaj9 startup chime used in video intros and boot branding.
- `docs/assets/logo.svg` & `docs/assets/thumbs_v2/*.jpg`: Web-portal mirrors of `logo.svg` and `640x360` video thumbnails.

## 2. Regeneration & Verification Workflow
1. Run `python3 scripts/generate_brand_assets.py` to regenerate `splash.gif` and `startup.wav`.
2. Sync `logo.svg` to `docs/assets/logo.svg` (`cp python/wos_runtime/static/logo.svg docs/assets/logo.svg`).
3. Recompile and verify `wos-desktop` (since `static/` assets are embedded at compile time via `include_bytes!`):
   ```bash
   cargo test --workspace --quiet && cargo build --release -p wos-desktop
   ```
4. Never commit large uncompressed BMPs or external CDN image links; keep all `static/` assets self-contained and offline-ready.
