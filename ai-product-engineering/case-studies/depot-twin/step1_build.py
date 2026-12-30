"""Can we learn a simple correction from last week's rides?"""
from lab import error

# Synthetic observations for the same six hours on consecutive weeks.
HISTORY = [[40, 60, 100, 120, 80, 50], [44, 66, 110, 132, 88, 55],
           [48, 73, 121, 145, 97, 61]]
TEST = [53, 80, 133, 160, 107, 67]


def fit(weeks):
    """Least squares through zero. Each feature is the same hour a week ago."""
    pairs = [(a, b) for prev, curr in zip(weeks, weeks[1:]) for a, b in zip(prev, curr, strict=True)]
    if not pairs or not any(a for a, _ in pairs):
        raise ValueError('Need two or more weeks with nonzero history.')
    return sum(a*b for a, b in pairs) / sum(a*a for a, _ in pairs)


def forecast():
    growth = fit(HISTORY)
    return [round(x * growth) for x in HISTORY[-1]]


def main():
    print('01  Can a simple model beat last week?  [synthetic]')
    print('    Learned multiplier:', round(fit(HISTORY), 3), 'Forecast:', forecast())
    print(f'    Last week {error(TEST, HISTORY[-1]):.1%} | model {error(TEST, forecast()):.1%}')


if __name__ == '__main__':
    main()
