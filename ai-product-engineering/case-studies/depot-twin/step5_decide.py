"""Choose a policy after setting a service floor."""
import argparse
from lab import DATA, replays

OPTIONS = {'plain rule': 'threshold', 'clock rule': 'threshold_steered_waits', 'price-aware plan': 'plan_with_prices',
           'clock-steered plan': 'plan_clock_only'}


def qualifies(key, minimum):
    rows = replays(key)
    return (sorted(r['seed'] for r in rows) == list(range(401, 406))
            and all(r['served'] * 100 >= minimum and r['stranded'] == 0 for r in rows))


def choose(minimum, goal):
    feasible = {name: DATA['policies'][key] for name, key in OPTIONS.items()
                if qualifies(key, minimum)}
    if not feasible:
        return 'hold'
    if goal == 'energy':
        return min(feasible, key=lambda name: feasible[name]['energy_cost_per_vehicle_day'])
    if goal == 'margin':
        return max(feasible, key=lambda name: feasible[name]['fares_less_energy_per_vehicle_day'])
    raise ValueError('Unknown goal')


def main(minimum=99, goal='energy'):
    print('05  Which policy would you pilot for 500 vehicles?  [E12 simulation]')
    for name, key in OPTIONS.items():
        row = DATA['policies'][key]
        print(f"    {name:20} {row['served']:.2%} served | energy ${row['energy_cost_per_vehicle_day']:.2f}"
              f" | fares less energy ${row['fares_less_energy_per_vehicle_day']:.2f} per vehicle-day")
        print('      ', ' '.join(f"{r['seed']} {r['served']:.3%}" for r in replays(key)),
              'eligible' if qualifies(key, minimum) else 'excluded')
    print(f'    Floor {minimum}% | goal {goal} | best eligible plan across all five runs: {choose(minimum, goal)}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--minimum', type=float, default=99)
    parser.add_argument('--goal', choices=('energy', 'margin'), default='energy')
    args = parser.parse_args()
    if not 0 <= args.minimum <= 100:
        parser.error('Minimum must be a percentage from 0 to 100.')
    main(args.minimum, args.goal)
