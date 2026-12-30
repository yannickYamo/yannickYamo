import contextlib
import html
import io
import itertools
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from statistics import mean

import depot
import review
import step2_break
import step5_decide
import step6_monitor
from chart import chart, panels
from lab import DATA, error
from step1_build import HISTORY, TEST, fit, forecast

ROOT = Path(__file__).parent
README = (ROOT / 'README.md').read_text()


def printed(run, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        run(*args)
    return out.getvalue()


def section(number):
    return re.search(rf'^## {number} · .*?(?=^## )', README, re.M | re.S)[0]


def table_row(number, label):
    """Return the cells of one README table row."""
    line = next(line for line in section(number).splitlines() if line.startswith(f'| {label} |'))
    return [cell.strip() for cell in line.strip('|').split('|')][1:]


class Practice(unittest.TestCase):
    def test_answers_stay_out_of_training(self):
        self.assertAlmostEqual(fit([[1, 2], [3, 5]]), 2.6)
        prediction = forecast()
        self.assertEqual(prediction, TEST)
        original = TEST[-1]
        try:
            TEST[-1] = 90
            self.assertEqual(forecast(), prediction)
            self.assertGreater(error(TEST, prediction), 0)
        finally:
            TEST[-1] = original

    def test_error_by_hand(self):
        self.assertAlmostEqual(error([10, 30], [12, 24]), 0.2)
        for a, b in [([], []), ([0], [1]), ([1, 2], [1])]:
            with self.assertRaises(ValueError):
                error(a, b)

    def test_rush_hour_figures(self):
        text = printed(step2_break.main, 30)
        self.assertIn('Last week 17.4% | model 17.2%', text)
        self.assertIn('Peak only: last week 29.8% | model 42.9%', text)
        self.assertIn('17.2% error to 17.4%', section('02'))
        self.assertIn('42.9% to 29.8%', section('02'))


class Recorded(unittest.TestCase):
    def test_chicago(self):
        scores = DATA['errors']['1h']
        self.assertEqual(len(set(DATA['weeks'])), 26)
        self.assertTrue(all(len(row) == 26 for row in scores.values()))
        self.assertEqual([f'{mean(row):.2%}' for row in scores.values()], ['8.62%', '5.85%', '5.40%', '6.18%'])
        self.assertEqual(sum(a < b for a, b in zip(scores['pretrained'], scores['trained_here'])), 23)
        self.assertIn('23 wins, 2 losses, 1 tie', section('03'))
        self.assertIn('23 wins, 2 losses, 1 tie', printed(__import__('step3_measure').main))
        self.assertEqual(sum(a < b for a,b in zip(scores['trained_here'], scores['average'])), 15)
        self.assertEqual([w for w,a,b in zip(DATA['weeks'], scores['trained_here'], scores['pretrained']) if a == b], ['2026-08-10'])
        self.assertEqual(f"{mean(DATA['errors']['24h']['average']):.2%}", '6.78%')

    def test_perfect_foresight(self):
        c = DATA['constraints']
        self.assertEqual([r['served'] for k, r in c.items() if k.endswith('energy_bound')], [0.8772] * 4)
        few = [r['served'] for k, r in c.items() if k.endswith('vehicles_bound')]
        self.assertAlmostEqual(max(few) - min(few), 0.0004)
        behind = c['last_week_vehicles_bound']['served'] - c['perfect_foresight_vehicles_bound']['served']
        self.assertAlmostEqual(behind, 0.0002)
        self.assertIn('0.02 points behind', section('04'))
        room = [round(c[k + '_energy_bound']['reserve_vehicles']) for k in ('last_week', 'model')]
        self.assertIn('roughly {} cars’ worth of rides to {}.'.format(*room), section('04'))
        self.assertIn('87.72%', section('04'))
        self.assertEqual(DATA['control']['plan_with_prices_1000']['forced_call_share'], 1)
        text = printed(__import__('step4_improve').main)
        self.assertIn('last week 87.72% | model 87.72% | perfect foresight 87.72% | broken feed 87.72%', text)
        self.assertIn('Low batteries, 100% of the time', text)

    def test_policy_table_and_money(self):
        rows = {name: DATA['policies'][key] for name, key in step5_decide.OPTIONS.items()}
        labels = {'plain rule': 'Plain rule, call cars in at low charge', 'clock rule': 'Clock rule, wait for a free charger',
                  'price-aware plan': 'Price-aware plan', 'clock-steered plan': 'Clock-steered plan'}
        cost, margin = 'energy_cost_per_vehicle_day', 'fares_less_energy_per_vehicle_day'
        for name, label in labels.items():
            r = rows[name]
            self.assertEqual(table_row('05', label), [f"{r['served']:.2%}", f'${r[cost]:.2f}', f'${r[margin]:.2f}'])
        plan, clock, plain = rows['clock-steered plan'], rows['clock rule'], rows['plain rule']
        self.assertIn(f'saves ${plan[cost] - clock[cost]:.2f} in electricity', section('05'))
        self.assertIn(f'**${plan[margin] - clock[margin]:.2f} behind**', section('05'))
        self.assertIn(f'beats the plain rule by ${plan[margin] - plain[margin]:.2f}', section('05'))
        no_clock = DATA['policies']['plan']
        self.assertIn(f'Without clock steering the same plan earned ${no_clock[margin]:.2f}, so about $2.90', section('05'))
        self.assertAlmostEqual(plan[margin] - no_clock[margin], 2.90, delta=0.01)
        self.assertAlmostEqual(clock['served'] - 0.99, 0.0003)
        self.assertIn('Three runs missed the promise', section('05'))

    def test_replays(self):
        from lab import replays
        for key in step5_decide.OPTIONS.values():
            rows = replays(key)
            self.assertEqual([r['seed'] for r in rows], list(range(401,406)))
            for metric in ('served','stranded','energy_cost_per_vehicle_day','fares_less_energy_per_vehicle_day'):
                self.assertAlmostEqual(mean(r[metric] for r in rows), DATA['policies'][key][metric], delta=0.000051)
        for key,charge in [('fault','27.94%'),('fault_guarded','37.78%')]:
            rows = replays(key)
            self.assertEqual([r['seed'] for r in rows], [311,312,313])
            self.assertAlmostEqual(mean(r['served'] for r in rows), DATA['monitor'][key+'_1000']['served'],delta=0.000051)
            self.assertEqual(f"{mean(r['ending_soc'] for r in rows):.2%}", charge)
            self.assertIn(charge, section('06'))

    def test_decision(self):
        from lab import replays, RUNS
        clock = replays('threshold_steered_waits')
        self.assertEqual([r['seed'] for r in clock if r['served'] < .99], [403,404,405])
        self.assertEqual(f"{clock[3]['served']:.2%}",'99.00%')
        self.assertEqual(step5_decide.choose(98.7,'energy'),'clock rule')
        for floor in [99,99.03,99.5,99.82,100]:
            for goal in ('energy','margin'):
                self.assertEqual(step5_decide.choose(floor,goal),'clock-steered plan')
        saved = [dict(r) for r in RUNS]
        try:
            clock[0]['stranded'] = 1
            self.assertFalse(step5_decide.qualifies('threshold_steered_waits',98))
            RUNS.clear()
            self.assertEqual(step5_decide.choose(99,'energy'),'hold')
        finally:
            RUNS[:] = saved

    def test_the_switch_did_the_damage(self):
        m, rows = DATA['monitor'], step6_monitor.recorded('1000')
        self.assertEqual([f'{v:.2%}' for v in rows.values()], ['88.69%', '88.69%', '87.48%', '88.93%'])
        self.assertEqual(set(step6_monitor.recorded('500').values()), {1.0})
        for size in ('500', '1000'):
            self.assertEqual(m['sound_guarded_' + size]['runs_that_fell_back'], 0)
            self.assertEqual(m['fault_guarded_' + size]['runs_that_fell_back'], 3)
            self.assertEqual(m['fault_guarded_' + size]['hours_to_fall_back_worst'], 8)
        text = printed(step6_monitor.main)
        self.assertIn('Fault cost +0.00 points | fallback changed it by -1.21', text)
        for figure in ('88.69%', '87.48%', '88.93%', '121 more missed rides', 'within eight hours'):
            self.assertIn(figure, section('06'))
        self.assertEqual([round((1 - v) * 10000) for v in rows.values()], [1131, 1131, 1252, 1107])
        self.assertIn('Healthy forecast 1,131, broken forecast 1,131, broken forecast with fallback 1,252, simple rule all week 1,107', section('06'))

    def test_charts(self):
        self.assertEqual(chart(), (ROOT / 'forecast.svg').read_text())
        for name, svg in panels():
            self.assertEqual(svg, (ROOT / (name + '.svg')).read_text())
        self.assertRegex((ROOT / 'fallback.svg').read_text(), '1,252')


class SmallDepot(unittest.TestCase):
    def test_accounts_balance(self):
        for power in (100, 250):
            for concert in (False, True):
                for run in depot.compare(power, concert).values():
                    self.assertEqual(run['start_charge']+run['charged'],run['served']+run['end_charge'])
                    self.assertEqual(len(run['hours']), 168)
                    self.assertLessEqual(run['charged'], power * 168)
                    for asked, served, road, charging, waiting in run['hours']:
                        self.assertLessEqual(served, min(asked, road * depot.PER_HOUR))
                        self.assertEqual(road + charging + waiting, depot.CARS)
                    self.assertEqual(run['served'], sum(h[1] for h in run['hours']))

    def test_energy_limits_the_week(self):
        for run in depot.compare(100).values():
            self.assertEqual(run['charged'], 100 * 168)
            # Nobody can serve more than the week's charge plus full batteries at the start.
            self.assertLessEqual(run['served'], 100 * 168 + depot.CARS * depot.BATTERY)

    def test_only_the_concert_is_news(self):
        for hour in range(24):
            for day in range(depot.WARMUP, depot.DAYS):
                changed = depot.requests(day, hour, True) != depot.requests(day, hour)
                self.assertEqual(changed, day == depot.FRIDAY and 19 <= hour <= 22)
                self.assertEqual(depot.predict('last week', day, hour, True), depot.predict('last week', day, hour))
                self.assertEqual(depot.predict('perfect', day, hour, True), depot.requests(day, hour, True))
        self.assertEqual(depot.predict('broken', 2, 12), depot.predict('last week', 2, 12))
        self.assertEqual(depot.predict('broken', 3, 12), depot.predict('last week', 3, 12) // 3)

    def test_ceiling_table(self):
        for label, power, concert in (('Short of power', 100, False), ('Plenty of power', 250, False),
                                      ('Plenty of power, surprise concert on Friday', 250, True)):
            runs = depot.compare(power, concert)
            a, b = runs['last week'], runs['perfect']
            self.assertEqual(table_row('04', label), [f'{depot.share(a):.2%}', f'{depot.share(b):.2%}', f'{depot.in_control(b):.0%}'])
            self.assertEqual(f'{depot.in_control(a):.0%}', f'{depot.in_control(b):.0%}')
        self.assertEqual(b['served'],sum(min(h[0],300) for h in b['hours']))
        self.assertEqual(round(depot.parked(depot.simulate(100, 'perfect'))), 50)
        self.assertIn('about 50 of the 100 cars', section('04'))

    def test_switch_table(self):
        for place, power in (('Short of power (100)', 100), ('Just enough (130)', 130), ('Plenty (250)', 250)):
            runs = depot.compare(power)
            for action, name in (('keep the planner', 'broken'), ('switch to the rule', 'broken + fallback')):
                first, *rest = depot.days(runs[name])
                self.assertEqual(table_row('06', f'{place}, {action}'),
                                 [f'{first:.0%}', f'{mean(rest):.0%}', f'{depot.share(runs[name]):.2%}'])
            drop = depot.days(runs['broken'])[0] - depot.days(runs['broken + fallback'])[0]
            self.assertGreater(drop, 0.065)
            self.assertEqual(runs['broken + fallback']['switched_after'], 8)
        self.assertIn('about seven points or more on the first day at all three depots', section('06'))
        change = {p: depot.share(depot.simulate(p, 'broken', fallback=True)) - depot.share(depot.simulate(p, 'broken')) for p in (180, 200, 250)}
        self.assertLess(change[180], 0)
        self.assertGreater(change[200], 0)
        self.assertIn('At 200, the switch takes seven days', section('06'))
        ahead = [depot.payback(depot.simulate(p, 'broken'), depot.simulate(p, 'broken', fallback=True)) for p in (100, 130, 250)]
        self.assertEqual(ahead, [None, None, 4])
        keep, switch = [depot.simulate(250, 'broken', fallback=f) for f in (False, True)]
        gap = [sum(b[1]-a[1] for a,b in zip(keep['hours'][:h], switch['hours'][:h])) for h in (72,96)]
        self.assertEqual(gap, [-28,80])
        self.assertEqual(depot.payback(depot.simulate(200, 'broken'), depot.simulate(200, 'broken', fallback=True)), 7)
        self.assertEqual(depot.simulate(100,'broken',fallback=True)['end_charge']-depot.simulate(100,'broken')['end_charge'], 279)
        self.assertIn('28 rides behind after three days and 80 ahead after four', section('06'))
        served = lambda *days: {'hours': [[0, n / 24] for n in days for _ in range(24)]}
        self.assertEqual(depot.payback(served(48, 48, 48), served(24, 72, 96)), 3)
        self.assertEqual(depot.payback(served(48, 48, 48), served(72, 0, 96)), 3)
        self.assertIsNone(depot.payback(served(48, 48), served(72, 0)))
        for name in ('last week', 'perfect'):
            self.assertIsNone(depot.simulate(100, name, fallback=True)['switched_after'])


class Review(unittest.TestCase):
    def save(self, text):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = Path(folder.name) / 'mine.csv'
        path.write_text(text)
        return path

    def test_example(self):
        numbers = review.read(ROOT / 'example-review.csv')
        self.assertEqual([c for _, c, _ in review.checks(numbers, 1)], [3, 2, 0.5, -21, 12])
        few, many = (review.checks(numbers, 1, n) for n in (500, 10000))
        self.assertIn('Inconclusive', few[1][2])
        self.assertIn('0.76 to 3.24', many[1][2])
        self.assertIn('too small', many[1][2])
        self.assertIn('Worth pursuing', review.checks(numbers, 1, 50000)[1][2])
        self.assertIn('Insufficient benefit', review.checks(numbers, 1, 100000)[2][2])
        self.assertIn('Worse in this test', review.checks(numbers | {'candidate': 51}, 1, 500)[1][2])
        self.assertIn('Observed gap only', review.checks(numbers, 1)[1][2])
        self.assertIn('Inconclusive', printed(review.main))

    def test_matched_replays(self):
        n = review.read(ROOT / 'example-review.csv')
        few = review.checks(n, 1, 500)
        many = review.checks(n | {'candidate': 98}, 1, 10000)
        self.assertEqual(few[3:], many[3:])
        self.assertIn('Replay loss', few[3][2])
        self.assertIn('Replay gain', few[4][2])
        self.assertIn('Leave switching off', review.checks(n | {'fallback': 49}, 1)[4][2])
        self.assertIn('Untested', review.checks(n | {'healthy': None}, 1)[3][2])
        self.assertTrue(all('Untested' in row[2] for row in review.checks({}, 1)))

    def test_extreme_rates_and_expert_check(self):
        for rate in (0, 100):
            lo, hi = review.interval(rate, rate, 30)
            self.assertLess(lo, -10)
            self.assertGreater(hi, 10)
        n = dict.fromkeys(review.NEEDED, 70) | {'candidate': 85}
        self.assertIn('Check the benchmark', review.checks(n, 1, 500)[0][2])
        self.assertIn('Inconclusive', review.checks(n | {'candidate': 70}, 1, 30)[1][2])

    def test_bad_files(self):
        for text in ('', 'a,b\n1,2\n', 'system,outcome\nother,3\n', 'system,outcome\ntoday,3\ntoday,4\n',
                     'system,outcome\ntoday,120\n', 'system,outcome\ntoday,nan\n', 'system,outcome\ntoday,many\n',
                     'system,outcome\ntoday,0.71\ncandidate,0.93\n'):
            with self.assertRaises(ValueError, msg=text):
                review.read(self.save(text))
        self.assertEqual(review.read(self.save('system,outcome\ntoday,71%\n'))['today'], 71)
        self.assertIsNone(review.read(self.save('system,outcome\ntoday,\n'))['today'])


class Page(unittest.TestCase):
    PAGE = (ROOT / 'lab.html').read_text()

    def test_page_matches_the_lesson(self):
        self.assertIn((ROOT / 'evidence.json').read_text(), self.PAGE)
        for figure in set(re.findall(r'\$?\d[\d,.]*\d%?', README.split('## Check the evidence')[0])):
            self.assertIn(figure, self.PAGE)
        for name in re.findall(r'<details id="([^"]+)">', self.PAGE):
            self.assertIn(html.escape((ROOT / name).read_text()), self.PAGE, name)
        for number in range(1, 8):
            self.assertRegex(self.PAGE, rf'<h2 id="0{number}-')
        self.assertNotRegex(self.PAGE, r'<script[^>]+src=|<link[^>]+href=')

    @unittest.skipUnless(shutil.which('node'), 'Node.js compares the page with Python')
    def test_page_runs_the_same_depot(self):
        engine = re.search(r'/\* depot \*/(.*?)/\* end depot \*/', self.PAGE, re.S)[1]
        cases = [(p, c, arm) for p in (80, 100, 125, 250) for c in (False, True) for arm in depot.ARMS]
        call = f'{engine};console.log(JSON.stringify({json.dumps(cases)}.map(([p,c,a])=>simulate(p,{{...ARMS[a],concert:c}}))))'
        page = json.loads(subprocess.run(['node', '-e', call], capture_output=True, text=True, check=True).stdout)
        for (power, concert, arm), run in zip(cases, page, strict=True):
            self.assertEqual(run, depot.simulate(power, concert=concert, **depot.ARMS[arm]), (power, concert, arm))

    @unittest.skipUnless(shutil.which('node'), 'Node.js compares the page with Python')
    def test_page_gives_the_same_review(self):
        code = re.search(r'/\* review \*/(.*?)/\* end review \*/', self.PAGE, re.S)[1]
        scores = (None, 60, 61, 70.4, 71)
        cases = [(*row, row[0], 1, n) for n in (500, 10000) for row in itertools.product(scores, repeat=6)]
        call = f'{code};console.log(JSON.stringify({json.dumps(cases)}.map(c=>checks(...c))))'
        page = json.loads(subprocess.run(['node'], input=call, capture_output=True, text=True, check=True).stdout)
        for case, rows in zip(cases, page, strict=True):
            self.assertEqual([tuple(row) for row in rows], review.checks(dict(zip(review.NEEDED, case)), case[7], case[8]), case)


class Commands(unittest.TestCase):
    def execute(self, script, *args):
        return subprocess.run([sys.executable, '-B', '-S', str(ROOT / script), *args], capture_output=True, text=True)

    def test_run(self):
        complete = self.execute('run.py').stdout
        steps = sorted(path.name for path in ROOT.glob('step*.py'))
        self.assertEqual(len(steps), 6)
        for step in [*steps, 'review.py']:
            result = self.execute(step)
            self.assertEqual(result.returncode, 0)
            self.assertIn(result.stdout, complete)

    def test_bad_arguments(self):
        for script, *args in (('depot.py', '--power', '0'), ('step2_break.py', '--drop', '100'),
                              ('step5_decide.py', '--minimum', '101'), ('review.py', 'missing.csv'), ('review.py', '--worth', '0'),
                              ('review.py', '--worth', 'nan'), ('review.py', '--cases', '29')):
            self.assertEqual(self.execute(script, *args).returncode, 2, (script, args))


if __name__ == '__main__':
    unittest.main()
