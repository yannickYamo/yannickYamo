"""Compare paired binary outcomes from a CSV. Python 3, standard library."""
import argparse
import csv
import json
from pathlib import Path


def compare(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ["id", "current", "candidate"]:
        raise ValueError("expected header id,current,candidate")
    buckets = {"lost": [], "gained": [], "both_passed": [], "both_failed": []}
    keys = {("1", "0"): "lost", ("0", "1"): "gained",
            ("1", "1"): "both_passed", ("0", "0"): "both_failed"}
    seen = set()
    for line, row in enumerate(rows, 2):
        if len(row) != 3:
            raise ValueError(f"row {line}: expected three fields")
        case, before, after = (v.strip() for v in row)
        if not case or case in seen or (before, after) not in keys:
            raise ValueError(f"row {line}: need unique ID and two 0/1 values")
        seen.add(case)
        buckets[keys[before, after]].append(case)
    if not seen:
        raise ValueError("no paired cases")
    return {"pairs": len(seen), "net": len(buckets["gained"]) - len(buckets["lost"]),
            **buckets}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(compare(stream), indent=2))
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
