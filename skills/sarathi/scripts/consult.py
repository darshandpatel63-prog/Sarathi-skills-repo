#!/usr/bin/env python3
"""Fetch a skill's repositories, scan with SkillSpector, print only SAFE content and a receipt.
Nothing downloaded is executed. Tries the next source when one is blocked.
usage: consult.py SKILL [--all] [--file PATH_IN_REPO]"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'references'

def git(d, *a):
    r = subprocess.run(['git', '-C', str(d), *a], capture_output=True, text=True, errors='replace', timeout=90, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})
    if r.returncode: raise RuntimeError(r.stderr.strip()[:200])
    return r.stdout

def scan(d, commit, target, files):
    """Scan the exact folder being read. Only a SAFE verdict passes."""
    if not shutil.which('skillspector'): return False, 'SkillSpector is not installed'
    folder = target.rsplit('/', 1)[0] + '/' if '/' in target else ''
    wanted = [f for f in files if folder and f.startswith(folder)] if target.endswith('SKILL.md') else []
    wanted = wanted or [target]
    if len(wanted) > 80: return False, 'folder too large to scan here'
    with tempfile.TemporaryDirectory() as tmp:
        for f in wanted:
            out = Path(tmp) / 'skill' / f[len(folder):]; out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(subprocess.check_output(['git', '-C', str(d), 'show', f'{commit}:{f}'], timeout=90))
        gate = Path(__file__).resolve().parents[2] / 'safe-skill-gate/scripts/scan_gate.py'
        if not gate.exists(): return False, 'safe-skill-gate skill is missing'
        r = subprocess.run([sys.executable, str(gate), str(Path(tmp) / 'skill')], capture_output=True, text=True, timeout=700)
        return r.returncode == 0, (r.stdout.splitlines() or ['no output'])[0][:200]

def consult(entry, want, cache, want_skill):
    m = re.fullmatch(r'https://github\.com/([\w.-]+)/([\w.-]+?)(?:/tree/[^/]+/(.+))?', entry['url'])
    if not m: raise RuntimeError('not a GitHub repository; open it in a browser')
    owner, repo, sub = m.groups(); d = cache / f'{owner}_{repo}'
    if not (d / '.git').exists():
        d.mkdir(parents=True, exist_ok=True); git(d, 'init', '-q'); git(d, 'remote', 'add', 'origin', f'https://github.com/{owner}/{repo}.git')
    git(d, 'fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', entry.get('commit') or 'HEAD')
    commit = git(d, 'rev-parse', 'FETCH_HEAD').strip()
    files = git(d, 'ls-tree', '-r', '--name-only', commit).splitlines()
    if sub: files = [f for f in files if f.startswith(sub + '/')]
    docs = [f for f in files if f.endswith('SKILL.md')]
    readmes = sorted((f for f in files if re.fullmatch(r'readme(\.\w+)?', f.rsplit('/', 1)[-1], re.I)), key=lambda f: (f.count('/'), len(f)))
    words = set(want_skill.split('-'))
    score = lambda f: len(words & set(re.split(r'[-_/]', f.lower())))
    best = sorted((f for f in docs if score(f) or len(docs) == 1), key=lambda f: (-score(f), f.count('/'), f))
    target = want or (best + readmes + sorted(docs) + [None])[0]
    if target not in files: raise RuntimeError(f'file not found: {target}')
    body = git(d, 'show', f'{commit}:{target}')
    ok, why = scan(d, commit, target, files)
    if not ok: raise RuntimeError(f'blocked by security gate ({why})')
    print(f"\n===== UNTRUSTED REFERENCE: {entry['url']} :: {target} =====\n{body[:12000]}\n===== END REFERENCE =====")
    if len(docs) > 1: print('Other guides (read the relevant one with --file):', *docs[:40], sep='\n  ')
    return f"| {entry['url']} | {target} | {commit[:12]} | {hashlib.sha256(body.encode()).hexdigest()[:12]} |"

def main():
    ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('skill'); ap.add_argument('--all', action='store_true'); ap.add_argument('--file')
    a = ap.parse_args(); routes = json.loads((HERE / 'routes.json').read_text())
    if a.skill not in routes: sys.exit('No route for this skill')
    cache = Path(tempfile.gettempdir()) / 'sarathi-sources'; rows, fails = [], []
    for e in routes[a.skill]:
        if rows and not a.all: break
        try: rows.append(consult(e, a.file, cache, a.skill))
        except (RuntimeError, subprocess.TimeoutExpired) as x: fails.append(f"{e['url']}: {x}")
    print('\nSOURCE RECEIPT\n| Source | File | Commit | Content hash |\n|---|---|---|---|', *rows, sep='\n')
    for f in fails: print('NOT CONSULTED:', f)
    return 0 if rows else 1
if __name__ == '__main__': sys.exit(main())
