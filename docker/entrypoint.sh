#!/usr/bin/env bash
set -e

echo "Waiting for DB: $SYNC_DATABASE_URL"
python - <<'PY'
import os, time, sys
import psycopg2
url = os.environ.get("SYNC_DATABASE_URL")
if not url:
    print("SYNC_DATABASE_URL is not set", file=sys.stderr); sys.exit(1)
url = url.replace("postgresql+psycopg2://","postgresql://")
for i in range(60):
    try:
        conn = psycopg2.connect(url); conn.close()
        print("DB is ready"); break
    except Exception as e:
        print(f"DB not ready ({i+1}/60): {e}"); time.sleep(1)
else:
    sys.exit(1)
PY

echo "Running migrations…"
alembic upgrade head

echo "Starting Uvicorn…"
exec uvicorn app.main:app --host 0.0.0.0 --port 8000