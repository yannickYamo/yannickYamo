"""Compare forecasts on matched Chicago weeks at the saved precision."""
from statistics import mean
from lab import DATA


def main():
    print('03  Which forecast wins over 26 weeks?  [E24 Chicago]')
    for h, e in DATA['errors'].items():
        print('   ', h, ' | '.join(f'{k} {mean(e[k]):.2%}' for k in
                                  ('last_week', 'average', 'trained_here', 'pretrained')))
        for label, a, b in [('Chronos-2 vs XGBoost', 'pretrained', 'trained_here'),
                            ('XGBoost vs adjusted average', 'trained_here', 'average')]:
            pairs = list(zip(e[a], e[b], strict=True))
            wins = sum(x < y for x, y in pairs)
            losses = sum(x > y for x, y in pairs)
            ties = len(pairs) - wins - losses
            print(f"    {label} | {wins} wins, {losses} losses, {ties} tie{'s' if ties != 1 else ''}")


if __name__ == '__main__':
    main()
