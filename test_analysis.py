import unittest
from analyze import number, summarize


class Tests(unittest.TestCase):
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            number("nan")

    def test_window(self):
        self.assertEqual(summarize({i: (i, 2) for i in range(5)})[::2], (2.5,2,4))

    def test_uneven(self):
        with self.assertRaises(ValueError):
            summarize({i: (1,2) for i in [0,1,3]})
