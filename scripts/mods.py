"""mods.py - groups modifications by age and reason to plan their removal.

mods.csv: object,made_year,reason,note_available
"""
import csv
import sys

def candidates(rows):
    reset = [r["object"] for r in rows if r["note_available"] == "yes"]
    unknown = [r["object"] for r in rows if not r["reason"]]
    return reset, unknown

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        reset, unknown = candidates(list(csv.DictReader(f)))
    print("may return to standard:", ", ".join(reset))
    print("reason unknown:", ", ".join(unknown))
