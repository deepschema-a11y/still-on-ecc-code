"""claims.py - lists claims that rest on old or secondary sources.

claims.csv: claim,source_type,checked_on    (source_type: contract, official, press, vendor)
"""
import csv
import sys
from datetime import date

def weak(rows, today, max_age=180):
    out = []
    for r in rows:
        stale = (today - date.fromisoformat(r["checked_on"])).days > max_age
        if r["source_type"] not in ("contract", "official") or stale:
            out.append(r["claim"])
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("\n".join(weak(list(csv.DictReader(f)), date.today())))
