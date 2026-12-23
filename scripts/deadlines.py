"""deadlines.py - days from today to each date that affects your landscape.

products.csv columns: product,date,what_changes
"""
import csv
import sys
from datetime import date

def upcoming(rows, today):
    out = []
    for r in rows:
        days = (date.fromisoformat(r["date"]) - today).days
        out.append((days, r["product"], r["what_changes"]))
    return sorted(out)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for days, product, change in upcoming(list(csv.DictReader(f)), date.today()):
            state = "PASSED" if days < 0 else f"{days} days"
            print(f"{state:>10}  {product}: {change}")
