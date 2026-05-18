# Async Django benchmarking demo

This repository demonstrates synchronous, naive-async, and true-async Django views and a mock slow API.

Quick start

1. Build and run the stack:

```bash
docker-compose up --build
```

2. Endpoints:

- `http://localhost:8000/sync/` — synchronous baseline
- `http://localhost:8000/naive-async/` — async view using blocking HTTP client (requests)
- `http://localhost:8000/true-async/` — fully async view using `httpx.AsyncClient` + `asyncio.gather`
- `http://localhost:8000/sync-error/` — triggers `SynchronousOnlyOperation`
- `http://localhost:8000/resilient-async/` — handles partial failures with `return_exceptions=True`

Running as WSGI (for benchmarking comparison)

```bash
# from inside the django_app container
gunicorn dashboard.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

Running as ASGI

```bash
gunicorn dashboard.asgi:application -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000 --workers 1
```

See `benchmarking_report.md` for sample load test results and analysis.
