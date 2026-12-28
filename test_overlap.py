import unittest
from overlap import clearances,intervals

class Trace(unittest.TestCase):
    def test_asymmetry(self):
        self.assertEqual(list(clearances('22200111002',10,(12,65),(20,40))),[-25,-8])

    def test_idle(self):
        for x in ('','000','111001'):
            self.assertEqual(list(clearances(x,10,(0,0),(0,0))),[])

    def test_short(self):
        with self.assertRaises(ValueError):
            list(intervals('2',10,(20,0),(1,1)))
