"""gate.py - records the answers to the development review."""
def review(req):
    reasons = []
    if req["months_of_use"] < 12:
        reasons.append("short remaining life")
    if req["standard_option"]:
        reasons.append("standard option exists")
    if req["modifies_sap_code"]:
        reasons.append("modifies SAP code")
    if not req["owner"]:
        reasons.append("no maintainer")
    return ("reconsider", reasons) if reasons else ("proceed", [])
