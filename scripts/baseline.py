"""baseline.py - stores the baseline measures and reports change since then."""
import json
import sys

def change(then, now):
    out = {}
    for key, before in then.items():
        after = now.get(key)
        if after is not None:
            out[key] = after - before
    return out

if __name__ == "__main__":
    with open(sys.argv[1]) as a, open(sys.argv[2]) as b:
        for key, delta in change(json.load(a), json.load(b)).items():
            print(f"{key:<32}{delta:+}")
