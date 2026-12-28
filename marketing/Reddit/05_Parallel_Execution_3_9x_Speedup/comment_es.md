**[ES — Comentario oficial del autor]**

El multiprocesamiento en Python es genial hasta que 'Can't pickle local object' tumba tu pipeline en producción.

1. Benchmark reproducible en examples/20_benchmarks/phase2_benchmarks.py.
2. ExecutionMode explícito: SEQUENTIAL, IO_BOUND, CPU_BOUND.
3. El fallback automático evita errores Can't pickle con locks o generadores.

Limitación conocida: El fallback a hilos queda sujeto al GIL de Python si la carga es CPU-bound no serializable.

Repositorio: https://github.com/wisrovi/wpipe
