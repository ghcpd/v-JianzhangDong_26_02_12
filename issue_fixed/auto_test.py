import subprocess
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parent
LOG = ROOT / "logs" / "test_run.log"
REPORT = ROOT / "report.json"

import sys

def run_pytest():
    cmd = [sys.executable, "-m", "pytest", "issue_fixed", "-q"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("w", encoding="utf-8") as f:
        f.write(proc.stdout)
        if proc.stderr:
            f.write("\n--- STDERR ---\n")
            f.write(proc.stderr)
    return proc.returncode, proc.stdout + proc.stderr

def update_report(returncode, output):
    report = {}
    if REPORT.exists():
        report = json.loads(REPORT.read_text(encoding="utf-8"))
    entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "returncode": returncode,
        "summary": "all tests passed" if returncode == 0 else "tests failed",
    }
    report.setdefault("tests_run", []).append(entry)
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")

if __name__ == "__main__":
    rc, out = run_pytest()
    update_report(rc, out)
    raise SystemExit(rc)
