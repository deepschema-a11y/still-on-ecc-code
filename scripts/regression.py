"""regression.py - selects tests to run for a change.

tests.csv: test,process,objects,minutes     (objects separated by spaces)
"""
def select(tests, changed_objects, always=("month-end close", "payment run")):
    chosen = []
    for t in tests:
        touches = set(t["objects"].split()) & set(changed_objects)
        if touches or t["process"] in always:
            chosen.append(t["test"])
    return chosen

def minutes(tests, chosen):
    return sum(int(t["minutes"]) for t in tests if t["test"] in chosen)
