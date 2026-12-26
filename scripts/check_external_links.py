import json,os,pathlib,subprocess,sys
root=pathlib.Path(__file__).resolve().parent.parent; bad=[]; skip=0
for r in json.loads((root/'sources/repository-registry.json').read_text()):
    u=r['url']
    if not u.startswith('https://github.com/') or '/tree/' in u: skip+=1; continue
    if subprocess.run(['git','ls-remote',u,'HEAD'],capture_output=True,env={**os.environ,'GIT_TERMINAL_PROMPT':'0'},timeout=30).returncode: bad.append(u)
print('\n'.join(bad)); print(f'{len(bad)} unreachable, {skip} not checked'); sys.exit(bool(bad))
