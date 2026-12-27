"""Compile the real sweep and verify the fourth period against pulse widths."""
import csv
import pathlib
import subprocess
import tempfile
import unittest

class Sweep(unittest.TestCase):
    def test_pulse_loss(self):
        with tempfile.TemporaryDirectory() as tmp:
            exe = str(pathlib.Path(tmp)/'sweep')
            subprocess.run(['cc','-std=c11','-Wall','-Werror','gate.c','sweep.c','-o',exe],check=True)
            data = subprocess.check_output([exe],text=True)
        rows = list(csv.DictReader(data.splitlines()))
        self.assertEqual(len(rows),8)
        for d,row in enumerate(rows):
            high = max(0,6-d)
            # Once high disappears there is no turn-off to delay the next low.
            low = 10-d if high else min(10,16-d)
            self.assertEqual(list(map(int,row.values())),[d,high,low,16-high-low])
        self.assertEqual(data,pathlib.Path('sweep.csv').read_text())
