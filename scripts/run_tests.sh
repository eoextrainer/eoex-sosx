#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

export PYTHONPATH=backend

./.venv/bin/python -m pytest -q backend/tests
./.venv/bin/python -m bandit -q -r backend/app

echo "Tests and security checks complete."
