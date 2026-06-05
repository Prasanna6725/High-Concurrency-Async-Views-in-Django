#!/bin/sh
set -e

echo "Waiting for dependent services..."
python - <<PY
import socket, time, os
host = os.environ.get('DATABASE_HOST','db')
port = int(os.environ.get('DATABASE_PORT','5432'))
api_host = 'mock_api'
api_port = 8001
def wait_tcp(h,p,timeout=120):
    start=time.time()
    while True:
        try:
            s=socket.create_connection((h,p),2)
            s.close()
            return
        except Exception:
            if time.time()-start>timeout:
                raise SystemExit('Timed out waiting for %s:%s'%(h,p))
            time.sleep(1)

wait_tcp(host,port)
wait_tcp(api_host,api_port)
print('Dependencies ready')
PY

echo "Running migrations and seeding database"
python manage.py migrate --noinput
python manage.py seed_reports || true

echo "Starting Gunicorn with Uvicorn workers (ASGI)"
exec gunicorn dashboard.asgi:application -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000 --workers 1
