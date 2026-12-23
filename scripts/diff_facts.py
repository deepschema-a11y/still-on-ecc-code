"""diff_facts.py - shows what changed between two snapshots of a fact file."""
import csv
import sys

def load(path, key):
    with open(path, newline="") as f:
        return {r[key]: r for r in csv.DictReader(f)}

def diff(old, new):
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = sorted((k, field, old[k][field], new[k][field])
                     for k in set(old) & set(new)
                     for field in new[k] if old[k].get(field) != new[k][field])
    return added, removed, changed

if __name__ == "__main__":
    key = sys.argv[3]
    added, removed, changed = diff(load(sys.argv[1], key), load(sys.argv[2], key))
    print("added:", added, "removed:", removed, sep=" ")
    for k, field, was, now in changed:
        print(f"{k}.{field}: {was} -> {now}")
