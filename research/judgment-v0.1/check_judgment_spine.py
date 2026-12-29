import json,hashlib,re
from pathlib import Path
here=Path(__file__).resolve().parent;root=here.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
spine=json.loads((here/'judgment_spine_extension.json').read_text())
pfiles=['Correspondence/spine.json','LifeStructure/life_spine_extension.json','HeavenlyContinuity/heaven_spine_extension.json','GloryStructure/glory_spine_extension.json','SanctuaryStructure/sanctuary_spine_extension.json','CovenantStructure/covenant_spine_extension.json','RegencyStructure/regency_spine_extension.json']
assert sha(root/pfiles[-1])==spine['parent_sha256']
parents=[json.loads((root/p).read_text()) for p in pfiles]
ids={n['id'] for p in parents for n in p['nodes']}
for n in spine['nodes']:
 assert n['id'] not in ids and set(n['dependencies'])<=ids
 ids.add(n['id'])
edges=sum(len(n.get('dependencies',n.get('depends_on',[]))) for p in parents+[spine] for n in p['nodes'])
assert len(ids)==93
co=json.loads((here/'judgment_correspondence.json').read_text())
cp=here/'judgment_certificate.json'
assert sha(cp)==co['certificate_sha256']
c=json.loads(cp.read_text())
for p,k,n,side in [('ScriptureLean/Studies/JudgmentClosure.lean','lean_sha256','theorem','lean'),('theories/Judgment_Closure.thy','hol_sha256','lemma','hol')]:
 if (root/p).exists():
  assert sha(root/p)==co[k]
  s=(root/p).read_text()
  names=re.findall(r'^'+n+r' (\w+)',s,re.M)
  assert names==[m[side].split('.')[-1] for m in co['matched']]
  for name,expected in c['vectors'].items():
   m=re.search(r'\b'+re.escape(name)+r'Rows\s*(?:: List Nat :=|=)\s*\[([^\]]*)\]',s)
   assert m, (side,name)
   got=[int(t.strip()) for t in m.group(1).split(',') if t.strip()]
   assert got==expected,(side,name,got,expected)
assert len(co['matched'])==38
print('PASS research spine and all source-to-proof vectors;',len(ids),'nodes;',edges,'edges;',len(co['matched']),'matched obligations')
