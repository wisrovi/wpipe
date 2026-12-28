# Prueba wpipe en 10 segundos: config YAML, eventos, alertas y 109 tests verificados

¿Listo para reemplazar scripts cron frágiles por pipelines deterministas en Python en menos de 10 segundos?

Evaluar un nuevo orquestador suele llevar medio día configurando Docker Compose. Instala wpipe en un comando, carga configuraciones YAML, conecta hooks/alertas y despliega a producción.

Capacidades verificadas (Día 12):
- pip install wpipe — Python >=3.9, licencia MIT.
- Configuración YAML, eventos/hooks y alertas por métricas incluidas.
- QA transparente: 109 tests pytest pasando en auditoría actual.

```python
# Try in 10 seconds:
# pip install wpipe
from wpipe import Pipeline, step

@step(name="hello")
def hello(ctx):
    return {"ready": True, "engine": "wpipe 2.2.0"}

print(Pipeline("quickstart").set_steps([hello]).run({}))
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #OpenSource #DevOps #Quickstart #WisroviSuite
