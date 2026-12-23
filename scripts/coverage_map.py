"""coverage_map.py - which key processes still lack documentation or tests."""
def gaps(processes):
    """processes: list of dicts with name, documented, tested, owner."""
    out = []
    for p in processes:
        missing = [k for k in ("documented", "tested", "owner") if not p.get(k)]
        if missing:
            out.append((p["name"], missing))
    return out
