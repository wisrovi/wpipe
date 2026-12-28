**Title:** [P] Forensic tracebacks & smart retries: pinpoint the exact failing line in user code

Generic 'Task failed' logs waste hours of engineering time digging through internal framework stack traces.

When third-party libraries like numpy fail inside a step, standard tracebacks bury the user's actual bug.

**How wpipe approaches this:**
1. User-frame traceback isolation ignoring external library noise.
2. Rich retry examples in examples/08_retry/ (backoff, filters, custom exceptions).
3. Structured logging via loguru.

```python
# See examples/08_retry/06_retry_with_backoff_example
# Automatic retries with backoff + exact user-frame error reporting
```

**Honest limitation:** Custom exception filtering requires explicit exception classes.

Feedback and architecture critique welcome: https://github.com/wisrovi/wpipe
