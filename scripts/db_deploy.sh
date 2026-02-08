#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

export PYTHONPATH=backend

./.venv/bin/python -m alembic -c backend/alembic.ini upgrade head
./.venv/bin/python -m app.db.metadata_deploy
./.venv/bin/python -m app.db.seed

echo "Database schema and seed complete."
