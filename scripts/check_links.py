import pathlib,re,sys
root=pathlib.Path(__file__).resolve().parent.parent; bad=[]
for f in root.rglob('*.md'):
    for u in re.findall(r'\]\(([^)#\s]+)\)',f.read_text(errors='ignore')):
        if '://' not in u and not u.startswith('mailto:') and not (f.parent/u).exists(): bad.append(f'{f.relative_to(root)} -> {u}')
print('\n'.join(bad)); print(len(bad),'broken internal links'); sys.exit(bool(bad))
