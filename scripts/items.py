"""items.py - sorts readiness findings into now, later and check.

items.csv: item,area,relevant,can_prepare_now,effort    (effort 1-5)
"""
import csv
import sys

def sort_items(rows):
    out = {"prepare now": [], "during project": [], "not relevant": []}
    for r in rows:
        if r["relevant"] != "yes":
            out["not relevant"].append(r["item"])
        elif r["can_prepare_now"] == "yes":
            out["prepare now"].append(r["item"])
        else:
            out["during project"].append(r["item"])
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for label, items in sort_items(list(csv.DictReader(f))).items():
            print(f"{label} ({len(items)}): {', '.join(items[:8])}")
