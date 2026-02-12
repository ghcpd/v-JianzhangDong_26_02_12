from pathlib import Path
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except Exception:
    # lightweight fallback for environments where pandas/numpy wheels are unavailable
    from . import shim_pandas as pd
    PANDAS_AVAILABLE = False


def read_csv_safe(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"{path} not found")
    return pd.read_csv(path)
