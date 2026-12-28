**[ES — Comentario oficial del autor]**

¿Listo para reemplazar scripts cron frágiles por pipelines deterministas en Python en menos de 10 segundos?

1. pip install wpipe — Python >=3.9, licencia MIT.
2. Configuración YAML, eventos/hooks y alertas por métricas incluidas.
3. QA transparente: 109 tests pytest pasando en auditoría actual.

Limitación conocida: 25 tests fallaron en el entorno global (principalmente tests async sin pytest-asyncio), documentado en el reporte QA.

Repositorio: https://github.com/wisrovi/wpipe
