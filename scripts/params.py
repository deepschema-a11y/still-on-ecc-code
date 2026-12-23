"""params.py - compares profile parameters with your baseline.

baseline.csv: parameter,operator,value       actual.csv: parameter,value
operator: eq, min or max
"""
import csv
import sys

def compare(baseline, actual):
    have = {r["parameter"]: r["value"] for r in actual}
    out = []
    for r in baseline:
        name, op, want = r["parameter"], r["operator"], r["value"]
        value = have.get(name)
        if value is None:
            out.append((name, "not reported"))
        elif op == "eq" and value != want:
            out.append((name, f"{value}, expected {want}"))
        elif op == "min" and float(value) < float(want):
            out.append((name, f"{value}, expected at least {want}"))
        elif op == "max" and float(value) > float(want):
            out.append((name, f"{value}, expected at most {want}"))
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as a, open(sys.argv[2], newline="") as b:
        for name, finding in compare(list(csv.DictReader(a)), list(csv.DictReader(b))):
            print(f"{name}: {finding}")
