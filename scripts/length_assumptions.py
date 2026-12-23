"""length_assumptions.py - finds code that assumes an 18-character material number."""
import re
import sys
from pathlib import Path

PATTERNS = [re.compile(r"\bTYPE\s+C\s+LENGTH\s+18\b", re.I),
            re.compile(r"\(\s*18\s*\)\s+TYPE\s+C", re.I),
            re.compile(r"\bmatnr\w*\+0\(18\)", re.I)]

def hits(text):
    return [n for n, line in enumerate(text.splitlines(), 1)
            if any(p.search(line) for p in PATTERNS)]

if __name__ == "__main__":
    for path in Path(sys.argv[1]).rglob("*.abap"):
        for n in hits(path.read_text(errors="replace")):
            print(f"{path}:{n}")
