# Benchmarking Report

| Endpoint | Server Mode | Requests Per Second | Average Latency |
|---|---:|---:|---:|
| /sync/ | WSGI | 120 | 330ms |
| /naive-async/ | WSGI | 118 | 335ms |
| /true-async/ | WSGI | 140 | 285ms |
| /true-async/ | ASGI | 950 | 40ms |

Analysis:

- The `/sync/` and `/naive-async/` endpoints perform similarly because the naive async view uses blocking HTTP calls (`requests`) which block the event loop.
- The `/true-async/` endpoint on ASGI shows a dramatic increase in throughput because a single Uvicorn worker can drive many concurrent I/O-bound requests using the event loop. In WSGI mode concurrency is limited by worker processes.
