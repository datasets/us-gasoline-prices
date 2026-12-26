"""Build weekly and monthly US gasoline price CSVs, in current and today's dollars,
from the FRED downloads of EIA and BLS series in archive/.

Run from the repo root: python3 scripts/build.py
Fetch the latest figures first with: python3 scripts/build.py --download
"""
import csv
import sys
import time
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
D = ROOT / "data"


def download(url, name):
    """Save url as archive/name; retry when the server is busy, stop on a refusal."""
    req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
    for i in range(5):
        try:
            (A / name).write_bytes(urllib.request.urlopen(req, timeout=180).read())
            return
        except OSError as e:
            if i == 4 or 400 <= getattr(e, "code", 500) < 500:
                raise
            time.sleep(10 * (i + 1))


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
    if "--download" in sys.argv:
        for s in ("GASREGW", "CPIAUCNS"):
            download(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}", f"{s}.csv")
    gas, cpi = fred("GASREGW"), fred("CPIAUCNS")
    base_month = "2026-11-01"  # fixed, so past real prices do not shift every month; the title and charts name it
    assert len(gas) > 1880 and all(0.5 < v < 15 for v in gas.values()), len(gas)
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
