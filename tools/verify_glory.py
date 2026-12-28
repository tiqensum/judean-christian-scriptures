from itertools import product
from pathlib import Path
import json,sys
B=list(product([False,True],repeat=5)); T=list(product([False,True],repeat=4))
rows=[]
for p,u,s,n,j in B:
    def allowed(m,d,a,c):
        return not ((p and not m) or (u and m and d) or (s and a and not d) or (n and m and c) or (j and a and not c))
    flags=[allowed(*t) for t in T]; assert any(flags)
    closed=all(not t[2] for t,f in zip(T,flags) if f)
    assert closed==(p and ((u and s) or (n and j)))
    rows.append(dict(bridges=[p,u,s,n,j],mask=sum(int(f)<<(15-i) for i,f in enumerate(flags)),count=sum(flags),excludes_sin=closed))
data=dict(id='SCRIPTURE-GLORY-006',bridge_order=['permanent_residence','resident_purity','sin_implies_impurity','no_curse_in_order','sin_implies_curse'],trial_order=['resident','impure','sin','cursed'],combinations=len(B)*len(T),compatible=sum(r['count'] for r in rows),closing_bundles=sum(r['excludes_sin'] for r in rows),rows=rows)
path=Path(__file__).with_name('glory_certificate.json')
if not path.exists() and '--write' not in sys.argv:path=Path(__file__).resolve().parent.parent/'evidence/glory-certificate-v0.1.json'
if '--write' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
else:assert data==json.loads(path.read_text())
print('PASS',data['combinations'],data['compatible'],data['closing_bundles'])
print([r['mask'] for r in rows]);print([r['count'] for r in rows])
