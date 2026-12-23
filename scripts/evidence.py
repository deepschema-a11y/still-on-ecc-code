"""evidence.py - checks that each control has recent evidence on file."""
from datetime import date

REQUIRED = {"access review": 100, "restore test": 190, "patch report": 40,
            "risk review": 100, "legal calendar review": 100}

def missing(latest, today):
    """latest: {control: date of newest evidence}."""
    out = []
    for control, max_age in REQUIRED.items():
        when = latest.get(control)
        if when is None or (today - when).days > max_age:
            out.append(control)
    return out
