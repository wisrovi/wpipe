# Tracebacks forenses y reintentos inteligentes: localiza la línea exacta del fallo

## Inmersión Arquitectónica

Los logs genéricos de 'Task failed' hacen perder horas buscando entre stack traces internos del framework.

### El Dilema de Ingeniería
Cuando librerías externas como numpy fallan dentro de un paso, el traceback oculta el error real del usuario.

### Plano de Implementación
wpipe aísla el frame exacto del código de usuario y el nombre del paso (v2.1.3), junto con reintentos configurables y filtrado de excepciones.

```python
# See examples/08_retry/06_retry_with_backoff_example
# Automatic retries with backoff + exact user-frame error reporting
```

### Trade-offs y Límites
El filtrado de excepciones requiere declarar explícitamente las clases de excepción.

### Conclusiones Clave
1. Aislamiento del frame de usuario ignorando ruido de librerías externas.
2. Ejemplos completos en examples/08_retry/ (backoff, filtros, excepciones).
3. Logging estructurado con loguru.

---
*Código fuente: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Instalación: `pip install wpipe`*
