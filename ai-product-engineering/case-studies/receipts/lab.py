"""Shared scoring for the six steps. The separate 24-page study is reported only."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def observations(group):
    """The saved decisions for one set: round1, round2, attack or pages."""
    with (HERE / 'outcomes.csv').open(newline='') as stream:
        return [r for r in csv.DictReader(stream) if r['set'] == group]


def read_audit(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != ['id', 'label', 'kept']:
            raise ValueError('Expected CSV header id,label,kept')
        return list(reader)


def score(rows, column='kept'):
    """Count the four outcomes: what the page supports against what the checker decided."""
    counts = dict(useful=0, lost=0, leaked=0, blocked=0)
    keys = {('supported', '1'): 'useful', ('supported', '0'): 'lost',
            ('unsupported', '1'): 'leaked', ('unsupported', '0'): 'blocked'}
    seen = set()
    for line, row in enumerate(rows, 2):
        if None in row or any(row.get(field) is None for field in ('id', 'label', column)):
            raise ValueError(f'Row {line} needs id, label and {column}')
        key = row['id'].strip()
        cell = row['label'], row[column]
        if not key or key in seen:
            raise ValueError(f'Row {line} has a blank or repeated id: {key!r}')
        if cell not in keys:
            raise ValueError(f'Row {line} ({key}): label must be supported or unsupported, {column} must be 0 or 1')
        seen.add(key)
        counts[keys[cell]] += 1
    if not seen:
        raise ValueError('No reviewed cases')
    return counts


def fraction(x, n):
    return f'{x}/{n} ({x/n:.1%})' if n else 'unknown'


def interval(x, n, z=1.96):
    """Approximate 95% Wilson interval for independent binary trials."""
    p, d = x / n, 1 + z * z / n
    middle = (p + z * z / (2 * n)) / d
    half = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / d
    return max(0, middle - half), min(1, middle + half)


def report(title, counts):
    kept, lost = counts['useful'], counts['lost']
    leaked, blocked = counts['leaked'], counts['blocked']
    print(title)
    print('  Precision, supported among kept:', fraction(kept, kept + leaked))
    print('  Recall, supported claims kept:', fraction(kept, kept + lost))
    print('  Unsupported claims blocked:', fraction(blocked, blocked + leaked))


def decide(counts, minimum):
    """Compare recall with a release bar given as a whole percentage."""
    n = counts['useful'] + counts['lost']
    if not n:
        return 'INSUFFICIENT LABELS'
    return 'HOLD' if 100 * counts['useful'] < minimum * n else 'RETENTION BAR MET'


def removed_per_catch(counts, unsupported_share):
    """Supported claims removed for each unsupported one caught, if the checker caught every one."""
    lost_share = counts['lost'] / (counts['useful'] + counts['lost'])
    return (1 - unsupported_share) * lost_share / unsupported_share
