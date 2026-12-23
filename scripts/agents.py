"""agents.py - approval rules that depend on a single or locked user.

rules.csv: rule,agent,agent_type,locked   (agent_type: user, role, position)
"""
import csv
import sys

def fragile(rows):
    out = []
    for r in rows:
        if r["locked"] == "yes":
            out.append((r["rule"], f"{r['agent']} is locked"))
        elif r["agent_type"] == "user":
            out.append((r["rule"], f"depends on {r['agent']}"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for rule, why in fragile(list(csv.DictReader(f))):
            print(f"{rule}: {why}")
