"""duplicates.py - candidate duplicate partners by normalised name and city."""
import csv
import re
import sys
from collections import defaultdict

LEGAL = r"\b(ltd|limited|gmbh|ag|inc|llc|sa|bv|plc)\b"

def norm(text):
    text = re.sub(LEGAL, "", text.lower())
    return re.sub(r"[^a-z0-9]", "", text)

def groups(rows):
    found = defaultdict(list)
    for r in rows:
        found[(norm(r["name"]), norm(r["city"]))].append(r["id"])
    return [ids for ids in found.values() if len(ids) > 1]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for ids in groups(list(csv.DictReader(f))):
            print(", ".join(ids))
