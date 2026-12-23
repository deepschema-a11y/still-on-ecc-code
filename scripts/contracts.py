"""contracts.py - lists notice dates coming up.

contracts.csv: name,renews_on,notice_months,owner
"""
import csv
import sys
from datetime import date

def notice_date(renews_on, months):
    m = renews_on.month - 1 - months
    year, month = renews_on.year + m // 12, m % 12 + 1
    return date(year, month, min(renews_on.day, 28))

def due(rows, today, window=180):
    out = []
    for r in rows:
        d = notice_date(date.fromisoformat(r["renews_on"]), int(r["notice_months"]))
        if 0 <= (d - today).days <= window:
            out.append((d.isoformat(), r["name"], r["owner"]))
    return sorted(out)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for when, name, owner in due(list(csv.DictReader(f)), date.today()):
            print(f"{when}  {name}  ({owner or 'no owner'})")
