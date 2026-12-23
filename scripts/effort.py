"""effort.py - shares of team time by kind of work.

time.csv: person,week,kind,hours     (kind: run, change, prepare)
"""
import csv
import sys
from collections import Counter

def shares(rows):
    c = Counter()
    for r in rows:
        c[r["kind"]] += float(r["hours"])
    total = sum(c.values())
    return {k: round(v / total, 2) for k, v in c.items()} if total else {}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print(shares(list(csv.DictReader(f))))
