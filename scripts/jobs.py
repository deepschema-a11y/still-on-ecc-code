"""jobs.py - flags periodic jobs that are risky to leave as they are.

jobs.csv: name,user,user_type,frequency,avg_minutes,prev_minutes,owner,failures_30d
"""
import csv
import sys

def concerns(j):
    out = []
    if j["user_type"] == "dialog":
        out.append("runs as a person")
    if not j["owner"]:
        out.append("no owner")
    if float(j["avg_minutes"]) > 1.5 * float(j["prev_minutes"] or j["avg_minutes"]):
        out.append("runtime grew by half")
    if int(j["failures_30d"]) > 0:
        out.append("recent failures")
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for j in csv.DictReader(f):
            found = concerns(j)
            if found:
                print(f"{j['name']}: {', '.join(found)}")
