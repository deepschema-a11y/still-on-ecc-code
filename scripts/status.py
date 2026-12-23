"""status.py - builds a short monthly status from the measures."""
def status(measures, targets):
    """Both are dicts with the same keys; lower is better for every measure."""
    lines = []
    for key, value in measures.items():
        target = targets[key]
        mark = "ok" if value <= target else "ATTENTION"
        lines.append(f"{key:<32}{value:>6}  target {target:<6} {mark}")
    return "\n".join(lines)
