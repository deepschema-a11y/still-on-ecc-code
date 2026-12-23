"""idle_systems.py - proposes systems to retire or review.

landscape.csv: sid,role,prod_data,owner,logons_90d,last_patch_days
"""
import csv
import sys

def review(rows):
    out = []
    for r in rows:
        if r["role"] == "production":
            continue
        why = []
        if int(r["logons_90d"]) < 5:
            why.append("almost unused")
        if r["prod_data"] == "yes" and int(r["last_patch_days"]) > 180:
            why.append("real data, unpatched")
        if not r["owner"]:
            why.append("no owner")
        if why:
            out.append((r["sid"], why))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for sid, why in review(list(csv.DictReader(f))):
            print(f"{sid}: {', '.join(why)}")
