# Forensic tracebacks & smart retries: pinpoint the exact failing line in user code

## Architectural Deep Dive

Generic 'Task failed' logs waste hours of engineering time digging through internal framework stack traces.

### The Engineering Dilemma
When third-party libraries like numpy fail inside a step, standard tracebacks bury the user's actual bug.

### Implementation Blueprint
wpipe isolates the exact user-code frame and step decorator name (v2.1.3) while supporting configurable retry backoff and exception filtering.

```python
# See examples/08_retry/06_retry_with_backoff_example
# Automatic retries with backoff + exact user-frame error reporting
```

### Trade-offs & Limits
Custom exception filtering requires explicit exception classes.

### Key Takeaways
1. User-frame traceback isolation ignoring external library noise.
2. Rich retry examples in examples/08_retry/ (backoff, filters, custom exceptions).
3. Structured logging via loguru.

---
*Source code: [https://github.com/wisrovi/wpipe](https://github.com/wisrovi/wpipe) | Install: `pip install wpipe`*
