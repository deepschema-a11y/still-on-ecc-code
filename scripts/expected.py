"""expected.py - expected yearly loss from a few named scenarios."""
def expected_loss(scenarios):
    """scenarios: list of (name, probability_low, probability_high, cost)."""
    low = sum(p_low * cost for _, p_low, _, cost in scenarios)
    high = sum(p_high * cost for _, _, p_high, cost in scenarios)
    return round(low), round(high)

if __name__ == "__main__":
    print(expected_loss([("month-end outage", 0.05, 0.15, 400_000),
                         ("missed legal change", 0.10, 0.30, 150_000),
                         ("security incident", 0.02, 0.10, 900_000)]))
