import contextlib, io, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/skill-manager/scripts'))
import skill_manager as sm

class Lifecycle(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); root = Path(self.t.name)
        self.src = root / 'demo'; self.src.mkdir()
        self.write('one'); self.dir = root / 'skills'
    def tearDown(self): self.t.cleanup()
    def write(self, body):
        (self.src / 'SKILL.md').write_text(f'---\nname: demo\ndescription: Demo skill.\n---\n{body}\n')
    def run_cmd(self, *a):
        with contextlib.redirect_stdout(io.StringIO()): return sm.main(['--dir', str(self.dir), *a])
    def text(self): return (self.dir / 'demo/SKILL.md').read_text()
    def test_lifecycle(self):
        self.assertEqual(self.run_cmd('install', str(self.src)), 2)
        self.assertFalse((self.dir / 'demo').exists())
        self.run_cmd('install', str(self.src), '--yes'); self.assertIn('one', self.text())
        self.write('two'); self.run_cmd('update', 'demo', '--yes'); self.assertIn('two', self.text())
        self.run_cmd('rollback', 'demo', '--yes'); self.assertIn('one', self.text())
        self.run_cmd('disable', 'demo', '--yes'); self.assertFalse((self.dir / 'demo').exists())
        self.run_cmd('enable', 'demo', '--yes'); self.run_cmd('remove', 'demo', '--yes')
        self.assertFalse((self.dir / 'demo').exists())
    def test_rejects_bad_name_and_escape(self):
        with self.assertRaises(SystemExit): self.run_cmd('remove', '../x', '--yes')
        with self.assertRaises(SystemExit): self.run_cmd('inspect', str(self.src), '--path', '..')

if __name__ == '__main__': unittest.main()
