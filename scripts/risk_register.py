"""risk_register.py - orders risks and lists those overdue for review.

risks.csv: id,risk,likelihood,impact,control_strength,owner,next_review
(likelihood and impact 1-5; control_strength 0-4)
"""
import csv
import sys
from datetime import date

def residual(r):
    inherent = int(r["likelihood"]) * int(r["impact"])
    return round(inherent * (1 - 0.2 * int(r["control_strength"])), 1)

def overdue(rows, today):
    return [r["id"] for r in rows
            if not r["owner"] or date.fromisoformat(r["next_review"]) < today]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        rows = list(csv.DictReader(f))
    for r in sorted(rows, key=residual, reverse=True):
        print(f"{residual(r):>5}  {r['id']}  {r['risk']}")
    print("needs attention:", ", ".join(overdue(rows, date.today())) or "none")
