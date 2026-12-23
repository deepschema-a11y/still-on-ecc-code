"""incidents.py - groups past support tickets by the kind of help needed.

tickets.csv columns: id,opened,kind,priority   (kind: defect, legal, security, howto, upgrade)
"""
import csv
import sys
from collections import Counter

def profile(rows):
    kinds = Counter(r["kind"] for r in rows)
    urgent = Counter(r["kind"] for r in rows if r["priority"] in ("very high", "high"))
    return [(k, n, urgent[k]) for k, n in kinds.most_common()]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for kind, total, urgent in profile(list(csv.DictReader(f))):
            print(f"{kind:<10}{total:>5} tickets, {urgent:>4} urgent")
