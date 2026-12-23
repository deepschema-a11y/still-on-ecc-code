"""estimate.py - a simple expected value from low, likely and high days."""
def expected(low, likely, high):
    return (low + 4 * likely + high) / 6

def total(items):
    return round(sum(expected(*i) for i in items), 1)
