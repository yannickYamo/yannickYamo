"""Separate detecting a stale forecast from improving ride service."""
from depot import compare, days, payback, share
from lab import DATA, replays


def recorded(size):
    m = DATA['monitor']
    return {name: m[key + size]['served'] for name, key in
            (('healthy forecast', 'sound_'), ('broken forecast', 'fault_'),
             ('broken + fallback', 'fault_guarded_'), ('simple rule all week', 'threshold_'))}


def main():
    print('06  Did the fallback help?  [E10 simulation]')
    for size in ('500', '1000'):
        rows, guard = recorded(size), DATA['monitor']['fault_guarded_' + size]
        print(f"    {size} vehicles | false alarms {DATA['monitor']['sound_guarded_' + size]['runs_that_fell_back']}/3"
              f" | caught {guard['runs_that_fell_back']}/3 within {guard['hours_to_fall_back_worst']:g}h")
        for name, served in rows.items():
            print(f'      {name:21} {served:7.2%}')
        print(f"      Fault cost {100 * (rows['broken forecast'] - rows['healthy forecast']):+.2f} points"
              f" | fallback changed it by {100 * (rows['broken + fallback'] - rows['broken forecast']):+.2f}")
    for arm in ('fault', 'fault_guarded'):
        rows = replays(arm)
        print(f"    {arm} | mean ending charge after seven scored days, 1,000 cars: "
              f"{sum(r['ending_soc'] for r in rows)/len(rows):.2%}")
    print('    Same fallback, three power supplies  [invented small depot]')
    for power in (100, 130, 250):
        runs = compare(power)
        print(f'      Power {power}')
        for name in ('broken', 'broken + fallback', 'simple rule'):
            first, *rest = days(runs[name])
            print(f'        {name:18} {share(runs[name]):7.2%} | first day {first:4.0%} | average after {sum(rest) / 6:4.0%}')
            print(f"          Stored charge at close: {runs[name]['end_charge']} rides")
        change = 100 * (share(runs['broken + fallback']) - share(runs['broken']))
        day = payback(runs['broken'], runs['broken + fallback'])
        print(f"        Fallback changed it by {change:+.2f} points | {f'ahead from day {day}' if day else 'still behind after seven days'}")


if __name__ == '__main__':
    main()
