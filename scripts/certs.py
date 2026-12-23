"""certs.py - days left on certificates listed in a CSV (name,expires,owner)."""
import csv
import sys
from datetime import date

def expiring(rows, today, within=60):
    out = []
    for r in rows:
        left = (date.fromisoformat(r["expires"]) - today).days
        if left <= within:
            out.append((left, r["name"], r["owner"]))
    return sorted(out)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for left, name, owner in expiring(list(csv.DictReader(f)), date.today()):
            print(f"{left:>4} days  {name}  ({owner})")
