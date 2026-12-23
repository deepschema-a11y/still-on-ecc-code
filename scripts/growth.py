"""growth.py - projects database size from monthly samples.

sizes.csv: month,gb      (month as YYYY-MM, oldest first)
"""
import csv
import sys

def monthly_growth(sizes):
    n = len(sizes)
    mean_x, mean_y = (n - 1) / 2, sum(sizes) / n
    num = sum((i - mean_x) * (y - mean_y) for i, y in enumerate(sizes))
    den = sum((i - mean_x) ** 2 for i in range(n))
    return num / den if den else 0.0

def project(sizes, months):
    return sizes[-1] + monthly_growth(sizes) * months

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        sizes = [float(r["gb"]) for r in csv.DictReader(f)]
    print(f"growth per month: {monthly_growth(sizes):.1f} GB")
    for months in (12, 36, 48):
        print(f"in {months} months: {project(sizes, months):,.0f} GB")
