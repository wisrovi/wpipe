# Episodio 03 — SQLite WAL Thread-Safe y CheckpointManager

## ACTO 1 — HOOK (0–4 s)
> "¿Cansado de `OperationalError: database is locked` en tus pipelines SQLite?"

## ACTO 2 — CONTEXTO (4–9 s)
> "Abrir conexiones por paso con journal por defecto añade ~300ms de latencia."

## ACTO 3 — DEMOSTRACIÓN (9–50 s)
- Mostrar `wpipe/__init__.py`: `PRAGMA journal_mode=WAL`, `synchronous=OFF`, `busy_timeout=60000`, `RLock`.
- Mostrar reducción a `<15ms` (v2.1.2) y reanudación con `CheckpointManager`.

## ACTO 4 — CTA (50–60 s)
> "Resiliencia sin Redis ni Postgres: `pip install wpipe`."
