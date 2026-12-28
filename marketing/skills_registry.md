# Registro de Skills Integradas — Campaña `wpipe`

| Skill | Especialidad | Activación | Dependencias | Estado |
|---|---|---|---|---|
| `wos-marketing-master` | Plan maestro, calendario CET bilingüe (`09:30` EN / `16:30` ES), rotación semanal, cooldown `600s`–`1200s` y máquina de estados CSV | Orquestación global de la campaña | `marketing_master_tracking.csv`, `campaign_state.json` | Integrada |
| `wos-marketing-linkedin` | Publicaciones de autoridad técnica en LinkedIn y carruseles PDF A6 (`105×148mm`, 7 diapositivas) | Producción de piezas LinkedIn EN/ES y `companion_*.pdf` | `google-chrome` (`--headless --print-to-pdf`), `tempfile` | Integrada |
| `wos-marketing-medium-devto` | Artículos largos en Medium (inmersión arquitectónica + URL canónica) y Dev.to (YAML frontmatter `published: false`, máx. 4 tags) | Producción de piezas Medium y Dev.to EN/ES | API/Borradores Dev.to, cron `01:00 AM CET` | Integrada |
| `wos-marketing-community-social` | Gobernanza comunitaria: Reddit (`u/wisrovirodriguez`, 1 post/24h, EN principal + ES comentario), X (hilos `1/3`–`3/3`), Indie Hackers | Producción de piezas Reddit, X e Indie Hackers | Reglas anti-spam por subreddit, cooldown `600s` | Integrada |
| `wos-conversion-funnel-and-lead-capture` | Enrutamiento por 3 personas (CTO, PhD/Research, Developer), regla *Try-in-10-Seconds* y protocolo de respuesta `<2h` | Diseño de CTAs únicos y embudo de conversión | `https://github.com/wisrovi/wpipe`, `pip install wpipe` | Integrada |
| `wos-visual-brand-assets` | Identidad visual minimalista de alto contraste (`#0b1120`, `#131c33`, `#38bdf8`, `#6366f1`, `#10b981`) y SVGs vectoriales | Generación de SVGs, portadas y estilos PDF | Navegador / SVG estándar | Integrada |
| `wos-youtube-shorts-studio` | Guiones en 4 actos (Hook, Contexto, Demo, CTA), subtítulos `.srt` y metadatos `.youtube.json` para 16:9 y 9:16 | Producción audiovisual | `ffmpeg`, `ffprobe`, `edge_tts` (no instalados en el host actual) | Parcial (Guiones/SRT/JSON listos; render `.mp4` pendiente) |
| `wos-youtube-shorts-publishing` | Protocolo de subida, capítulos, subtítulos y comentario fijado desde `YOUTUBE_SHORTS_SCHEDULE.csv` | Publicación en YouTube Studio | Vídeos `.mp4` verificados por `ffprobe` | Pendiente de renderizado |
| `marketing-series` (local `wpipe`) | Regla de oro "NADA inventado" y anclaje a `examples/` reales de `wpipe` | Validación de hechos por día | `pyproject.toml`, `README.md`, `examples/` | Integrada |
