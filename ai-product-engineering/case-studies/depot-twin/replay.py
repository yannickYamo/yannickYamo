"""Optional replication. Run with Depot Twin's Python environment from its repo root."""
import json
from concurrent.futures import ProcessPoolExecutor
from unittest.mock import patch

from depot_twin.evals.control import E12_START, E12_SEEDS, E10_SEEDS, e12_run, _e10_run
from depot_twin.fleet import FleetSim


def replay(job):
    arm, seed = job
    if arm.startswith('fault'):
        # FleetSim.soc is updated on release. Include cars still in charging sessions.
        original = FleetSim.run
        def capture(sim, days):
            result = original(sim, days)
            charge = sim.soc.copy()
            for session in result.depot.sessions:
                if session.ready_min is None:
                    charge[int(session.visit.vehicle_id)] = session.soc
            ending.append(float(charge.mean()))
            return result
        ending = []
        with patch.object(FleetSim, 'run', capture):
            row = _e10_run((arm, 1000, seed))
        return dict(arm=arm, seed=seed, served=row['served'], ending_soc=ending[0])
    row = e12_run((arm, 500, seed, E12_START))
    return {key: row[key] for key in ('arm', 'seed', 'served', 'stranded',
                                     'energy_cost_per_vehicle_day', 'fares_less_energy_per_vehicle_day')}


if __name__ == '__main__':
    jobs = [(arm, s) for arm in ('threshold_steered_waits', 'threshold', 'plan_clock_only', 'plan_with_prices')
            for s in E12_SEEDS]
    jobs += [(arm, s) for arm in ('fault', 'fault_guarded') for s in E10_SEEDS]
    with ProcessPoolExecutor(5) as pool:
        print(json.dumps(list(pool.map(replay, jobs)), indent=2))
