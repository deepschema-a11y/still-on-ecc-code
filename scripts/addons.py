"""addons.py - lists add-ons whose vendor support ends before your planned exit."""
import csv
import sys
from datetime import date

def short(rows, exit_date):
    out = []
    for r in rows:
        end = r["vendor_support_end"]
        if not end:
            out.append((r["name"], "no written answer"))
        elif date.fromisoformat(end) < exit_date:
            out.append((r["name"], f"support ends {end}"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for name, why in short(list(csv.DictReader(f)), date.fromisoformat(sys.argv[2])):
            print(f"{name}: {why}")
