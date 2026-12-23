"""patch_backlog.py - finds security notes older than the policy allows.

notes.csv: note,priority,released,applied,applicable
"""
import csv
import sys
from datetime import date

LIMIT_DAYS = {"very high": 14, "high": 30, "medium": 90, "low": 365}

def overdue(rows, today):
    out = []
    for r in rows:
        if r["applicable"] != "yes" or r["applied"]:
            continue
        age = (today - date.fromisoformat(r["released"])).days
        late = age - LIMIT_DAYS[r["priority"].lower()]
        if late > 0:
            out.append((late, r["note"], r["priority"]))
    return sorted(out, reverse=True)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for late, note, priority in overdue(list(csv.DictReader(f)), date.today()):
            print(f"note {note} ({priority}) is {late} days past the limit")
