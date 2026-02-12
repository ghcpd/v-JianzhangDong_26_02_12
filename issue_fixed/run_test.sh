#!/usr/bin/env bash
set -euo pipefail
. .venv/bin/activate
python auto_test.py
cat logs/test_run.log
