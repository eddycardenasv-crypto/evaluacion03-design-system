import json
from pathlib import Path
d=json.loads((Path(__file__).parent/'tokens/tokens.json').read_text(encoding='utf8'))
def walk(n,p=''):
    if '$value' in n: yield p,n
    else:
        for k,v in n.items():
            if not k.startswith('$') and isinstance(v,dict): yield from walk(v,p+'.'+k if p else k)
items=dict(walk(d))
def resolve(p,seen=()):
    assert p not in seen
    t=items[p];v=t['$value'];typ=t['$type']
    if isinstance(v,str) and v.startswith('{') and v.endswith('}'):
        target=v[1:-1];assert items[target]['$type']==typ;return resolve(target,seen+(p,))
    if typ=='color': assert v['colorSpace']=='srgb' and len(v['components'])==3 and all(0<=c<=1 for c in v['components'])
    elif typ=='dimension': assert isinstance(v['value'],(int,float)) and v['unit']=='px'
    else: raise ValueError(typ)
    return v
for p,t in items.items():
    if p.startswith('Tokens.'): assert isinstance(t['$value'],str) and t['$value'].startswith('{Primitives.')
    resolve(p)
print(f'{len(items)} tokens, {sum(p.startswith("Tokens.") for p in items)} alias: validación local correcta')
