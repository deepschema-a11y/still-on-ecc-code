"""abap_scan.py - flags lines in exported ABAP source that deserve a review."""
import re
import sys
from pathlib import Path

RULES = {
    "dynamic where clause": re.compile(r"\bWHERE\s+\(\s*\w+\s*\)", re.I),
    "native SQL": re.compile(r"\bEXEC\s+SQL\b|\bCL_SQL_STATEMENT\b", re.I),
    "OS command": re.compile(r"CALL\s+'SYSTEM'|SXPG_COMMAND_EXECUTE", re.I),
    "generated code": re.compile(r"\bGENERATE\s+SUBROUTINE\s+POOL\b|\bINSERT\s+REPORT\b", re.I),
    "hard-coded user check": re.compile(r"sy-uname\s*(=|eq)\s*'", re.I),
}

def scan(text):
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("*"):
            continue
        hits += [(number, label) for label, rx in RULES.items() if rx.search(line)]
    return hits

if __name__ == "__main__":
    for path in Path(sys.argv[1]).rglob("*.abap"):
        for number, label in scan(path.read_text(errors="replace")):
            print(f"{path}:{number}: {label}")
