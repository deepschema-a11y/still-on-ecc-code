"""cost_model.py - yearly interim cost for a support path. All inputs are yours."""
YEARS = [2027, 2028, 2029, 2030]

def fee(path, year, base_fee, uplift=2 / 22, provider_share=0.5):
    if year <= 2027:
        return base_fee
    if path == "extended":
        return base_fee * (1 + uplift)
    if path == "third-party":
        return base_fee * provider_share
    return base_fee

def yearly(path, inputs):
    out = []
    for i, year in enumerate(YEARS):
        growth = (1 + inputs["wage_growth"]) ** i
        total = (fee(path, year, inputs["base_fee"])
                 + inputs["team"] * growth
                 + inputs["external"][path] * growth
                 + inputs["infrastructure"]
                 + inputs["security"])
        out.append(round(total * (1 + inputs["contingency"])))
    return out

SAMPLE = {"base_fee": 400_000, "team": 900_000, "infrastructure": 250_000,
          "security": 90_000, "wage_growth": 0.04, "contingency": 0.10,
          "external": {"extended": 120_000, "third-party": 180_000,
                       "customer-specific": 300_000}}

if __name__ == "__main__":
    print("path".ljust(20), *YEARS, "total", sep="  ")
    for path in SAMPLE["external"]:
        values = yearly(path, SAMPLE)
        print(path.ljust(20), *values, sum(values), sep="  ")
