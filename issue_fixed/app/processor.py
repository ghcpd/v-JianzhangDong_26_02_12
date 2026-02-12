from pathlib import Path
from .utils import read_csv_safe

def load_inventory() :
    base_dir = Path(__file__).resolve().parent.parent
    data_path = base_dir / "data" / "sample_inventory.csv"
    return read_csv_safe(data_path)

def calculate_total_value(df):
    # support both real pandas DataFrame and our lightweight shim
    try:
        # pandas path
        df["total"] = df["quantity"] * df["price"]
        return float(df["total"].sum())
    except Exception:
        # shim path: df['quantity'] and df['price'] are lists
        q = df["quantity"]
        p = df["price"]
        return sum(a*b for a, b in zip(q, p))
