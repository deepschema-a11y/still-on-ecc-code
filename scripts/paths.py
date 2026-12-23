"""paths.py - rules out paths that a system does not qualify for."""
def eligible(system):
    """system: dict with ehp (int), hana (bool), size_tb (float)."""
    paths = ["third-party support", "customer-specific", "replacement"]
    if system["ehp"] >= 6:
        paths.append("extended maintenance")
    if system["size_tb"] >= 2:
        note = "transition option" if system["hana"] else "transition option (after HANA)"
        paths.append(note)
    return sorted(paths)

if __name__ == "__main__":
    print(eligible({"ehp": 7, "hana": False, "size_tb": 3.1}))
