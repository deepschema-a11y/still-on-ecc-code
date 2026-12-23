"""requests.py - sorts change requests by the interim rule."""
def decide(request, months_left):
    """request: dict with kind, payback_months."""
    if request["kind"] in ("fault", "legal", "security"):
        return "do"
    payback = request.get("payback_months")
    if payback is None:
        return "needs a business case"
    return "do" if payback <= months_left / 2 else "hold for new system"
