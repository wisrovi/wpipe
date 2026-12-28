# Prueba wpipe en 10 segundos: config YAML, eventos, alertas y 109 tests verificados

## Inmersión Arquitectónica

¿Listo para reemplazar scripts cron frágiles por pipelines deterministas en Python en menos de 10 segundos?

### El Dilema de Ingeniería
Evaluar un nuevo orquestador suele llevar medio día configurando Docker Compose.

### Plano de Implementación
Instala wpipe en un comando, carga configuraciones YAML, conecta hooks/alertas y despliega a producción.

```python
# Try in 10 seconds:
# pip install wpipe
from wpipe import Pipeline, step

@step(name="hello")
def hello(ctx):
    return {"ready": True, "engine": "wpipe 2.2.0"}

print(Pipeline("quickstart").set_steps([hello]).run({}))
```

### Trade-offs y Límites
25 tests fallaron en el entorno global (principalmente tests async sin pytest-asyncio), documentado en el reporte QA.

### Conclusiones Clave
1. pip install wpipe — Python >=3.9, licencia MIT.
2. Configuración YAML, eventos/hooks y alertas por métricas incluidas.
3. QA transparente: 109 tests pytest pasando en auditoría actual.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
