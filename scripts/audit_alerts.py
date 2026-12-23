"""audit_alerts.py - raises alerts from exported audit events.

events.csv: time,user,event,terminal
"""
import csv
import sys
from collections import Counter

SENSITIVE = {"debug_in_production", "role_change", "user_created", "table_edit"}

def alerts(rows, failed_limit=5):
    out = [f"{r['time']} {r['user']}: {r['event']}" for r in rows if r["event"] in SENSITIVE]
    failed = Counter(r["user"] for r in rows if r["event"] == "logon_failed")
    out += [f"{user}: {n} failed logons" for user, n in failed.items() if n >= failed_limit]
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("\n".join(alerts(list(csv.DictReader(f)))) or "nothing to report")
