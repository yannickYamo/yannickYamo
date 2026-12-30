"""One small slice of each published record. The model demo is independent."""
import json
from pathlib import Path

DATA = json.loads(Path(__file__).with_name('evidence.json').read_text())


def error(actual, forecast):
    """Weighted absolute percentage error, returned as a fraction."""
    if not actual or len(actual) != len(forecast) or sum(actual) <= 0:
        raise ValueError('Pair every forecast with an observation and supply positive demand.')
    return sum(abs(a - b) for a, b in zip(actual, forecast)) / sum(actual)

RUNS = json.loads(Path(__file__).with_name('runs.json').read_text())


def replays(arm):
    return [row for row in RUNS if row['arm'] == arm]
