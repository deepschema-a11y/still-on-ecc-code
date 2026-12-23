"""delays.py - totals schedule slip by cause.

slips.csv: date,cause,weeks
"""
import csv
import sys
from collections import Counter

def totals(rows):
    c = Counter()
    for r in rows:
        c[r["cause"]] += int(r["weeks"])
    return c.most_common()

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for cause, weeks in totals(list(csv.DictReader(f))):
            print(f"{weeks:>4} weeks  {cause}")
