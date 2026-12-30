"""Will this AI change matter in production? Put your own numbers in and see what is still untested."""
import argparse
import csv
import sys
from math import sqrt
from pathlib import Path

NEEDED = ('today', 'candidate', 'perfect', 'broken', 'fallback', 'simple', 'healthy')


def read(path):
    """Two columns, system and outcome. Leave the outcome blank when you haven't measured it."""
    with open(path, newline='', encoding='utf-8-sig') as file:
        rows = list(csv.DictReader(file))
    if not rows or not {'system', 'outcome'} <= set(rows[0]):
        raise ValueError('Use a CSV with the columns system and outcome.')
    names = [row['system'].strip() for row in rows]
    if len(set(names)) != len(names) or set(names) - set(NEEDED):
        raise ValueError('Use each of these names at most once: ' + ', '.join(NEEDED))
    values = {row['system'].strip(): float(row['outcome'].strip().rstrip('%')) for row in rows if (row['outcome'] or '').strip()}
    if any(not 0 <= value <= 100 for value in values.values()):
        raise ValueError('Outcomes are percentages from 0 to 100, higher is better.')
    if any(values.values()) and max(values.values()) <= 1:
        raise ValueError('These look like fractions. Write 71 for 71%.')
    return {name: values.get(name) for name in NEEDED}


def interval(a, b, cases):
    """Newcombe difference of two independent proportions using Wilson limits."""
    def limits(rate):
        p, z = rate / 100, 1.96
        denom = 1 + z*z/cases
        center = (p + z*z/(2*cases)) / denom
        half = z * sqrt(p*(1-p)/cases + z*z/(4*cases*cases)) / denom
        return 100*(center-half), 100*(center+half)

    al, ah = limits(a)
    bl, bh = limits(b)
    return (a-b-sqrt((a-al)**2 + (bh-b)**2),
            a-b+sqrt((ah-a)**2 + (b-bl)**2))


def checks(n, worth, cases=None):
    """Only independent customer samples get intervals. Replays are descriptive."""
    pairs = [
        ('Could a perfect model matter?', 'perfect', 'today'),
        ('Does the new model improve the outcome?', 'candidate', 'today'),
        ('Does it beat a simple rule?', 'candidate', 'simple'),
        ('What does a failure cost?', 'broken', 'healthy'),
        ('Does the fallback help?', 'fallback', 'broken'),
    ]
    labels = dict(zip(NEEDED, ('Today', 'New model', 'Expert answers', 'Broken feed',
                               'Fallback on', 'Simple rule', 'Working normally'), strict=True))
    result = []
    for i, (question, left, right) in enumerate(pairs):
        a, b = n.get(left), n.get(right)
        if a is None or b is None:
            result.append((question, None, f'Untested. Enter a value for {labels[left if a is None else right]}.'))
            continue
        change = round(a-b, 6)
        if i == 3:
            message = ('Replay loss. Investigate the fault.' if change <= -worth else
                       'No material loss observed in this replay.')
        elif i == 4:
            message = ('Replay loss. Leave switching off.' if change < 0 else
                       'Replay gain. Test other fault durations before switching.' if change >= worth else
                       'No material gain observed in this replay.')
        elif not cases:
            message = 'Observed gap only. Check which individual cases changed.'
        else:
            low, high = interval(a, b, cases)
            if i == 0 and n.get('candidate') is not None and interval(a, n['candidate'], cases)[1] < 0:
                verdict = 'Check the benchmark. Expert answers trailed the new model.'
            elif low >= worth:
                verdict = 'Worth pursuing. The range clears your target.'
            elif high < 0:
                verdict = 'Worse in this test. The whole range is below zero.'
            elif high < worth:
                verdict = 'Insufficient benefit. The range falls short of your target.'
            elif low > 0:
                verdict = 'Inconclusive. A gain looks likely, but it may be too small.'
            else:
                verdict = 'Inconclusive. Collect more independent observations.'
            message = f'{verdict} Approximate 95% interval {low:.2f} to {high:.2f} points.'
        result.append((question, change, message))
    return result


def main(path=Path(__file__).with_name('example-review.csv'), worth=1.0, cases=500):
    numbers = read(path)
    print(f'07  Will it matter in production?  [{path.name}]')
    print(f'    Target gain in percentage points: {worth:g}.', f'{cases:,} customers per independent group.' if cases else 'Descriptive only.')
    print('    Failure and fallback use matched replays. Keep the individual outcomes for paired analysis.')
    for question, change, meaning in checks(numbers, worth, cases):
        print(f"    {question:30} {'  n/a' if change is None else f'{change:+6.2f}'}  {meaning}")
    print("    These answers hold for the conditions you tested. List the ones you haven't.")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path, default=Path(__file__).with_name('example-review.csv'))
    parser.add_argument('--worth', type=float, default=1.0, help='smallest change that matters, in points')
    parser.add_argument('--cases', type=int, help='customers per equal-sized independent group. Omit for descriptive results')
    args = parser.parse_args()
    if not 0 < args.worth <= 100:
        parser.error('Choose a gain above zero up to 100 points.')
    if args.cases is not None and args.cases < 30:
        parser.error('Test at least 30 customers before reading the gaps.')
    try:
        main(args.file, args.worth, 500 if len(sys.argv) == 1 else args.cases)
    except (OSError, ValueError) as problem:
        parser.error(str(problem))
