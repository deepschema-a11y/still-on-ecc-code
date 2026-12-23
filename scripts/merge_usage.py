"""merge_usage.py - combines monthly usage exports, keeping totals and last use.

Each file: object,calls,last_used
"""
import csv
import sys

def merge(files):
    out = {}
    for rows in files:
        for r in rows:
            calls, last = out.get(r["object"], (0, ""))
            out[r["object"]] = (calls + int(r["calls"]), max(last, r["last_used"]))
    return out

if __name__ == "__main__":
    loaded = []
    for path in sys.argv[1:]:
        with open(path, newline="") as f:
            loaded.append(list(csv.DictReader(f)))
    print("object,calls,last_used")
    for name, (calls, last) in sorted(merge(loaded).items()):
        print(f"{name},{calls},{last}")
