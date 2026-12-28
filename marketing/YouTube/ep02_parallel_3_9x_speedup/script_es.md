# Episodio 02 — Aceleración Verificada 3.9x I/O-Bound con ParallelExecutor

## ACTO 1 — HOOK (0–4 s)
> "De 2.00 segundos a 0.51 segundos: 3.9x más rápido sin levantar Celery."

## ACTO 2 — CONTEXTO (4–9 s)
> "El multiprocesamiento en Python suele explotar con 'Can't pickle local object'."

## ACTO 3 — DEMOSTRACIÓN (9–50 s)
- Ejecutar `examples/20_benchmarks/phase2_benchmarks.py`.
- Mostrar `ExecutionMode.SEQUENTIAL` vs `ExecutionMode.IO_BOUND` (`max_workers=4`).
- Explicar el fallback automático Proceso → Hilo (v2.1.4).

## ACTO 4 — CTA (50–60 s)
> "`pip install wpipe` y reproduce el benchmark en `examples/20_benchmarks/`."
