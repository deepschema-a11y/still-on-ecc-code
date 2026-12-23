"""platform_gaps.py - shows where a platform layer ends before the planned exit."""
from datetime import date

def gaps(layers, exit_date):
    """layers: list of (name, support_end). Returns layers ending early, soonest first."""
    return sorted(((end, name) for name, end in layers if end < exit_date))

if __name__ == "__main__":
    layers = [("database", date(2028, 12, 31)), ("operating system", date(2031, 5, 31)),
              ("hardware warranty", date(2027, 9, 30)), ("storage", date(2029, 3, 31))]
    for end, name in gaps(layers, date(2030, 6, 30)):
        print(f"{name}: ends {end}")
