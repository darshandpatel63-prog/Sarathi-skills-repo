"""Generate sections/, per-skill repository blocks and SOURCES.md from sources/*.json."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
load = lambda p: json.loads((R / p).read_text())
def write(p, t):
    p = R / p; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t)

sections, registry, scans = load('sources/sections.json'), load('sources/repository-registry.json'), load('sources/scan-results.json')
routes = load('skills/sarathi/references/routes.json')
RANK = {'SAFE': 0, 'NOT SCANNED': 1, 'CAUTION': 2, 'DO_NOT_INSTALL': 3}

def status(url):
    m = re.match(r'https://github\.com/([\w.-]+/[\w.-]+)', url)
    return scans.get(m.group(1).lower(), {}).get('result', 'NOT SCANNED') if m else 'NOT SCANNED'

def section_for(url):
    order = sorted(sections, key=lambda k: k == 'ai-agents-and-skills')
    return next((k for k in order if re.search(sections[k]['match'], url, re.I)), 'ai-agents-and-skills')

groups = {k: {} for k in sections}
for r in registry:
    groups[section_for(r['url'])][r['url']] = r['purpose']
skill_section = {s: k for k, v in sections.items() for s in v['skills']}
for skill, entries in routes.items():
    for e in entries:
        groups[skill_section[skill]].setdefault(e['url'], f'Source for the {skill} skill')

RULE = """## Mandatory rules for this section
1. Read the matching skill below first.
2. You must then use at least one repository from this section. It is not optional.
3. Before using a repository, scan the exact folder or file with SkillSpector (see HANDOVER.md). Use it only if SAFE. A SAFE mark below is an old partial result, not permission.
4. Permission rules in START_HERE.md apply before cloning, installing or running.
5. If nothing can be opened or passes the scan, write `REPOSITORIES NOT USED` with the reason, then continue with the local skill.
6. End with a source receipt: repository, file, commit, scan result, what you applied.
"""
index = '# Sections\n\nPick one section, then one skill inside it.\n\n| Section | Skills | Repositories |\n|---|---|---|\n'
for key, sec in sections.items():
    rows = sorted(groups[key].items(), key=lambda x: (RANK.get(status(x[0]), 3), x[0].lower()))
    body = f"# {sec['title']}\n\n{RULE}\n## Skills\n\n" + ''.join(f'- [{s}](../../skills/{s}/SKILL.md)\n' for s in sec['skills'])
    if key == 'video-and-motion':
        body += '\n## Ready templates in this repository\n\n- [Cinematic demo spec](../../skills/motion-graphics/scripts/cinematic-demo.json)\n- [Simple motion spec](../../skills/motion-graphics/scripts/demo.json)\n'
    body += '\n## Repositories, templates and tools\n\n| Repository | Use | Last scan |\n|---|---|---|\n'
    body += ''.join(f"| {u} | {p.replace('|', '/')} | {status(u)} |\n" for u, p in rows)
    write(f'sections/{key}/README.md', body)
    index += f"| [{sec['title']}]({key}/README.md) | {len(sec['skills'])} | {len(rows)} |\n"
write('sections/README.md', index)

for skill, key in skill_section.items():
    p = R / 'skills' / skill / 'SKILL.md'
    text = re.split(r'\n## (?:Required sources|Repositories for this skill)', p.read_text())[0].rstrip()
    entries = sorted(routes.get(skill, []), key=lambda e: RANK.get(status(e['url']), 3))
    text += '\n\n## Repositories for this skill (mandatory)\n'
    text += 'Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.\n'
    text += ''.join(f"- {e['url']} (last scan: {status(e['url'])})\n" for e in entries)
    text += f'\nMore repositories and templates: the "{sections[key]["title"]}" section (sections/{key}/README.md in the Sarathi repository).\n'
    p.write_text(text)

pointer = '# Sources\n\nRepository links are organised by section, next to the skills that use them.\n\n'
write('SOURCES.md', pointer + ''.join(f"- [{v['title']}](sections/{k}/README.md)\n" for k, v in sections.items()))
write('skills/sarathi/references/catalog.md', '# Where the repositories are\n\nEach SKILL.md lists its repositories. Full lists are in the sections folder of the Sarathi repository.\n')
for old in ('docs/guide-repos.md', 'docs/creative-toolkit.md'):
    write(old, '# Moved\n\nThese links are now in [sections](../sections/README.md).\n')
missing = [p.name for p in (R / 'skills').iterdir() if p.name not in skill_section]
if missing: raise SystemExit(f'Skills without a section: {missing}')
print(len(sections), 'sections;', sum(map(len, groups.values())), 'repository entries')
for k in groups: print(k, len(groups[k]), end='; ')
