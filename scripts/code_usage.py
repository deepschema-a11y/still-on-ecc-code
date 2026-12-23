"""code_usage.py - splits custom objects into used, unused and unknown.

objects.csv: object,type,process        usage.csv: object,calls,last_used
"""
import csv
import sys

def classify(objects, usage, months_observed, needed=13):
    seen = {u["object"]: int(u["calls"]) for u in usage}
    out = {"used": [], "unused": [], "unknown": []}
    for o in objects:
        if seen.get(o["object"], 0) > 0:
            out["used"].append(o["object"])
        elif months_observed >= needed:
            out["unused"].append(o["object"])
        else:
            out["unknown"].append(o["object"])
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as a, open(sys.argv[2], newline="") as b:
        result = classify(list(csv.DictReader(a)), list(csv.DictReader(b)), int(sys.argv[3]))
    for label, items in result.items():
        print(f"{label}: {len(items)}")
