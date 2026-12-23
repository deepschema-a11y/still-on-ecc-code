"""access_review.py - flags accounts that need a decision.

users.csv: user,type,profiles,last_logon_days,locked,owner
"""
import csv
import sys

BROAD = {"SAP_ALL", "SAP_NEW"}

def findings(r):
    out = []
    profiles = set(r["profiles"].split())
    if profiles & BROAD:
        out.append("broad profile")
    if r["locked"] != "yes" and int(r["last_logon_days"]) > 90:
        out.append("unused but unlocked")
    if r["type"] in ("system", "service") and not r["owner"]:
        out.append("technical user without owner")
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for r in csv.DictReader(f):
            found = findings(r)
            if found:
                print(f"{r['user']}: {', '.join(found)}")
