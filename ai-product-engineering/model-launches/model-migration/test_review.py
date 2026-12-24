import csv
import unittest
from pathlib import Path
from review import summarize


class ReviewTests(unittest.TestCase):
    def setUp(self):
        with Path(__file__).with_name('pilot.csv').open() as stream:
            self.rows = list(csv.DictReader(stream))

    def test_pilot(self):
        report = list(summarize(self.rows))
        self.assertEqual([r[3] for r in report], [4, 1, 4, 5, 3, 3])
        self.assertEqual([r[5] for r in report], [2, 7, 2, 1, 5, 3])
        self.assertEqual(report[2][-1], 'p04')
        self.assertEqual(report[4][-1], 'p03,p05,p06')
        self.assertEqual([r[6] for r in report],
                         ['$0.041', '$0.168', '$0.062', '$0.038', '$0.117', '$0.060'])

    def test_bad_pairs(self):
        for rows in ([], self.rows[1:], self.rows + self.rows[:1]):
            with self.assertRaises(ValueError):
                list(summarize(rows))

    def test_no_acceptances(self):
        self.assertTrue(all(r[6] == 'undefined' for r in
                            summarize(dict(row, accepted=0) for row in self.rows)))

    def test_failed_attempt_cost(self):
        for row in self.rows:
            row['estimated_usd'] = '1'
        self.rows[0]['accepted'] = '0'
        self.assertEqual(list(summarize(self.rows))[0][6], '$1.200')
