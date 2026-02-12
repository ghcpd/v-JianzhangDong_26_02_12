# Minimal shim of pandas with just enough functionality for the tests.
# - read_csv(path) -> DataFrame
# - DataFrame supports column access df["col"] returning Series
# - Series supports elementwise multiplication and sum()

import csv
from pathlib import Path
from typing import List, Any

class Series:
    def __init__(self, values: List[Any]):
        self._values = values

    def __mul__(self, other):
        if isinstance(other, Series):
            return Series([a * b for a, b in zip(self._values, other._values)])
        else:
            return Series([a * other for a in self._values])

    def sum(self):
        return sum(self._values)

    def __iter__(self):
        return iter(self._values)

    def __len__(self):
        return len(self._values)

    def __repr__(self):
        return f"Series({self._values!r})"

class DataFrame:
    def __init__(self, data: dict):
        self._data = data

    def __getitem__(self, key):
        col = self._data.get(key)
        if col is None:
            raise KeyError(key)
        return Series(col)

    def __setitem__(self, key, value):
        if isinstance(value, Series):
            self._data[key] = list(value._values)
        elif isinstance(value, list):
            self._data[key] = value
        else:
            # scalar: broadcast
            length = len(next(iter(self._data.values())))
            self._data[key] = [value] * length

    def to_dict(self):
        return dict(self._data)

    def __repr__(self):
        return f"DataFrame({self._data!r})"

def read_csv(path: Path) -> DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(path)
    with path.open(newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        cols = {}
        for row in reader:
            for k, v in row.items():
                # try convert to int/float
                try:
                    if '.' in v:
                        val = float(v)
                    else:
                        val = int(v)
                except Exception:
                    val = v
                cols.setdefault(k, []).append(val)
    return DataFrame(cols)
