"""blackouts.py - finds proposed change dates that fall inside business blackout periods."""
from datetime import date

def clashes(changes, blackouts):
    """changes: {name: date}; blackouts: list of (start, end, reason)."""
    out = []
    for name, day in changes.items():
        for start, end, reason in blackouts:
            if start <= day <= end:
                out.append((name, reason))
    return out

if __name__ == "__main__":
    print(clashes({"kernel update": date(2027, 12, 30)},
                  [(date(2027, 12, 20), date(2028, 1, 10), "year end")]))
