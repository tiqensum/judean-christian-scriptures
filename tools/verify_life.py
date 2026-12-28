from itertools import product
from pathlib import Path
import json,sys
B=list(product([False,True],repeat=5))
M=list(product([False,True],repeat=4))
rows=[]
for p,a,u,j,d in B:
 def admits(s,ab,q,x):
  if q and not s:return False
  if p and not ab:return False
  if a and ab and s:return False
  if u and s and not q:return False
  if j and q and not x:return False
  if d and x:return False
  return True
 valid=[admits(*m) for m in M]
 assert any(valid)
 ex=all(not m[0] for m,v in zip(M,valid) if v)
 assert ex==((p and a) or (u and j and d))
 rows.append(dict(bridges=[p,a,u,j,d],mask=sum(int(v)<<(15-i) for i,v in enumerate(valid)),count=sum(valid),sin_excluded=ex))
packet=dict(id="SCRIPTURE-LIFE-004",bridge_order=["permanent_abiding","abiding_excludes_individual_sin","completed_sin_unremitted","unremitted_sin_executed_death","completed_deathless"],model_order=["sin","abiding","unremitted","dies"],model_combinations=512,compatible=sum(r["count"] for r in rows),excluding_bridges=sum(r["sin_excluded"] for r in rows),rows=rows)
path=Path(__file__).with_name("life_bridge_certificate.json")
if not path.exists() and "--write" not in sys.argv:
 path=Path(__file__).resolve().parent.parent/"evidence/life-bridge-certificate-v0.1.json"
if "--write" in sys.argv:path.write_text(json.dumps(packet,indent=2)+"\n")
else:assert packet==json.loads(path.read_text())
print("PASS",len(B),len(M),packet["compatible"],packet["excluding_bridges"],"masks",[r["mask"] for r in rows])
