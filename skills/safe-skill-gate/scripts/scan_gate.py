#!/usr/bin/env python3
"""Scan a skill with NVIDIA SkillSpector. Exit 0 only if the result is SAFE.
usage: scan_gate.py PATH_OR_GIT_URL"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

def verdict(report):
    risk = report.get('risk_assessment', {})
    ok = risk.get('recommendation') == 'SAFE' and report.get('execution_successful') is True
    return ok, risk

def main(target):
    tool = shutil.which('skillspector')
    if not tool:
        print('BLOCKED: SkillSpector is not installed. See skills/safe-skill-gate/SKILL.md'); return 2
    if target.startswith('-'):
        print('BLOCKED: invalid target'); return 2
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / 'report.json'
        try:
            subprocess.run([tool, 'scan', target, '--no-llm', '--format', 'json', '--output', str(out)], capture_output=True, timeout=600)
            ok, risk = verdict(json.loads(out.read_text()))
        except (OSError, ValueError, subprocess.TimeoutExpired) as e:
            print('BLOCKED: scan did not complete:', type(e).__name__); return 2
        print(('PASS' if ok else 'BLOCKED'), json.dumps(risk))
        for i in json.loads(out.read_text()).get('issues', [])[:15]:
            print(json.dumps(i)[:300])
        return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else print(__doc__) or 2)
