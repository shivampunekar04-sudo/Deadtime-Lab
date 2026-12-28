import unittest,subprocess,tempfile,sys
from pathlib import Path
from audit import audit

class Integration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp=tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.exe=Path(tmp.name)/'replay'
        subprocess.run(['cc','-std=c11','-Wall','-Werror','gate.c','replay.c','-o',cls.exe],check=True)

    def test_grid(self):
        rows=list(audit(self.exe))
        self.assertEqual(len(rows),15)
        for i,(_,_,edges,_,valid) in enumerate(rows):
            self.assertEqual(edges,7)
            self.assertEqual(valid,i%3!=0)

    def test_csv(self):
        data=subprocess.check_output([sys.executable,'audit.py',self.exe],text=True)
        self.assertEqual(data,Path('clearance.csv').read_text())

    def test_input(self):
        for arg,stream in [('65536','2'),('-1','1'),('1','X'),('3x','1')]:
            self.assertEqual(subprocess.run([self.exe,arg],input=stream,text=True).returncode,2)
