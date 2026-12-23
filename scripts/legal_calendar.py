"""legal_calendar.py - upcoming legal changes without an owner or a solution.

changes.csv: country,change,effective,owner,solution
"""
import csv
import sys
from datetime import date

def open_items(rows, today, horizon_days=540):
    out = []
    for r in rows:
        days = (date.fromisoformat(r["effective"]) - today).days
        if days <= horizon_days and not (r["owner"] and r["solution"]):
            out.append((days, r["country"], r["change"]))
    return sorted(out)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for days, country, change in open_items(list(csv.DictReader(f)), date.today()):
            print(f"{days:>5} days  {country}: {change}")
