import json,re,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1]
class T(unittest.TestCase):
    def test_every_skill_in_one_section(self):
        s=json.loads((R/'sources/sections.json').read_text())
        listed=[x for v in s.values() for x in v['skills']]
        self.assertEqual(sorted(listed),sorted(p.name for p in (R/'skills').iterdir()))
    def test_skills_name_repositories(self):
        for p in (R/'skills').glob('*/SKILL.md'):
            if p.parent.name!='sarathi': self.assertIn('## Repositories for this skill',p.read_text(),p.parent.name)
if __name__=='__main__': unittest.main()
