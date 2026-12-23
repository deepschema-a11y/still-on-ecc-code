"""sensitivity.py - how much a total moves when one input moves by 20 percent."""
def swing(model, inputs, key, delta=0.2):
    low, high = dict(inputs), dict(inputs)
    low[key] = inputs[key] * (1 - delta)
    high[key] = inputs[key] * (1 + delta)
    return abs(model(high) - model(low))

def ranked(model, inputs, keys):
    return sorted(((round(swing(model, inputs, k)), k) for k in keys), reverse=True)

if __name__ == "__main__":
    def total(p):
        return 4 * (p["fee"] + p["team"] + p["external"])
    for amount, key in ranked(total, {"fee": 400_000, "team": 900_000, "external": 150_000},
                              ["fee", "team", "external"]):
        print(f"{key:<10}{amount:>12,}")
