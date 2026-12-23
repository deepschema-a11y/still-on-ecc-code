"""shelfware.py - compares licences owned with licences measured in use.

licences.csv: metric,owned,used,annual_fee
"""
import csv
import sys

def unused(rows):
    out = []
    for r in rows:
        owned, used = float(r["owned"]), float(r["used"])
        if owned > used:
            share = (owned - used) / owned
            out.append((round(float(r["annual_fee"]) * share), r["metric"]))
    return sorted(out, reverse=True)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for amount, metric in unused(list(csv.DictReader(f))):
            print(f"{amount:>10,}  {metric}")
