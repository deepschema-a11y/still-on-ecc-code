"""old_files.py - reports exchange files older than the retention rule."""
import sys
import time
from pathlib import Path

def older_than(folder, days, now=None):
    limit = (now or time.time()) - days * 86400
    return sorted(str(p) for p in Path(folder).rglob("*")
                  if p.is_file() and p.stat().st_mtime < limit)

if __name__ == "__main__":
    for name in older_than(sys.argv[1], int(sys.argv[2])):
        print(name)
