"""daily_check.py - turns collected counts into a short morning report.

counts.json: {"dumps": 12, "failed_jobs": 3, "failed_updates": 0, ...}
"""
import json
import sys

LIMITS = {"dumps": 20, "failed_jobs": 0, "failed_updates": 0,
          "failed_idocs": 10, "backup_age_hours": 26}

def report(counts):
    lines = []
    for key, limit in LIMITS.items():
        if key not in counts:
            lines.append(f"{key}: NOT COLLECTED")
        elif counts[key] > limit:
            lines.append(f"{key}: {counts[key]} (limit {limit})")
    return lines or ["all checks within limits"]

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        print("\n".join(report(json.load(f))))
