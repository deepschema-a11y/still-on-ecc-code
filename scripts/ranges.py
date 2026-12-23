"""ranges.py - low and high totals from paired estimates."""
def bounds(lines):
    """lines: {name: (low, high)}"""
    return sum(v[0] for v in lines.values()), sum(v[1] for v in lines.values())

def widest(lines, n=3):
    return sorted(lines, key=lambda k: lines[k][1] - lines[k][0], reverse=True)[:n]
