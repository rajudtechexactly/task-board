#!/usr/bin/env bash
set -e

echo "Waiting for database at ${DB_HOST}:${DB_PORT}..."
python - <<'PY'
import os
import time
import psycopg2

host = os.getenv("DB_HOST", "db")
port = int(os.getenv("DB_PORT", "5432"))
user = os.getenv("DB_USERNAME", "postgres")
password = os.getenv("DB_PASSWORD", "")
dbname = os.getenv("DB_DATABASE", "task_board")

for attempt in range(30):
    try:
        conn = psycopg2.connect(
            host=host, port=port, user=user, password=password, dbname=dbname
        )
        conn.close()
        print("Database is ready.")
        break
    except Exception as exc:
        print(f"  attempt {attempt + 1}/30: {exc}")
        time.sleep(2)
else:
    raise SystemExit("Database not reachable after 60s")
PY

echo "Running migrations..."
alembic upgrade head

# Optionally create a super admin on startup (controlled by SEED_SUPER_ADMIN).
case "$(printf '%s' "${SEED_SUPER_ADMIN:-}" | tr '[:upper:]' '[:lower:]')" in
  1|true|yes)
    echo "Seeding super admin..."
    python -m scripts.seed_superadmin || echo "  super-admin seeding skipped/failed"
    ;;
esac

echo "Starting API server..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
