"""A 100-car depot small enough to read. Invented demand, whole numbers, no randomness.

Each hour the depot decides who charges, shares out the power and serves riders.
A battery holds 25 rides. A car can serve 3 rides an hour or gain up to 10 while plugged in.
"""
import argparse

CARS, BATTERY, PER_HOUR, PLUG = 100, 25, 3, 10
LOW = 3       # Too empty to finish a busy hour. The car comes in whatever the plan says.
READY = 8     # The planner may send a charging car back out from here.
FULL = 22
WARMUP, DAYS = 3, 10
FRIDAY = WARMUP + 4
CURVE = [45, 30, 20, 15, 20, 40, 85, 150, 195, 160, 125, 125,
         140, 130, 130, 150, 185, 230, 250, 220, 170, 145, 115, 75]
ARMS = {'last week': {}, 'perfect': {'kind': 'perfect'}, 'broken': {'kind': 'broken'},
        'broken + fallback': {'kind': 'broken', 'fallback': True}, 'simple rule': {'planner': False}}


def ordinary(day, hour, week):
    """The same hour differs by up to 10% from one week to the next."""
    return CURVE[hour] * (100 + ((day * 7 + hour * 5 + week * 4) % 11 - 5) * 2) // 100


def requests(day, hour, concert=False):
    rides = ordinary(day, hour, 1)
    return rides * 2 if concert and day == FRIDAY and 19 <= hour <= 22 else rides


def predict(kind, day, hour, concert=False):
    if kind == 'perfect':
        return requests(day, hour, concert)
    last_week = ordinary(day, hour, 0)
    return last_week // 3 if kind == 'broken' and day >= WARMUP else last_week


def simulate(power=100, kind='last week', planner=True, fallback=False, concert=False):
    """Run ten days and score the last seven. Power is the rides' worth of charge added each hour."""
    battery = [10 + car % 13 for car in range(CARS)]
    depot, misses, planning = [], [], planner      # The depot list keeps the order of arrival.
    out = {'asked': 0, 'served': 0, 'planned': 0, 'forced': 0, 'charged': 0, 'switched_after': None, 'hours': []}
    for t in range(DAYS * 24):
        day, hour = divmod(t, 24)
        asked, expected = requests(day, hour, concert), predict(kind, day, hour, concert)

        if t == WARMUP * 24:
            out["start_charge"] = sum(battery)
        # 1. Cars that are nearly empty come in first.
        forced = [c for c in range(CARS) if c not in depot and battery[c] < LOW]
        depot += forced
        road = [c for c in range(CARS) if c not in depot]
        called = 0
        if planning:
            # 2. Keep enough cars out for the forecast plus 15%. Charge the rest while there's power to spare.
            wanted = -(-expected * 115 // (100 * PER_HOUR))
            promised = sum(min(PLUG, BATTERY - battery[c]) for c in depot)
            for c in sorted(road, key=lambda c: (battery[c], c)):
                if len(road) <= wanted or promised >= power or battery[c] >= FULL:
                    break
                road.remove(c)
                depot.append(c)
                promised += min(PLUG, BATTERY - battery[c])
                called += 1
            for c in sorted(depot, key=lambda c: (-battery[c], c)):
                if len(road) >= wanted or battery[c] < READY:
                    break
                depot.remove(c)
                road.append(c)
        else:
            # The simple rule ignores the forecast and calls cars in at a quarter charge.
            for c in [c for c in road if battery[c] * 4 <= BATTERY]:
                road.remove(c)
                depot.append(c)
                called += 1

        # 3. Share the power in order of arrival.
        left, charging = power, 0
        for c in depot:
            gain = min(PLUG, BATTERY - battery[c], left)
            battery[c] += gain
            left -= gain
            charging += gain > 0
        waiting_cars = len(depot) - charging

        # 4. Riders take whichever cars are nearby. Anyone still waiting is lost.
        waiting = asked
        for c in sorted(road, key=lambda c: (c * 37 + t * 61) % 101):
            rides = min(PER_HOUR, battery[c], waiting)
            battery[c] -= rides
            waiting -= rides
        depot = [c for c in depot if battery[c] < FULL]

        if day < WARMUP:
            continue
        # 5. Demand 20% over the forecast in 8 of 12 hours trips the fallback.
        if fallback and planning:
            misses = (misses + [asked * 10 > expected * 12])[-12:]
            if sum(misses) >= 8:
                planning, out['switched_after'] = False, t - WARMUP * 24 + 1
        out['asked'] += asked
        out['served'] += asked - waiting
        out['planned' if planner else 'forced'] += called
        out['forced'] += len(forced)
        out['charged'] += power - left
        out['hours'].append([asked, asked - waiting, len(road), charging, waiting_cars])
    out["end_charge"] = sum(battery)
    return out


def share(run):
    return run['served'] / run['asked']


def in_control(run):
    """Share of charging calls the planner made. The rest came from low batteries."""
    calls = run['planned'] + run['forced']
    return run['planned'] / calls if calls else 0


def days(run):
    """Share of requests served on each of the seven scored days."""
    chunks = [run['hours'][i:i + 24] for i in range(0, len(run['hours']), 24)]
    return [sum(hour[1] for hour in day) / sum(hour[0] for hour in day) for day in chunks]


def payback(keep, switch):
    """First day on which switching has served more riders in total and stays ahead. None if it never does."""
    lead, ahead = 0, None
    for i, (a, b) in enumerate(zip(keep['hours'], switch['hours'])):
        lead += b[1] - a[1]
        if i % 24 == 23:
            ahead = (ahead or i // 24 + 1) if lead > 0 else None
    return ahead


def parked(run):
    """Average number of cars sitting in the depot with no power to charge them."""
    return sum(hour[4] for hour in run['hours']) / len(run['hours'])


def compare(power, concert=False):
    return {name: simulate(power, concert=concert, **arm) for name, arm in ARMS.items()}


def main(power=100, concert=False, show=tuple(ARMS)):
    print(f'    Small depot, {power} rides of charge an hour{", with a Friday concert" if concert else ""}  [invented]')
    for name in show:
        run = simulate(power, concert=concert, **ARMS[name])
        calls = f" | planner made {in_control(run):4.0%} of charging calls" if name in ('last week', 'perfect', 'broken') else ''
        label = 'exact current hour' if name == 'perfect' else name
        print(f'      {label:18} {share(run):7.2%} served | {parked(run):4.1f} cars waiting for power{calls}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--power', type=int, default=100)
    parser.add_argument('--concert', action='store_true')
    args = parser.parse_args()
    if not 40 <= args.power <= 400:
        parser.error('Choose a power between 40 and 400.')
    main(args.power, args.concert)
