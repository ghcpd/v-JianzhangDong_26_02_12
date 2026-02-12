from pathlib import Path
from .utils import read_csv_safe

def load_inventory() :
    base_dir = Path(__file__).resolve().parent.parent
    data_path = base_dir / "data" / "sample_inventory.csv"
    return read_csv_safe(data_path)

def calculate_total_value(df):
    df["total"] = df["quantity"] * df["price"]
    return df["total"].sum()
