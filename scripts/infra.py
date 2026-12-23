"""infra.py - total cost of infrastructure options over the months you need them."""
def total(option, months):
    if months < option.get("min_months", 0):
        months = option["min_months"]
    return option.get("upfront", 0) + option["monthly"] * months + option.get("exit", 0)

def best(options, months):
    return sorted((total(o, months), name) for name, o in options.items())

if __name__ == "__main__":
    options = {"extend": {"monthly": 9000}, "refresh": {"upfront": 320_000, "monthly": 3000},
               "hosting": {"monthly": 12_000, "min_months": 36, "exit": 20_000}}
    for months in (24, 42, 60):
        print(months, best(options, months))
