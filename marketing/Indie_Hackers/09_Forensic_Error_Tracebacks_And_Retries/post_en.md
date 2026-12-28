# Forensic tracebacks & smart retries: pinpoint the exact failing line in user code

Hey builders! 👋

When third-party libraries like numpy fail inside a step, standard tracebacks bury the user's actual bug. Instead of spinning up Redis + Celery + Postgres for an MVP or microservice, I built this into `wpipe`:

```python
# See examples/08_retry/06_retry_with_backoff_example
# Automatic retries with backoff + exact user-frame error reporting
```

How are you handling lightweight workflow orchestration in your side projects?

Repo: https://github.com/wisrovi/wpipe
