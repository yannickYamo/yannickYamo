"""Will the check notice if we swap the buyer and seller?

Try to fool it yourself: python3 step2_break.py "Your claim about the deal."
"""
import argparse
from step1_build import SOURCE, check

SWAPPED = 'Meridian announced it would acquire Northstar for $42 million.'


def main(claim=SWAPPED):
    print('2. Will the check notice if we swap the buyer and seller?')
    print('  Source and quote:', SOURCE)
    print('  Claim:           ', claim)
    print('  Code verdict:    ', check(claim).reason)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('claim', nargs='?', default=SWAPPED, help='Enclose the whole claim in quotes')
    main(parser.parse_args().claim)
