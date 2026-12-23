"""systems.py - flags platform facts that limit your options.

systems.csv columns: sid,product,ehp,db,db_end,os,os_end,size_tb
"""
import csv
import sys
from datetime import date

SAP_OWN_DB = {"HANA", "ASE", "MAXDB"}

def flags(row, horizon=date(2030, 12, 31)):
    out = []
    if int(row["ehp"]) < 6:
        out.append("EHP below 6: already outside mainstream maintenance")
    if row["db"].upper() not in SAP_OWN_DB:
        out.append("third-party database: see the 2030 limits")
    for field, label in (("db_end", "database"), ("os_end", "operating system")):
        if date.fromisoformat(row[field]) < horizon:
            out.append(f"{label} vendor support ends {row[field]}")
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for row in csv.DictReader(f):
            for flag in flags(row):
                print(f"{row['sid']}: {flag}")
