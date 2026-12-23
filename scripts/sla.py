"""sla.py - share of tickets resolved within target, by priority."""
TARGET_HOURS = {"very high": 4, "high": 8, "medium": 40, "low": 80}

def attainment(tickets):
    """tickets: list of (priority, hours_to_resolve)."""
    out = {}
    for priority, target in TARGET_HOURS.items():
        mine = [h for p, h in tickets if p == priority]
        if mine:
            out[priority] = round(sum(h <= target for h in mine) / len(mine), 2)
    return out
