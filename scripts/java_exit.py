"""java_exit.py - months left to retire each Java function, with lead time."""
from datetime import date

def months_between(a, b):
    return (b.year - a.year) * 12 + b.month - a.month

def late(functions, today, boundary=date(2030, 12, 31)):
    left = months_between(today, boundary)
    return [name for name, lead in functions.items() if lead > left - 6]

if __name__ == "__main__":
    print(late({"integration": 30, "portal": 12, "forms": 9}, date(2028, 7, 1)))
