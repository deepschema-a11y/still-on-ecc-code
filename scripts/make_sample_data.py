"""make_sample_data.py - writes invented CSV files for trying the scripts."""
import csv

FILES = {
    "licences.csv": [["metric", "owned", "used", "annual_fee"],
                     ["users", "900", "640", "120000"],
                     ["engine", "10", "10", "18000"]],
    "certs.csv": [["name", "expires", "owner"],
                  ["bank-link", "2027-01-15", "finance"],
                  ["web", "2028-06-30", "basis"]],
    "extracts.csv": [["name", "recipient", "last_opened"],
                     ["open_orders", "sales", "2026-02-01"],
                     ["stock_daily", "", ""]],
    "records.csv": [["type", "latest_year", "keep_years", "legal_hold"],
                    ["applicants", "2019", "2", "no"],
                    ["invoices", "2024", "10", "no"]],
    "claims.csv": [["claim", "source_type", "checked_on"],
                   ["support date", "official", "2026-12-01"],
                   ["adoption figure", "press", "2026-03-01"]],
}

if __name__ == "__main__":
    for name, rows in FILES.items():
        with open(name, "w", newline="") as f:
            csv.writer(f).writerows(rows)
        print("wrote", name)
