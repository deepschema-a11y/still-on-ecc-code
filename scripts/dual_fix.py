"""dual_fix.py - late corrections that have not reached the new system.

fixes.csv: id,summary,in_ecc,in_new   (yes/no)
"""
import csv
import sys

def missing_in_new(rows):
    return [(r["id"], r["summary"]) for r in rows
            if r["in_ecc"] == "yes" and r["in_new"] != "yes"]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for i, text in missing_in_new(list(csv.DictReader(f))):
            print(i, text)
