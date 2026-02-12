import subprocess
import sys
from pathlib import Path

log_file = Path("logs/test_run.log")
log_file.parent.mkdir(exist_ok=True)

with open(log_file, "w") as f:
    result = subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"], stdout=f, stderr=f)

sys.exit(result.returncode)