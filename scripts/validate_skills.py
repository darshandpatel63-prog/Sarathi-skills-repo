import pathlib,re,sys,yaml,ast
root=pathlib.Path(__file__).resolve().parent.parent; errors=[]; warns=[]
for d in sorted((root/'skills').iterdir()):
    f=d/'SKILL.md'
    if not f.is_file(): errors.append(f'{d.name}: no SKILL.md'); continue
    try: m=yaml.safe_load(f.read_text().split('---')[1])
    except Exception as e: errors.append(f'{d.name}: bad frontmatter {e}'); continue
    n=m.get('name',''); desc=m.get('description','')
    if n!=d.name or len(n)>64 or not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',n): errors.append(f'{d.name}: bad name')
    if not desc or len(desc)>1024: errors.append(f'{d.name}: bad description')
    for ref in re.findall(r'\]\(((?:references|scripts|assets)/[^)#]+)\)',f.read_text()):
        if not (d/ref).exists(): errors.append(f'{d.name}: missing {ref}')
    for p in d.rglob('*.py'):
        try: ast.parse(p.read_text())
        except SyntaxError as e: errors.append(f'{p.relative_to(root)}: {e}')
    for p in d.rglob('*'):
        if p.is_file() and p.suffix in ('.md','.py','.sh'):
            for i,l in enumerate(p.read_text(errors='ignore').splitlines(),1):
                if re.search(r'(curl|wget)[^|\n]*\|\s*(ba)?sh|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|AIza[\w-]{30,}',l): warns.append(f'{p.relative_to(root)}:{i} review')
for x in errors: print('ERROR',x)
for x in warns: print('WARN',x)
print(f'{len(errors)} errors, {len(warns)} warnings'); sys.exit(bool(errors))
