"""Build weekly and monthly US gasoline price CSVs, in current and today's dollars,
from the frozen FRED downloads of EIA and BLS series in archive/.

Run from the repo root: python3 scripts/build.py
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
D = ROOT / "data"


def fred(series):
    with open(A / f"{series}.csv") as f:
        r = csv.reader(f)
        next(r)
        return {d: float(v) for d, v in r if v not in ("", ".")}


def write(name, rows):
    with open(D / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows))


if __name__ == "__main__":
    D.mkdir(exist_ok=True)
    gas, cpi = fred("GASREGW"), fred("CPIAUCNS")
    base_month = max(cpi)  # prices restated in dollars of the latest CPI month
    base = cpi[base_month]
    weekly = []
    monthly = defaultdict(list)
    for d in sorted(gas):
        m = d[:7] + "-01"
        monthly[m].append(gas[d])
        row = {"week": d, "price_usd": f"{gas[d]:.3f}"}
        row["price_real_usd"] = f"{gas[d] * base / cpi[m]:.3f}" if m in cpi else ""
        weekly.append(row)
    write("weekly.csv", weekly)
    rows = []
    for m in sorted(monthly):
        if len(monthly[m]) < 4:  # partial months (start and end of series, 1990-91 gap in the source)
            continue
        avg = sum(monthly[m]) / len(monthly[m])
        rows.append({"month": m, "price_usd": f"{avg:.3f}", "weeks": len(monthly[m]),
                     "cpi_u": cpi.get(m, ""),
                     "price_real_usd": f"{avg * base / cpi[m]:.3f}" if m in cpi else ""})
    write("monthly.csv", rows)
    print("real prices in dollars of", base_month)
