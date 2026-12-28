from itertools import product
from pathlib import Path
import json,sys
B=list(product([False,True],repeat=5))
M=list(product([False,True],repeat=4))
rows=[]
for c,f,m,d,r in B:
 def valid(e,x,n,k):
  return not ((c and not e) or (f and e and not x) or (f and x and not n)
   or (m and not k) or (d and k and not n) or (r and n and not x))
 v=[valid(*i) for i in M];assert any(v)
 closed=all(i[1] for i,a in zip(M,v) if a)
 assert closed==((c and f) or (m and d and r))
 rows.append(dict(bridges=[c,f,m,d,r],mask=sum(int(a)<<(15-i) for i,a in enumerate(v)),count=sum(v),event_completed=closed))
packet=dict(id='SCRIPTURE-HEAVEN-005',bridge_order=['created_completed','forward_permanence','same_member_at_comparison','present_members_completed','no_postevent_acquisition'],model_order=['creation_complete','event_complete','comparison_complete','comparison_member'],model_combinations=512,compatible=sum(r['count'] for r in rows),closing_bundles=sum(r['event_completed'] for r in rows),rows=rows)
path=Path(__file__).with_name('heaven_certificate.json')
if not path.exists() and '--write' not in sys.argv:path=Path(__file__).resolve().parent.parent/'evidence/heaven-certificate-v0.1.json'
if '--write' in sys.argv:path.write_text(json.dumps(packet,indent=2)+'\n')
else:assert packet==json.loads(path.read_text())
print('PASS',len(B),len(M),packet['compatible'],packet['closing_bundles'],[r['mask'] for r in rows],[r['count'] for r in rows])
