"""Summarize matched editor trials. Usage: python3 review.py [pilot.csv]"""
import csv
import sys
from decimal import Decimal
from pathlib import Path


def summarize(rows):
    groups = {}
    for row in rows:
        run, brief, arm = (row[k].strip() for k in ('run', 'brief', 'arm'))
        ok, edits = int(row['accepted']), int(row['revisions'])
        cost = Decimal(row['estimated_usd'])
        group = groups.setdefault(run, {k: {} for k in 'ABC'})
        if (not run or not brief or arm not in group or brief in group[arm]
                or ok not in (0, 1) or edits < 0 or not cost.is_finite() or cost < 0):
            raise ValueError(f'Invalid or duplicate row {run}/{brief}/{arm}')
        group[arm][brief] = (ok, edits, cost)
    if not groups:
        raise ValueError('Empty pilot')
    for run, arms in groups.items():
        baseline = arms['A'].keys()
        if any(arm.keys() != baseline for arm in arms.values()):
            raise ValueError(f'Run {run} has unmatched briefs')
        for name, arm in arms.items():
            passed = sum(ok for ok, _, _ in arm.values())
            first = sum(ok and edits == 0 for ok, edits, _ in arm.values())
            count = sum(edits for _, edits, _ in arm.values())
            cost = sum(c for _, _, c in arm.values())
            price = f'${cost / passed:.3f}' if passed else 'undefined'
            lost = sorted(b for b in baseline if arms['A'][b][:2] == (1, 0)
                          and arm[b][:2] != (1, 0))
            yield run, name, len(arm), first, passed, count, price, ','.join(lost) or '-'


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('pilot.csv')
    with path.open(encoding='utf-8-sig', newline='') as stream:
        report = list(summarize(csv.DictReader(stream, strict=True)))
    print('Run Arm Briefs First Final Revisions USD/accepted First-pass losses vs A')
    for line in report:
        print(*line)
