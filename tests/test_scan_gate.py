import sys,unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills/safe-skill-gate/scripts'))
import scan_gate
class T(unittest.TestCase):
    def test_only_safe_passes(self):
        for rec,ok in (('SAFE',True),('CAUTION',False),('DO_NOT_INSTALL',False),(None,False)):
            self.assertEqual(scan_gate.verdict({'risk_assessment':{'recommendation':rec},'execution_successful':True})[0],ok)
        self.assertFalse(scan_gate.verdict({'risk_assessment':{'recommendation':'SAFE'}})[0])
    def test_missing_scanner_blocks(self):
        with mock.patch('shutil.which',return_value=None): self.assertEqual(scan_gate.main('x'),2)
if __name__=='__main__': unittest.main()
