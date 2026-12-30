"""Can a real quote catch a made-up price?"""
from guard.core import Claim, Evidence, check_claim

SOURCE = 'Northstar announced it would acquire Meridian for $42 million.'


def check(text, quote=SOURCE, source=SOURCE):
    """Run the Receipts code check on one claim about a one-page source."""
    page = Evidence('page1', 'https://example.org', source)
    claim = Claim('deal', text, quote, page.id, 'Northstar')
    return check_claim(claim, {page.id: page})


def main():
    print('1. Can a real quote catch a made-up price?')
    print('  Source:', SOURCE)
    for amount in ('42', '43'):
        print(f'  Claim says ${amount} million ->', check(SOURCE.replace('42', amount)).reason)
    changed = SOURCE.replace('42', '43')
    print('  Claim AND quote say $43 million ->', check(changed, changed).reason)


if __name__ == '__main__':
    main()
