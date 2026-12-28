import unittest
from timing import gap_ticks,both_directions

class Timing(unittest.TestCase):
    def test_minimality(self):
        for tick in range(1,51):
            for off in range(101):
                for on in (0,13,50):
                    d=gap_ticks(tick,off,on,5)
                    self.assertGreaterEqual(d*tick+on-off,5)
                    if d:
                        self.assertLess((d-1)*tick+on-off,5)

    def test_direction(self):
        self.assertEqual(both_directions(10,(12,65),(20,40),10),6)

    def test_invalid(self):
        for x in (0,-1,1.2):
            with self.assertRaises(ValueError):
                gap_ticks(x,10,5)
