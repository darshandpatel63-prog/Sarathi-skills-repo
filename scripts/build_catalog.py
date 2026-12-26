import pathlib,json,yaml
root=pathlib.Path(__file__).resolve().parent.parent; items=[]
for f in sorted((root/'skills').glob('*/SKILL.md')):
    m=yaml.safe_load(f.read_text().split('---')[1])
    cat=(m.get('metadata') or {}).get('category')
    if not cat: cat='router-and-bundled'
    items.append({'id':m['name'],'category':cat,'description':m['description'],'path':f.relative_to(root).as_posix(),'status':'structure-validated, behavior not tested'})
(root/'SKILL_INDEX.json').write_text(json.dumps(items,indent=1))
out=f'# Catalog ({len(items)} skills)\n\nExternal sources: [SOURCES.md](SOURCES.md)\n'
for c in sorted({i['category'] for i in items}):
    out+=f'\n## {c}\n\n'+''.join(f"- [{i['id']}]({i['path']}): {i['description'][:220]}\n" for i in items if i['category']==c)
(root/'CATALOG.md').write_text(out); print(len(items),'skills')
