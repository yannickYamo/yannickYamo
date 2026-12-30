"""Would you let the system silently remove claims?"""
import argparse
from review import workload
from lab import decide, interval, observations, removed_per_catch, report, score


def main(minimum=80):
    print('5. Would you let the system silently remove claims?')
    counts = score(observations('pages'))
    kept, n = counts['useful'], counts['useful'] + counts['lost']
    print(f'No checker, publish all {n} claims from the real pages')
    print(f'  Precision {n}/{n}, recall {n}/{n}')
    report('With the checker', counts)
    by_reader = sum(r['reason'] == 'not_stated' for r in observations('pages'))
    print(f"  Supported claims removed: {counts['lost']}, by the code {counts['lost'] - by_reader}, by the reader {by_reader}")
    low, high = interval(kept, n)
    print(f'  Illustrative 95% Wilson interval assuming independent claims: {low:.0%} to {high:.0%}')
    needed = (n * minimum + 99) // 100
    verdict = decide(counts, minimum)
    unsure = ' (the interval includes the bar, so this sample cannot settle it)' if low < minimum / 100 < high else ''
    print(f'  Bar of {minimum}% needs {needed} of {n} -> {verdict}{unsure}')
    print('Supported claims removed for each unsupported claim caught, if it caught every one')
    for share in (0.01, 0.10, 0.50):
        print(f'  {share:.0%} of proposals unsupported: {removed_per_catch(counts, share):.1f}')

    print('Pilot simulation: retain every draft claim and flag rejected ones for review.')
    for group in ('round2', 'attack', 'pages'):
        rows = observations(group)
        flags, missed = workload(rows)
        print(f'  {group}: {flags}/{len(rows)} flagged, {missed} unsupported claims unflagged')
    print('No automatic publication. Reviewer time and decisions are still unmeasured.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--minimum', type=int, default=80, help='lowest acceptable recall, 0 to 100')
    args = parser.parse_args()
    if not 0 <= args.minimum <= 100:
        parser.error('Expected a percentage from 0 to 100')
    main(args.minimum)
