"""scenarios.py - compares response effort for events under two arrangements."""
EVENTS = [("new tax rate", 3, 25), ("new statutory report", 15, 90),
          ("critical security flaw", 5, 30), ("database upgrade forced", 40, 120)]

def table(events=EVENTS, day_rate=900):
    for name, supported, alone in events:
        yield name, supported * day_rate, alone * day_rate

if __name__ == "__main__":
    for name, with_support, without in table():
        print(f"{name:<26}{with_support:>10,}{without:>10,}")
