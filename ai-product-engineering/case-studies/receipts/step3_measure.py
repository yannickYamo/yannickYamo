"""How many unsupported claims get through?"""
from lab import observations, report, score


def main():
    print('3. How many unsupported claims get through?')
    rows = observations('round1')
    report('Code alone, 60 supported and 60 unsupported claims', score(rows, 'code'))
    print('  Unsupported claims that got through, by kind:')
    for kind in sorted({r['category'] for r in rows if r['label'] == 'unsupported'}):
        cases = [r for r in rows if r['category'] == kind]
        print(f"    {kind}: {score(cases, 'code')['leaked']}/{len(cases)}")


if __name__ == '__main__':
    main()
