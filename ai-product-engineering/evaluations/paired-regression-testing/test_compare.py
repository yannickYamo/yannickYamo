import unittest
from io import StringIO
from compare import compare


class TestPairs(unittest.TestCase):
    def read(self, body):
        return compare(StringIO("id,current,candidate\n" + body))

    def test_net_hides_loss(self):
        result = self.read("a,1,0\nb,0,1\nc,0,1\nd,1,1\ne,0,0")
        self.assertEqual(result, dict(pairs=5, net=1, lost=["a"], gained=["b","c"],
                                      both_passed=["d"], both_failed=["e"]))

    def test_equal_totals_can_hide_regression(self):
        result = self.read("a,1,0\nb,0,1")
        self.assertEqual((result["net"], result["lost"]), (0, ["a"]))

    def test_fail_closed(self):
        for bad in ["", "a,1,0\na,0,1", "a,1,", "a,0,2", " ,1,0", "a,1", "a,1,1,0"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.read(bad)

    def test_reversed_columns(self):
        with self.assertRaises(ValueError):
            compare(StringIO("id,candidate,current\na,1,0"))
