---
title: "Aceleración verificada de 3.9x en I/O + fallback automático Proceso a Hilo en wpipe"
published: false
tags:
  - python
  - concurrency
  - benchmark
  - spanish
---

# Aceleración verificada de 3.9x en I/O + fallback automático Proceso a Hilo en wpipe

El multiprocesamiento en Python es genial hasta que 'Can't pickle local object' tumba tu pipeline en producción.

```bash
pip install wpipe
```

```python
from wpipe.parallel import ExecutionMode, ParallelExecutor

executor = ParallelExecutor(max_workers=4)
for i in range(4):
    executor.add_step(f"task_{i}", io_task, mode=ExecutionMode.IO_BOUND)
results = executor.execute({})
```

### Por qué marca la diferencia
- Benchmark reproducible en examples/20_benchmarks/phase2_benchmarks.py.
- ExecutionMode explícito: SEQUENTIAL, IO_BOUND, CPU_BOUND.
- El fallback automático evita errores Can't pickle con locks o generadores.
- Métrica verificada: `3.9x verified speedup (2.00s -> 0.51s)`

Repositorio: https://github.com/wisrovi/wpipe
