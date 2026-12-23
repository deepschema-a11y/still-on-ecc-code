"""tech_users.py - ranks technical accounts for cleanup.

tech.csv: user,interfaces,rfc_wildcard,password_age_days,owner
"""
import csv
import sys

def priority(r):
    p = 0
    p += 4 if r["rfc_wildcard"] == "yes" else 0
    p += 3 if len(r["interfaces"].split()) > 1 else 0
    p += 2 if int(r["password_age_days"]) > 365 else 0
    p += 2 if not r["owner"] else 0
    return p

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for r in sorted(csv.DictReader(f), key=priority, reverse=True):
            print(f"{priority(r):>3}  {r['user']}")
