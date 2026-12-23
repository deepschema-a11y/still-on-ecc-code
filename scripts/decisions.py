"""decisions.py - lists decisions whose review date has arrived.

decisions.csv: id,decision,owner,made_on,review_on
"""
import csv
import sys
from datetime import date

def to_review(rows, today, ahead_days=30):
    return [(r["id"], r["decision"], r["owner"]) for r in rows
            if (date.fromisoformat(r["review_on"]) - today).days <= ahead_days]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for i, text, owner in to_review(list(csv.DictReader(f)), date.today()):
            print(f"{i}  {text}  ({owner})")
