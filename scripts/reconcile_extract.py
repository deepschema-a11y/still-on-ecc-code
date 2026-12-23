"""reconcile_extract.py - checks that an extract matches the source totals."""
def mismatches(source, extract):
    """Both: {table: (row_count, amount_total)}."""
    out = []
    for table, expected in source.items():
        got = extract.get(table)
        if got is None:
            out.append((table, "missing"))
        elif got[0] != expected[0] or abs(got[1] - expected[1]) > 0.005:
            out.append((table, f"source {expected}, extract {got}"))
    return out
