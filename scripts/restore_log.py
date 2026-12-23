"""restore_log.py - checks restore tests against the recovery time target."""
from datetime import date

def assess(tests, target_hours, today, max_age_days=190):
    """tests: list of (date, hours, success). Returns a list of concerns."""
    good = [(d, h) for d, h, ok in tests if ok]
    if not good:
        return ["no successful restore on record"]
    last, hours = max(good)
    out = []
    if (today - last).days > max_age_days:
        out.append(f"last good restore was {last}")
    if hours > target_hours:
        out.append(f"restore took {hours} h against a target of {target_hours} h")
    return out
