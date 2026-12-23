"""bus_factor.py - areas with fewer than two people able to work alone.

skills.csv: area,person,level   (level: alone, with_help, none)
"""
import csv
import sys
from collections import defaultdict

def exposed(rows):
    able = defaultdict(list)
    for r in rows:
        able[r["area"]]
        if r["level"] == "alone":
            able[r["area"]].append(r["person"])
    return {a: p for a, p in able.items() if len(p) < 2}

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for area, people in exposed(list(csv.DictReader(f))).items():
            print(f"{area}: {', '.join(people) or 'nobody'}")
