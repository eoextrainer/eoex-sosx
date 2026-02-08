#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

export PYTHONPATH=backend

./.venv/bin/ptw --quiet --runner "./.venv/bin/python -m pytest -q backend/tests" --notify
