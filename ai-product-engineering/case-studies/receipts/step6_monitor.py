"""What goes missing when you review only published claims?"""
import argparse
from review import replay
import csv
from pathlib import Path
from lab import fraction, read_audit, score


def main(path=Path(__file__).with_name('example-audit.csv')):
    print('6. What goes missing when you review only published claims?')
    if path == Path(__file__).with_name('example-audit.csv'):
        trace = replay()
        print('Historical trace f8 (prices from the saved example)')
        print('  Claim:', trace['claim'])
        print('  Quote:', trace['quote'])
        print('  Code:', trace['reason'], '-> proposed action:', trace['review'])
        print('Separate six-row teaching example')
    rows = read_audit(path)
    counts = score(rows)
    print('Review only what was published')
    print('  Precision:', fraction(counts['useful'], counts['useful'] + counts['leaked']))
    print('  Recall: unknown')
    if not any(row['kept'] == '0' for row in rows):
        print('No removed rows. Confirm the export includes all proposals before reporting recall.')
        for row in rows:
            if row['label'] == 'unsupported':
                print('  Unsupported but published:', row['id'])
        return
    print('Review everything that was proposed')
    print('  Precision:', fraction(counts['useful'], counts['useful'] + counts['leaked']))
    print('  Recall:', fraction(counts['useful'], counts['useful'] + counts['lost']))
    for r in rows:
        if r['label'] == 'supported' and r['kept'] == '0':
            print('  Supported but removed:', r['id'])
        if r['label'] == 'unsupported' and r['kept'] == '1':
            print('  Unsupported but published:', r['id'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', nargs='?', type=Path, default=Path(__file__).with_name('example-audit.csv'))
    args = parser.parse_args()
    try:
        main(args.csv)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
