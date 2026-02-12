#!/usr/bin/env bash
set -euo pipefail
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt || echo "Some packages may require compilation; shims are available in the repo to run tests without building native extensions."
python auto_test.py
