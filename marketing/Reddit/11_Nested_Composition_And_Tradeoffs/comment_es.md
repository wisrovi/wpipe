**[ES — Comentario oficial del autor]**

Los sub-pipelines reutilizables mantienen limpio el código—siempre que conozcas cuándo importa el overhead de composición.

1. Reutilización modular limpia con NestedPipelineStep (examples/07_nested/).
2. Transparencia total en benchmarks de examples/20_benchmarks/.
3. Buena práctica: agrupar etapas de dominio con carga real.

Limitación conocida: Overhead medido en 100 ejecuciones triviales en phase2_benchmarks.py; evitar anidar micro-pasos vacíos.

Repositorio: https://github.com/wisrovi/wpipe
