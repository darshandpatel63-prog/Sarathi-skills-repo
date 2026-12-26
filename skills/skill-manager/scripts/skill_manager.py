#!/usr/bin/env python3
"""Manage Agent Skills folders. Changes happen only with --yes."""
import argparse, datetime, difflib, hashlib, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

NAME = re.compile(r'[a-z0-9]+(-[a-z0-9]+)*')
RISK = {'pipes download to shell': r'(curl|wget)[^|\n]*\|\s*(ba|z)?sh', 'recursive delete': r'rm\s+-rf|rmtree\(',
        'reads environment': r'os\.environ|process\.env', 'network': r'requests\.|urllib|fetch\(|curl |wget ',
        'runs commands': r'subprocess|os\.system|child_process', 'possible secret': r'sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}'}

def meta(d):
    text = (d / 'SKILL.md').read_text(errors='replace')
    block = re.match(r'---\n(.*?)\n---', text, re.S)
    out = {}
    for line in (block.group(1).splitlines() if block else []):
        m = re.match(r'(name|description|license):\s*(.*)', line)
        if m: out[m.group(1)] = m.group(2).strip().strip('"\'')
    return out

def problems(d):
    if not (d / 'SKILL.md').is_file(): return ['SKILL.md missing']
    m, out = meta(d), []
    n = m.get('name', '')
    if not NAME.fullmatch(n) or len(n) > 64: out.append('invalid name')
    if not m.get('description'): out.append('missing description')
    if any(p.is_symlink() for p in d.rglob('*')): out.append('contains symlink')
    return out

def scan(d):
    found = []
    for p in d.rglob('*'):
        if p.is_file() and not p.is_symlink():
            t = p.read_text(errors='ignore')
            found += [f'{p.relative_to(d)}: {k}' for k, rx in RISK.items() if re.search(rx, t)]
    return sorted(found)

