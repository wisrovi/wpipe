**[ES — Comentario oficial del autor]**

Los flujos reales nunca son solo A -> B -> C; se ramifican, iteran, paralelizan y lanzan tareas en segundo plano.

1. Condition enruta ramas dinámicamente según expresiones del contexto.
2. For ofrece bucles acotados con validación explícita de parada.
3. Background ejecuta tareas fire-and-forget sin bloquear el flujo principal.

Limitación conocida: Los bucles complejos deben usar límites explícitos en For para evitar iteraciones infinitas.

Repositorio: https://github.com/wisrovi/wpipe
