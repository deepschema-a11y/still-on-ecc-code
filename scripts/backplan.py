"""backplan.py - latest start for each phase, working back from a go-live date."""
from datetime import date, timedelta

PHASES = [("assessment", 4), ("preparation", 8), ("build and convert", 12),
          ("test cycles", 6), ("cutover and hypercare", 3)]

def backplan(go_live, phases=PHASES, buffer_months=6):
    end = go_live - timedelta(days=30 * buffer_months)
    out = []
    for name, months in reversed(phases):
        start = end - timedelta(days=30 * months)
        out.append((name, start, end))
        end = start
    return list(reversed(out))

if __name__ == "__main__":
    for name, start, end in backplan(date(2030, 6, 30)):
        print(f"{name:<24}{start:%b %Y} to {end:%b %Y}")
