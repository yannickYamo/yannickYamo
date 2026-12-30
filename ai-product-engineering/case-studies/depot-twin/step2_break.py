"""Change demand after the model has already made its predictions."""
import argparse
from lab import error
from step1_build import HISTORY, TEST, forecast


def main(drop=30):
    predicted = forecast()
    actual = TEST.copy()
    for i in (2, 3):
        actual[i] = round(actual[i] * (100 - drop) / 100)
    print(f'02  What happens when peak demand drops {drop}%?  [synthetic]')
    print(f'    Last week {error(actual, HISTORY[-1]):.1%} | model {error(actual, predicted):.1%}')
    print(f'    Peak only: last week {error(actual[2:4], HISTORY[-1][2:4]):.1%} | '
          f'model {error(actual[2:4], predicted[2:4]):.1%}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--drop', type=int, default=30)
    args = parser.parse_args()
    if not 0 <= args.drop < 100:
        parser.error('Choose 0 to 99 so peak demand stays positive.')
    main(args.drop)
