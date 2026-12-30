"""Does a second model help on fresh cases?"""
from lab import observations, score
from step1_build import SOURCE, check

SETS = {'round1': 'First set, the one that showed the gap',
        'round2': 'Fresh set, same six kinds of error',
        'attack': 'Attack set, written to beat the checker'}


def main():
    print('4. Does a second model help on fresh cases?')
    for group, title in SETS.items():
        rows = observations(group)
        # The reader can reject a claim the code kept. It cannot restore one.
        if any(r['code'] == '0' and r['kept'] == '1' for r in rows):
            raise ValueError('Unexpected restoration by a veto-only reader')
        before, after = score(rows, 'code'), score(rows)
        total = before['leaked'] + before['blocked']
        print(f"  {title}: {total} unsupported claims")
        print(f"    got past the code {before['leaked']} -> got past the reader too {after['leaked']}")
        if after['useful'] + after['lost']:
            print(f"    supported claims lost {before['lost']} -> {after['lost']}")
    attacks = observations('attack')
    print('  Which techniques got through?')
    for kind in sorted({row['category'] for row in attacks}):
        cases = [row for row in attacks if row['category'] == kind]
        print(f"    {kind}: {score(cases)['leaked']}/{len(cases)}")
    attack = [r for r in attacks if r['category'] == 'next_sentence_retraction']
    page = SOURCE + ' Northstar called off the deal in June.'
    claim = 'Northstar is acquiring Meridian for $42 million.'
    print('  One attack, on a fictional page:', page)
    print('    Claim:', claim)
    print('    Code verdict:', check(claim, source=page).reason)
    print(f"    Saved cases of this kind that beat both stages: {score(attack)['leaked']}/{len(attack)}")


if __name__ == '__main__':
    main()
