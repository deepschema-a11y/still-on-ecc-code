"""exposure.py - orders network paths by how much they expose.

paths.csv: name,from_zone,to,port,encrypted,authenticated,needed
"""
import csv
import sys

ZONE = {"internet": 4, "partner": 3, "office": 2, "server": 1}

def weight(r):
    w = ZONE.get(r["from_zone"], 4)
    if r["encrypted"] != "yes":
        w *= 2
    if r["authenticated"] != "yes":
        w *= 2
    return w

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        rows = list(csv.DictReader(f))
    for r in sorted(rows, key=weight, reverse=True):
        action = "" if r["needed"] == "yes" else "  <- close"
        print(f"{weight(r):>3}  {r['name']} {r['port']}{action}")
