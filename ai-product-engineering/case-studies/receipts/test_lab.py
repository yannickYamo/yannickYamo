import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from chart import CHARTS
from lab import decide, fraction, interval, observations, read_audit, removed_per_catch, score

HERE = Path(__file__).resolve().parent


class Evidence(unittest.TestCase):
    """The counts the lesson quotes, written out by hand."""

    def test_counts_for_every_set(self):
        expected = {
            ('round1', 'code'): (58, 2, 17, 43), ('round1', 'kept'): (58, 2, 2, 58),
            ('round2', 'code'): (52, 8, 24, 36), ('round2', 'kept'): (52, 8, 0, 60),
            ('attack', 'code'): (0, 0, 40, 0), ('attack', 'kept'): (0, 0, 16, 24),
            ('pages', 'kept'): (43, 16, 0, 0),
        }
        for (group, column), counts in expected.items():
            with self.subTest(group=group, column=column):
                self.assertEqual(tuple(score(observations(group), column).values()), counts)
        self.assertEqual(sum(len(observations(g)) for g in ('round1', 'round2', 'attack', 'pages')), 339)

    def test_retraction_attacks(self):
        cases = [r for r in observations('attack') if r['category'] == 'next_sentence_retraction']
        self.assertEqual(score(cases), dict(useful=0, lost=0, leaked=5, blocked=1))

    def test_charts_match_the_data(self):
        for name, draw in CHARTS.items():
            with self.subTest(chart=name):
                saved = (HERE / name).read_text(encoding='utf-8')
                self.assertEqual(saved, draw())
                ET.fromstring(saved)


class Decisions(unittest.TestCase):
    def test_release_bar_boundary(self):
        self.assertEqual(decide(dict(useful=48, lost=11), 80), 'RETENTION BAR MET')
        self.assertEqual(decide(dict(useful=47, lost=12), 80), 'HOLD')
        self.assertEqual(decide(dict(useful=8, lost=2), 80), 'RETENTION BAR MET')  # exactly on the bar
        self.assertEqual(decide(dict(useful=0, lost=0), 80), 'INSUFFICIENT LABELS')

    def test_interval(self):
        for x, n, low, high in ((43, 59, 0.604, 0.826), (60, 60, 0.940, 1), (16, 40, 0.2635, 0.5540)):
            got = interval(x, n)
            self.assertAlmostEqual(got[0], low, places=3)
            self.assertAlmostEqual(got[1], high, places=3)

    def test_removed_per_catch(self):
        pages = dict(useful=43, lost=16)
        for share, expected in ((0.01, 26.8), (0.10, 2.4), (0.50, 0.3)):
            self.assertEqual(round(removed_per_catch(pages, share), 1), expected)

    def test_unknown_rate(self):
        self.assertEqual(fraction(0, 0), 'unknown')


class Audit(unittest.TestCase):
    def test_exercise(self):
        rows = read_audit(HERE / 'example-audit.csv')
        for key, value, expected in [('', '', (2, 3, 4)), ('b', '1', (3, 4, 4)), ('c', '0', (2, 2, 4))]:
            c = score([dict(row, kept=value) if row['id'] == key else row for row in rows])
            self.assertEqual((c['useful'], c['useful'] + c['leaked'], c['useful'] + c['lost']), expected)

    def test_bad_files_are_refused(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'bad.csv'
            for contents in ('id,label,kept,kept\na,supported,0,1', 'id,label,kept\na,supported',
                             'id,label,kept\na,supported,1,0', 'id,label,kept\n,supported,1',
                             'id,label,kept\na,supported,1\na,supported,0', 'id,label,kept\na,true,1',
                             'id,label,kept\na,supported,', 'id,label,kept\n'):
                path.write_text(contents)
                with self.subTest(contents=contents), self.assertRaises(ValueError):
                    score(read_audit(path))


if __name__ == '__main__':
    unittest.main()
