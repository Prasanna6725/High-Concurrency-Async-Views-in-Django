# Async Django Benchmarking Demo

This project demonstrates the performance differences between:

* Synchronous Django views
* Naive asynchronous Django views using blocking I/O
* Fully asynchronous Django views using non-blocking I/O

The project also demonstrates:

* `asyncio.gather`
* `httpx.AsyncClient`
* Django async ORM
* `SynchronousOnlyOperation`
* Graceful handling of partial failures
* WSGI vs ASGI benchmarking

---

# Architecture

The project consists of three Docker services:

| Service      | Description                       |
| ------------ | --------------------------------- |
| `django_app` | Main Django backend               |
| `db`         | PostgreSQL database               |
| `mock_api`   | FastAPI mock external API service |

---

# Features

* Synchronous baseline endpoint
* Naive async endpoint with blocking HTTP calls
* True async concurrent endpoint
* Async safety error demonstration
* Resilient async endpoint with partial failure handling
* Production-ready ASGI deployment with Gunicorn + Uvicorn

---

# Quick Start

## 1. Clone Repository

```bash
git clone https://github.com/Prasanna6725/High-Concurrency-Async-Views-in-Django.git
cd High-Concurrency-Async-Views-in-Django
```

---

## 2. Build and Start Services

```bash
docker-compose up --build
```

All services should become healthy within a few minutes.

---

# Available Endpoints

| Endpoint                                 | Description                                                               |
| ---------------------------------------- | ------------------------------------------------------------------------- |
| `http://localhost:8000/sync/`            | Synchronous baseline implementation                                       |
| `http://localhost:8000/naive-async/`     | Async view using blocking `requests` library                              |
| `http://localhost:8000/true-async/`      | Fully async implementation using `httpx.AsyncClient` and `asyncio.gather` |
| `http://localhost:8000/sync-error/`      | Demonstrates Django `SynchronousOnlyOperation`                            |
| `http://localhost:8000/resilient-async/` | Handles partial async failures gracefully                                 |

---

# Mock API Endpoints

| Endpoint                         | Behavior                     |
| -------------------------------- | ---------------------------- |
| `/api/data_source_one`           | Delays response by ~1 second |
| `/api/data_source_two`           | Delays response by ~1 second |
| `/api/data_source_two?fail=true` | Returns HTTP 500 error       |

---

# Running in WSGI Mode

Run inside the `django_app` container:

```bash
gunicorn dashboard.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

This mode uses synchronous workers and does not fully benefit from async concurrency.

---

# Running in ASGI Mode

Run inside the `django_app` container:

```bash
gunicorn dashboard.asgi:application -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000 --workers 1
```

This mode enables true asynchronous request handling using the ASGI event loop.

---

# Example Test Commands

## Sync Endpoint

```bash
time curl http://localhost:8000/sync/
```

Expected response time:

* Greater than 2 seconds

---

## Naive Async Endpoint

```bash
time curl http://localhost:8000/naive-async/
```

Expected response time:

* Greater than 2 seconds

---

## True Async Endpoint

```bash
time curl http://localhost:8000/true-async/
```

Expected response time:

* Approximately 1 second

---

## Sync Safety Error

```bash
curl http://localhost:8000/sync-error/
```

Expected result:

* HTTP 500
* `SynchronousOnlyOperation`

---

## Resilient Async Endpoint

```bash
curl http://localhost:8000/resilient-async/
```

Expected result:

* Partial success response with handled failure

---

# Benchmarking

See:

```text
benchmarking_report.md
```

for benchmark results and performance analysis.

---

# Environment Variables

Example environment configuration is provided in:

```text
.env.example
```

---

# Tech Stack

* Django
* PostgreSQL
* FastAPI
* Gunicorn
* Uvicorn
* Docker Compose
* httpx
* asyncio

---

# Key Learning Outcomes

* Difference between blocking and non-blocking I/O
* Why `async def` alone does not improve performance
* Proper use of `asyncio.gather`
* Django async ORM usage
* ASGI vs WSGI performance differences
* Handling async exceptions safely
