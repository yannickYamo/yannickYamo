"""Read published aggregate results from an existing Depot Twin checkout."""
import json
import sys
from pathlib import Path


def extract(repo):
    def record(name):
        return json.loads((repo / 'data' / 'derived' / (name + '.json')).read_text())

    chicago = record('e24_backtest')['series']['chicago']
    baseline = record('e24_baseline')['series']['chicago']
    sim = record('e16_regret')['table']
    costs = record('e12_cost')['table']
    guard = record('e10_guard')['table']
    return {
        'weeks': chicago['weeks'],
        'errors': {h: {key: chicago[h]['error_by_week'][key]
                       for key in ('last_week', 'trained_here', 'pretrained')} | {'average': baseline[h]['error_by_week']}
                   for h in ('1h', '24h')},
        'constraints': {k: {m: row[m] for m in ('served', 'reserve_vehicles')} for k, row in sim.items()},
        'policies': {k[:-4]: {m: row[m] for m in ('served', 'cost_per_kwh', 'energy_cost_per_vehicle_day',
                                                  'fares_less_energy_per_vehicle_day', 'stranded')}
                     for k, row in costs.items() if k.endswith('_500')},
        'control': {k: {m: costs[k][m] for m in ('forced_call_share', 'quota_at_ceiling_share')}
                    for k in ('plan_with_prices_500', 'plan_with_prices_1000')},
        'monitor': guard,
    }


if __name__ == '__main__':
    print(json.dumps(extract(Path(sys.argv[1])), indent=2))
