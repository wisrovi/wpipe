**[ES — Comentario oficial del autor]**

Una sola llamada HTTP colgada o fuga de RAM en un paso no debería congelar tu worker durante 6 horas.

1. Excepción dedicada PipelineTimeoutError para manejo determinista.
2. Métricas psutil con carga perezosa: cero sobrecoste si no se usan.
3. Ejemplos en examples/14_resource y examples/22_timeouts.

Limitación conocida: ResourceMonitor depende de la disponibilidad de telemetría del sistema.

Repositorio: https://github.com/wisrovi/wpipe
