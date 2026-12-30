"""Compare forecasts on matched Chicago weeks."""
from statistics import mean
from lab import DATA


def main():
    print('03  Which forecast wins over 26 weeks?  [E24 Chicago]')
    for h, scores in DATA['errors'].items():
        wins = sum(a < b for a, b in zip(scores['pretrained'], scores['trained_here'], strict=True))
        print('   ', h, ' | '.join(f'{k} {mean(v):.2%}' for k, v in scores.items()))
        print(f"    Pretrained beat trained locally in {wins}/{len(DATA['weeks'])} weeks.")


if __name__ == '__main__':
    main()
