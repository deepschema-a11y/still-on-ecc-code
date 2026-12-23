"""extracts.py - finds scheduled extracts whose output nobody opens.

extracts.csv: name,recipient,last_opened   (ISO date or empty)
"""
import csv
import sys
from datetime import date

def unread(rows, today, days=90):
    out = []
    for r in rows:
        opened = r["last_opened"]
        if not opened or (today - date.fromisoformat(opened)).days > days:
            out.append((r["name"], r["recipient"]))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for name, who in unread(list(csv.DictReader(f)), date.today()):
            print(f"{name}: ask {who or 'for an owner'}")
