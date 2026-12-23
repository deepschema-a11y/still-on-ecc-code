"""triggers.py - shows which triggers have fired or are close.

triggers.csv: name,current,threshold,direction,action   (direction: above, below)
"""
import csv
import sys

def status(row):
    now, limit = float(row["current"]), float(row["threshold"])
    if row["direction"] == "above":
        fired, near = now > limit, now > 0.8 * limit
    else:
        fired, near = now < limit, now < 1.2 * limit
    return "FIRED" if fired else "near" if near else "ok"

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for r in csv.DictReader(f):
            s = status(r)
            if s != "ok":
                print(f"{s:<6}{r['name']}: {r['action']}")
