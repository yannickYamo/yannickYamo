"""Hold the planner fixed and give it better information."""
from depot import main as small_depot
from lab import DATA


def main():
    print('04  Would knowing the future serve more rides?  [E16 simulation]')
    for regime, meaning in (('energy_bound', '1,000 cars, short of power'), ('vehicles_bound', '500 cars, too few at the peak'),
                            ('edge', '700 cars, near the power limit'), ('slack', '500 cars, room to spare')):
        rows = {k: DATA['constraints'][k + '_' + regime]['served']
                for k in ('last_week', 'model', 'perfect_foresight', 'broken_feed')}
        print(f'    {meaning:31}', ' | '.join(f"{k.replace('_', ' ')} {v:.2%}" for k, v in rows.items()))
    forced = DATA['control']['plan_with_prices_1000']['forced_call_share']
    print(f'    Who called cars in to charge at 1,000 cars? Low batteries, {forced:.0%} of the time.  [E12 simulation]')
    print('    Why? Take a depot apart.')
    for power, concert in ((100, False), (250, False), (250, True)):
        small_depot(power, concert, ('last week', 'perfect'))


if __name__ == '__main__':
    main()
