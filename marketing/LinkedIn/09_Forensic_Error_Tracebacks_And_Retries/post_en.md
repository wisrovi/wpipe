# Forensic tracebacks & smart retries: pinpoint the exact failing line in user code

Generic 'Task failed' logs waste hours of engineering time digging through internal framework stack traces.

When third-party libraries like numpy fail inside a step, standard tracebacks bury the user's actual bug. wpipe isolates the exact user-code frame and step decorator name (v2.1.3) while supporting configurable retry backoff and exception filtering.

Key verified capabilities (Dia 09):
- User-frame traceback isolation ignoring external library noise.
- Rich retry examples in examples/08_retry/ (backoff, filters, custom exceptions).
- Structured logging via loguru.

```python
# See examples/08_retry/06_retry_with_backoff_example
# Automatic retries with backoff + exact user-frame error reporting
```

Review the attached 7-slide A6 technical guide (`companion_en.pdf`).

GitHub: https://github.com/wisrovi/wpipe
PyPI: https://pypi.org/project/wpipe/

#Python #Debugging #Reliability #SoftwareEngineering #WisroviSuite
