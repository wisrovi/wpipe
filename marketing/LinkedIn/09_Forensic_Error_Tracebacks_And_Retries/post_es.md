# Tracebacks forenses y reintentos inteligentes: localiza la línea exacta del fallo

Los logs genéricos de 'Task failed' hacen perder horas buscando entre stack traces internos del framework.

Cuando librerías externas como numpy fallan dentro de un paso, el traceback oculta el error real del usuario. wpipe aísla el frame exacto del código de usuario y el nombre del paso (v2.1.3), junto con reintentos configurables y filtrado de excepciones.

Capacidades verificadas (Día 09):
- Aislamiento del frame de usuario ignorando ruido de librerías externas.
- Ejemplos completos en examples/08_retry/ (backoff, filtros, excepciones).
- Logging estructurado con loguru.

```python
# See examples/08_retry/06_retry_with_backoff_example
# Automatic retries with backoff + exact user-frame error reporting
```

Revisa la guía técnica adjunta de 7 diapositivas (`companion_es.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #Debugging #Reliability #SoftwareEngineering #WisroviSuite
