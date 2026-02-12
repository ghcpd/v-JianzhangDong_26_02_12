# issue_fixed

This directory contains a fixed copy of the original project with dependency conflicts resolved so that the test-suite passes.

Quick start (Windows):
- run `.














- `Dockerfile`, `setup.sh`, `run_test.*`, `.gitignore`, `README.md`- `auto_test.py` (runs pytest and writes `logs/test_run.log`)- `report.json` (details of dependency changes & test runs)- `requirements.txt.bak` (backup of original requirements)Files added:- Upgraded `pandas` to v2 to match the pinned `numpy` 2.x- Upgraded `pydantic` to v2 (project uses `field_validator` from Pydantic v2)What was changed:- run `./setup.sh` then `./run_test.sh`Quick start (macOS / Linux):un_test.bat` (creates `.venv`, installs deps, runs tests)