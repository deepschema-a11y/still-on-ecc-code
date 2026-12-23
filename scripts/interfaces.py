"""interfaces.py - ranks interfaces by how much attention they need.

interfaces.csv: name,direction,external,protocol,owner,monitored,last_traffic_days,process_critical
"""
import csv
import sys

WEAK = {"ftp", "http", "rfc-unencrypted", "telnet"}

def score(r):
    s = 0
    s += 3 if r["external"] == "yes" else 0
    s += 3 if r["process_critical"] == "yes" else 0
    s += 3 if r["protocol"].lower() in WEAK else 0
    s += 2 if not r["owner"] else 0
    s += 2 if r["monitored"] != "yes" else 0
    s += 1 if int(r["last_traffic_days"]) > 180 else 0
    return s

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        rows = sorted(csv.DictReader(f), key=score, reverse=True)
    for r in rows:
        print(f"{score(r):>3}  {r['name']}")
