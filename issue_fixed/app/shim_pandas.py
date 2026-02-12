from pathlib import Path

class DataFrame:
    def __init__(self, data):
        # data: list of dicts or dict of lists
        if isinstance(data, list):
            # list of dicts -> dict of lists
            cols = {}
            for row in data:
                for k, v in row.items():
                    cols.setdefault(k, []).append(v)
            self._data = cols
        else:
            self._data = dict(data)

    def __getitem__(self, key):
        return self._data[key]

    def __setitem__(self, key, value):
        # allow broadcasting when value is scalar or list
        if hasattr(value, '__iter__') and not isinstance(value, (str, bytes)):
            self._data[key] = list(value)
        else:
            # scalar -> repeat
            length = len(next(iter(self._data.values()))) if self._data else 0
            self._data[key] = [value] * length

    def sum(self):
        total = 0
        # flatten if list
        for v in self._data:
            try:
                total += sum(self._data[v])
            except Exception:
                pass
        return total

    def to_dicts(self):
        # return list of row dicts
        keys = list(self._data.keys())
        length = len(self._data[keys[0]]) if keys else 0
        rows = []
        for i in range(length):
            row = {k: self._data[k][i] for k in keys}
            rows.append(row)
        return rows

    # helper for df['total'].sum() usage
    def column_sum(self, col):
        return sum(self._data[col])


def read_csv(path: Path):
    rows = []
    with open(path, 'r', encoding='utf-8') as f:
        header = None
        for line in f:
            parts = [p.strip() for p in line.strip().split(',')]
            if header is None:
                header = parts
                continue
            row = {}
            for i, h in enumerate(header):
                val = parts[i]
                # try to coerce to number
                try:
                    if '.' in val:
                        v = float(val)
                    else:
                        v = int(val)
                except Exception:
                    v = val
                row[h] = v
            rows.append(row)
    # transform to dict of lists
    cols = {}
    for r in rows:
        for k, v in r.items():
            cols.setdefault(k, []).append(v)
    return DataFrame(cols)
