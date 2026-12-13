import unittest
from envnames import keys


class Tests(unittest.TestCase):
    def test_basic(self):
        self.assertTrue(keys("export X=1") == {"X"})

    def test_boundary(self):
        self.assertTrue(keys("# hi\nA=a=b\nA=") == {"A"})

    def test_additional(self):
        self.assertTrue(keys("  ") == set())
