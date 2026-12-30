"""Choose a policy after setting a service floor."""
import argparse
from lab import DATA

OPTIONS = {'plain rule': 'threshold', 'clock rule': 'threshold_steered_waits', 'price-aware plan': 'plan_with_prices',
           'clock-steered plan': 'plan_clock_only'}


def choose(minimum, goal):
    feasible = {name: DATA['policies'][key] for name, key in OPTIONS.items()
                if DATA['policies'][key]['served'] * 100 >= minimum
                and DATA['policies'][key]['stranded'] == 0}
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
    print(f'    Floor {minimum}% | goal {goal} | best recorded value: {choose(minimum, goal)}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--minimum', type=float, default=99)
    parser.add_argument('--goal', choices=('energy', 'margin'), default='energy')
    args = parser.parse_args()
    if not 0 <= args.minimum <= 100:
        parser.error('Minimum must be a percentage from 0 to 100.')
    main(args.minimum, args.goal)
