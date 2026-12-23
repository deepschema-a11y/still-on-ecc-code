"""retention.py - lists record types past their retention period.

records.csv: type,latest_year,keep_years,legal_hold
"""
import csv
import sys

def overdue(rows, this_year):
    return [r["type"] for r in rows
            if r["legal_hold"] != "yes"
            and this_year - int(r["latest_year"]) > int(r["keep_years"])]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for name in overdue(list(csv.DictReader(f)), int(sys.argv[2])):
            print(name)
