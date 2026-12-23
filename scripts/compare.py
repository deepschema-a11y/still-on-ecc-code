"""compare.py - compares key figures exported before and after a change."""
import csv
import sys

def load(path):
    with open(path, newline="") as f:
        return {r["key"]: float(r["value"]) for r in csv.DictReader(f)}

def differences(before, after, tolerance=0.005):
    out = []
    for key in sorted(set(before) | set(after)):
        a, b = before.get(key), after.get(key)
        if a is None or b is None or abs(a - b) > tolerance:
            out.append((key, a, b))
    return out

if __name__ == "__main__":
    found = differences(load(sys.argv[1]), load(sys.argv[2]))
    for key, a, b in found:
        print(f"{key}: before {a}, after {b}")
    sys.exit(1 if found else 0)
