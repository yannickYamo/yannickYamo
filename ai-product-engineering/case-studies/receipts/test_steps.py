import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from chart import CHARTS
from lab import interval, observations, removed_per_catch, score

HERE = Path(__file__).resolve().parent
README = (HERE / 'README.md').read_text(encoding='utf-8')


def run(script, *args):
    """Run a step from another folder, without site packages, as a learner would."""
    with tempfile.TemporaryDirectory() as cwd:
        done = subprocess.run([sys.executable, '-B', '-S', str(HERE / script), *args],
                              cwd=cwd, capture_output=True, text=True)
    return done.returncode, done.stdout, done.stderr


def squeeze(text):
    return re.sub(r'\s+', ' ', text)


class Steps(unittest.TestCase):
    def test_every_step_runs_and_run_py_includes_it(self):
        steps = sorted(p.name for p in HERE.glob('step[1-6]_*.py'))
        self.assertEqual(len(steps), 6)
        code, complete, _ = run('run.py')
        self.assertEqual(code, 0)
        for name in steps:
            code, output, errors = run(name)
            with self.subTest(step=name):
                self.assertEqual((code, errors), (0, ''))
                self.assertIn(output, complete)

    def test_output_blocks_in_the_readme_are_real(self):
        """Every line of each ```text block is printed by the command it follows."""
        complete = squeeze(run('run.py')[1])
        blocks = re.findall(r'```text\n(.*?)```', README, re.S)
        self.assertEqual(len(blocks), 4)
        for block in blocks:
            lines = [squeeze(x).strip() for x in block.splitlines()]
            for line in lines:
                with self.subTest(line=line):
                    self.assertIn(line.removeprefix('Page: '), complete)

    def test_learner_claims(self):
        for claim, reason in (('Northstar rejected Meridian for $42 million.', 'ok'),
                              ('Northstar announced it would not acquire Meridian for $42 million.', 'polarity_mismatch'),
                              ('Northstar announced it would acquire Meridian for $42 billion.', 'figure_not_in_quote')):
            with self.subTest(claim=claim):
                self.assertRegex(run('step2_break.py', claim)[1], rf'Code verdict: +{reason}\n')

    def test_error_table_matches_step_3(self):
        output = run('step3_measure.py')[1]
        names = {'Wrong figure': 'wrong_figure', 'Fabricated quote': 'fabricated_quote',
                 'Wrong company': 'wrong_company', 'Reversed yes or no': 'polarity',
                 'Says more than the quote': 'beyond_quote', 'Changed meaning': 'meaning_changed'}
        for title, kind in names.items():
            shown = re.search(rf'\| \**{title}\** \| \**(\d+) of (\d+)', README)
            with self.subTest(kind=kind):
                self.assertIn(f'{kind}: {shown[1]}/{shown[2]}\n', output)

    def test_figures_in_the_prose(self):
        """Each figure is computed from the data, then looked for in the sentence that quotes it."""
        first, attack, pages = score(observations('round1'), 'code'), score(observations('attack')), score(observations('pages'))
        shown = first['useful'] + first['leaked']
        n = pages['useful'] + pages['lost']
        low, high = interval(pages['useful'], n)
        words = {5: 'five', 8: 'eight', 16: 'Sixteen'}
        final, fresh, fresh_final = score(observations('round1')), score(observations('round2'), 'code'), score(observations('round2'))
        taken_back = score([r for r in observations('attack') if r['category'] == 'next_sentence_retraction'])
        by_reader = sum(r['reason'] == 'not_stated' for r in observations('pages'))
        kept, passed = first['useful'] / 60, first['leaked'] / 60
        at_one_percent = 0.99 * kept / (0.99 * kept + 0.01 * passed)
        sentences = [
            f"{first['useful']} of {shown}, or {first['useful'] / shown:.1%}",
            f"{first['useful']} of 60, or {first['useful'] / 60:.1%}",
            f"The total is {first['leaked']} of 60",
            f"{attack['leaked']} misses out of {attack['leaked'] + attack['blocked']}",
            f"proposed {n} claims", f"removed {pages['lost']} useful facts",
            f"interval from {low:.0%} to {high:.0%}",
            f"fell from {first['leaked']} to {final['leaked']}.",
            f"stopped all {fresh['leaked'] - fresh_final['leaked']} that got past the code",
            f"The {words[fresh['lost']]} that went missing",
            f"{words[attack['leaked']]} of those beat both stages",
            f"{words[taken_back['leaked']]} beat the reader too",
            f"The reader made {by_reader} of those removals and the code made {pages['lost'] - by_reader}",
            f"score about {at_one_percent:.1%}",
            f"about {removed_per_catch(pages, 0.01):.0f} supported claims",
            f"from {99 * (1 - high):.0f} to {99 * (1 - low):.0f}.",
            f"instead of {final['leaked']}, {fresh_final['leaked']} and {attack['leaked']}",
            f"| 1% | {removed_per_catch(pages, 0.01):.1f} |", f"| 10% | {removed_per_catch(pages, 0.10):.1f} |",
            f"steps 3 and 4 | {removed_per_catch(pages, 0.50):.1f} |",
        ]
        for sentence in sentences:
            with self.subTest(sentence=sentence):
                self.assertIn(sentence, README)

    def test_alt_text_is_the_chart_description(self):
        for name, draw in CHARTS.items():
            alt = re.search(rf'!\[(.*?)\]\({re.escape(name)}\)', README)[1]
            with self.subTest(chart=name):
                self.assertIn(f'<title id="title">{alt}</title>', draw())

    def test_release_bar(self):
        self.assertIn('needs 48 of 59 -> HOLD', run('step5_decide.py', '--minimum', '80')[1])
        self.assertIn('needs 42 of 59 -> RETENTION BAR MET', run('step5_decide.py', '--minimum', '70')[1])
        self.assertEqual(run('step5_decide.py', '--minimum', '101')[0], 2)

    def test_bad_audit_is_explained_without_a_traceback(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'audit.csv'
            path.write_text('id,label,kept\na,true,1\n')
            code, _, errors = run('step6_monitor.py', str(path))
        self.assertEqual(code, 2)
        self.assertIn('Row 2 (a): label must be supported or unsupported', errors)
        self.assertNotIn('Traceback', errors)


    def test_published_only_cannot_establish_recall(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'published.csv'
            path.write_text('id,label,kept\na,supported,1\nc,unsupported,1\n')
            code, output, _ = run('step6_monitor.py', str(path))
        self.assertEqual(code, 0)
        self.assertIn('Recall: unknown', output)
        self.assertNotIn('Recall: 1/1', output)
        self.assertIn('Unsupported but published: c', output)

    def test_unquoted_claim_is_not_silently_truncated(self):
        self.assertEqual(run('step2_break.py', 'Northstar', 'rejected', 'Meridian')[0], 2)


    def test_f8_missing_prices_stay_available_for_review(self):
        from review import replay, route
        record = replay()
        self.assertEqual(record['reason'], 'figure_not_in_quote')
        self.assertEqual(record['label'], 'supported')
        self.assertEqual(record['quote'], 'Day passes (per agent per day)')
        self.assertIn('$2, $7 and $12', record['claim'])
        self.assertEqual(record['review'], 'check evidence first')
        self.assertEqual(route(record, enabled=False), 'standard review')

    def test_review_load_and_residual_risk(self):
        from review import workload, route
        self.assertEqual(workload(observations('round2')), (68, 0))
        self.assertEqual(workload(observations('attack')), (24, 16))
        self.assertEqual(workload(observations('pages')), (16, 0))
        self.assertEqual(route({'kept': '1'}), 'standard review')
        with self.assertRaises(ValueError):
            route({'kept': ''})


    def test_review_queue_table_matches_the_replay(self):
        from review import workload
        output = squeeze(run('step5_decide.py')[1])
        for title, group in (('Fresh controlled cases', 'round2'), ('Deliberate attacks', 'attack'),
                             ('Real-page example', 'pages')):
            rows = observations(group)
            flags, missed = workload(rows)
            with self.subTest(sample=title):
                self.assertRegex(README, rf'\| {title} \| {flags}/{len(rows)} \| {missed}\b')
                self.assertIn(f'{group}: {flags}/{len(rows)} flagged, {missed} unsupported claims unflagged', output)

    def test_f8_trace_is_printed_with_its_reason(self):
        self.assertIn('Code: figure_not_in_quote -> proposed action: check evidence first',
                      squeeze(run('step6_monitor.py')[1]))

    def test_counts_and_arithmetic_in_the_readme(self):
        total = sum(len(observations(group)) for group in ('round1', 'round2', 'attack', 'pages'))
        self.assertIn(f'{total} saved decisions', README)
        kept, supported = map(int, re.search(r'kept (\d+) of (\d+) supported claims', README).groups())
        through, wrong = map(int, re.search(r'let (\d+) of (\d+) unsupported claims through', README).groups())
        self.assertIn(f'{supported - kept} supported claims lost for {wrong - through} errors caught', README)
        self.assertIn(f'300 minutes against {supported - kept} lost', README)
        # Largest miss rate that still gives 20 catches in a row one time in 20.
        self.assertIn(f'as high as {1 - 0.05 ** (1 / 20):.0%}', README)

    def test_rollback_preserves_every_claim_and_restores_order(self):
        from review import review_queue
        for group in ('round1', 'round2', 'attack', 'pages'):
            rows = observations(group)
            expected = [r for r in rows if r['kept'] == '0'] + [r for r in rows if r['kept'] == '1']
            for enabled, order in ((True, expected), (False, rows)):
                queue = review_queue(rows, enabled)
                self.assertEqual([r['id'] for r in queue], [r['id'] for r in order])
                if not enabled:
                    self.assertTrue(all(r['review'] == 'standard review' for r in queue))


if __name__ == '__main__':
    unittest.main()
