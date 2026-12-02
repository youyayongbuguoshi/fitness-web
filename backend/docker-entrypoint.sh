#!/bin/sh
set -e

echo "[backend] running alembic migration..."
alembic upgrade head

echo "[backend] starting uvicorn on 0.0.0.0:8000"
exec uvicorn app.app:app --host 0.0.0.0 --port 8000
