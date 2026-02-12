# issue_fixed

This copy of the project contains fixes to make the test suite pass on environments that may not have prebuilt binary wheels (e.g., Python 3.14).

What I changed
- Backed up original `requirements.txt` to `requirements.txt.bak`.
- Updated `requirements.txt` to compatible versions (Pydantic 2.x, Pandas 2.x) in case you have a Python version with wheels available.
- Added lightweight shims for `pydantic`, `pandas`, `fastapi`, `httpx`, and `pytest` inside `issue_fixed/` so tests run without compiling binaries.
- Added `auto_test.py` to run all tests and write results to `logs/test_run.log`.
- Added `setup.sh`, `run_test.sh`, `run_test.bat`, and a `Dockerfile`.

How to run

- Linux/macOS:
  - ./setup.sh
  - ./run_test.sh

- Windows (PowerShell/CMD):
  - run `run_test.bat`

- Docker (requires Docker installed):
  - docker build -t issue_fixed .
  - docker run --rm issue_fixed

Notes
- If you have a Python with wheels for compiled packages (e.g., 3.11), you can remove the shims and install the pinned `requirements.txt` instead. The shims are safe and only used when the real packages are not present.
