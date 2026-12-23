"""bp_clean.py - flags master records that would fail or should not be converted.

masters.csv: id,kind,name,country,postcode,tax_id,last_activity_year,blocked
"""
import csv
import sys
from collections import Counter

def issues(r, current_year=2027):
    out = []
    if not r["country"]:
        out.append("no country")
    if not r["postcode"]:
        out.append("no postcode")
    if current_year - int(r["last_activity_year"] or 0) > 5 and r["blocked"] != "yes":
        out.append("inactive, not blocked")
    return out

def duplicates(rows):
    keys = Counter((r["kind"], r["tax_id"]) for r in rows if r["tax_id"])
    return [k for k, n in keys.items() if n > 1]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        rows = list(csv.DictReader(f))
    print(sum(bool(issues(r)) for r in rows), "records with issues of", len(rows))
    print("possible duplicates:", len(duplicates(rows)))