def digest(d):
    h = hashlib.sha256()
    for p in sorted(d.rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts:
            h.update(p.relative_to(d).as_posix().encode()); h.update(p.read_bytes())
    return h.hexdigest()

class Store:
    def __init__(self, root):
        self.dir = Path(root).resolve(); base = self.dir.parent
        self.file, self.log = base / 'skills-installed.json', base / 'SKILL_CHANGELOG.md'
        self.backup, self.off = base / 'skills-backup', base / 'skills-disabled'
    def load(self):
        return json.loads(self.file.read_text()) if self.file.exists() else {}
    def save(self, data, note):
        self.file.parent.mkdir(parents=True, exist_ok=True)
        self.file.write_text(json.dumps(data, indent=2))
        with self.log.open('a') as f: f.write(f'- {now()} {note}\n')
    def path(self, name):
        if not NAME.fullmatch(name): sys.exit('Invalid skill name')
        return self.dir / name
    def keep(self, name):
        dst = self.backup / name / datetime.datetime.now().strftime('%Y%m%d%H%M%S%f')
        shutil.copytree(self.path(name), dst)

def now(): return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')

def fetch(source, sub, ref, tmp):
    commit = None
    if re.match(r'(https://|git@)', source):
        repo = Path(tmp) / 'repo'
        subprocess.run(['git', 'clone', '-q', '--', source, str(repo)], check=True)
        if ref:
            if ref.startswith('-'): sys.exit('Invalid ref')
            subprocess.run(['git', '-C', str(repo), 'checkout', '-q', ref], check=True)
        commit = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'], text=True).strip()
    else:
        repo = Path(source).resolve()
    d = (repo / sub).resolve()
    if d != repo.resolve() and repo.resolve() not in d.parents: sys.exit('Path escapes the source')
    return d, commit

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dir', default='.claude/skills', help='skills folder to manage')
    sp = ap.add_subparsers(dest='cmd', required=True)
    for c in ('list', 'duplicates', 'validate', 'inventory', 'report'): sp.add_parser(c)
    sp.add_parser('search').add_argument('query')
    for c in ('inspect', 'install'):
        p = sp.add_parser(c); p.add_argument('source'); p.add_argument('--path', default='.'); p.add_argument('--ref')
        if c == 'install': p.add_argument('--yes', action='store_true')
    for c in ('compare', 'update', 'disable', 'enable', 'remove', 'rollback'):
        p = sp.add_parser(c); p.add_argument('name'); p.add_argument('--yes', action='store_true')
        if c in ('compare', 'update'): p.add_argument('--ref')
    a = ap.parse_args(argv); s = Store(a.dir); data = s.load()
    skills = sorted(d for d in s.dir.glob('*') if (d / 'SKILL.md').is_file()) if s.dir.exists() else []

    if a.cmd == 'list':
        for d in skills: print(d.name, '-', meta(d).get('description', '')[:90])
    elif a.cmd == 'search':
        here = Path(__file__).resolve().parents[3]
        for f in ('CATALOG.md', 'SOURCES.md'):
            if (here / f).exists():
                lines = (here / f).read_text().splitlines()
                for i, line in enumerate(lines):
                    if a.query.lower() in line.lower():
                        prev = lines[i - 1] if line.startswith('  ') else ''
                        print(f'{f}: {prev.strip()} {line.strip()}')
    elif a.cmd == 'duplicates':
        seen = {}
        for d in skills:
            for key in (meta(d).get('name'), meta(d).get('description')): seen.setdefault(key, set()).add(d.name)
        hits = {tuple(sorted(v)) for v in seen.values() if len(v) > 1}
        print('\n'.join(map(', '.join, hits)) or 'No exact duplicate names or descriptions. Conflicting instructions need manual review.')
    elif a.cmd == 'validate':
        bad = {d.name: problems(d) for d in s.dir.glob('*') if d.is_dir() and problems(d)}
        print(json.dumps(bad, indent=2) if bad else 'All skills valid'); return bool(bad)
    elif a.cmd in ('inventory', 'report'):
        rows = [{'name': d.name, 'sha256': digest(d), **{k: data.get(d.name, {}).get(k) for k in ('source', 'commit', 'installed')},
                 'license': meta(d).get('license'), 'findings': scan(d) if a.cmd == 'report' else None} for d in skills]
        print(json.dumps(rows, indent=2))
    elif a.cmd in ('inspect', 'install'):
        with tempfile.TemporaryDirectory() as tmp:
            src, commit = fetch(a.source, a.path, a.ref, tmp)
            bad = problems(src)
            if bad: sys.exit('Rejected: ' + ', '.join(bad))
            m = meta(src); name = m['name']; dst = s.path(name)
            files = [p.relative_to(src).as_posix() for p in src.rglob('*') if p.is_file() and '.git' not in p.parts]
            lic = m.get('license') or next((f for f in files if f.upper().startswith(('LICENSE', 'NOTICE'))), 'NOT FOUND, check the source repository')
            print(json.dumps({'name': name, 'commit': commit, 'license': lic, 'files': files, 'findings': scan(src),
                              'dependency_files': [f for f in files if Path(f).name in ('requirements.txt', 'package.json', 'pyproject.toml')]}, indent=2))
            if a.cmd == 'install':
                if dst.exists(): sys.exit('Already installed; use update')
                if not a.yes: print('Dry run. Review the files, then repeat with --yes.'); return 2
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns('.git', '__pycache__'))
                data[name] = {'source': a.source, 'path': a.path, 'commit': commit, 'installed': now()}
                s.save(data, f'install {name} {commit or ""}')
    elif a.cmd in ('compare', 'update'):
        rec = data.get(a.name) or sys.exit('No source record for this skill')
        with tempfile.TemporaryDirectory() as tmp:
            src, commit = fetch(rec['source'], rec['path'], a.ref, tmp); cur = s.path(a.name)
            names = {p.relative_to(r).as_posix() for r in (cur, src) for p in r.rglob('*') if p.is_file() and '.git' not in p.parts}
            changed = False
            for n in sorted(names):
                x, y = [(r / n).read_text(errors='replace').splitlines() if (r / n).is_file() else [] for r in (cur, src)]
                d = list(difflib.unified_diff(x, y, 'local/' + n, 'upstream/' + n, lineterm=''))
                if d: changed = True; print('\n'.join(d))
            if not changed: print('No differences')
            elif a.cmd == 'update':
                if problems(src): sys.exit('Upstream skill is invalid')
                if not a.yes: print('Dry run. Local edits will be replaced (a backup is kept). Repeat with --yes.'); return 2
                s.keep(a.name); shutil.rmtree(cur)
                shutil.copytree(src, cur, ignore=shutil.ignore_patterns('.git', '__pycache__'))
                rec.update(commit=commit, installed=now()); s.save(data, f'update {a.name} {commit or ""}')
    else:
        cur, off = s.path(a.name), s.off / a.name
        if not a.yes: print(f'Dry run: {a.cmd} {a.name}. Repeat with --yes.'); return 2
        if a.cmd == 'disable': s.off.mkdir(exist_ok=True); shutil.move(str(cur), str(off))
        elif a.cmd == 'enable': shutil.move(str(off), str(cur))
        elif a.cmd == 'remove': s.keep(a.name); shutil.rmtree(cur)
        else:
            saved = sorted((s.backup / a.name).glob('*')) or sys.exit('No backup')
            if cur.exists(): shutil.rmtree(cur)
            shutil.copytree(saved[-1], cur); shutil.rmtree(saved[-1])
        s.save(data, f'{a.cmd} {a.name}')

if __name__ == '__main__':
    sys.exit(main())
