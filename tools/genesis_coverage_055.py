"""Genesis 1–50 candidate/semantic overlay coverage audit — checkpoint 055."""
import argparse, json, hashlib, re
from collections import Counter
from pathlib import Path
import inheritance_blessing_return as v
ROOT=v.ROOT
OUT='evidence/genesis-coverage-055.json'
CHAIN=['genesis-translation-closure','sonship-adversary','divine-sonship','creation-agency','seed-spirit-faith','cain-abel','noah-covenant','babel-nations','abraham-inheritance-priesthood','hagar-agency-election','visitation-justice-judgment','covenant-protection-sacrifice','land-selection-birthright','covenant-election-bethel','household-providence-covenant','wrestling-reconciliation-justice','bethel-succession-joseph','tamar-integrity-interpretation','wisdom-stewardship-testing','surety-reconciliation-migration','inheritance-blessing-return']
# Order of early overlays uses the pinned predecessor relationship.
CHAIN[1:5]=['sonship-adversary','divine-sonship','seed-spirit-faith','creation-agency']
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def read(p):return json.loads((ROOT/p).read_text())
def generate():
 base={}
 for ch in range(1,51):
  p=f'evidence/genesis-{ch:02}-ledger.json'
  for r in read(p)['records']:
   k=r['verse'];assert k not in base and v.jcs.digest(r['candidate'])==r['candidate_sha256'];base[k]=r['candidate_sha256']
 assert len(base)==1533
 corpus=v.jcs.corpus();assert set(corpus)==set(base)
 ds={n:read(f'evidence/{n}.json') for n in CHAIN}
 # Use explicit prior digest to determine chain, rather than infer order by filename.
 pins={n:sha(f'evidence/{n}.json') for n in ds}
 links={}
 for n,d in ds.items():
  p=[x for k,x in d.get('pins',{}).items() if re.fullmatch(r'prior_\d+_sha256',k)]
  if p:
   assert len(p)==1
   matches=[k for k,s in pins.items() if s==p[0]]
   assert len(matches)==1,(n,p,matches)
   links[n]=matches[0]
 # Some early ledgers have no 'pins' but underlying decisions are still verified and catalogued.
 counts=Counter();opens={};sources={};by={}
 for n,d in ds.items():
  if 'candidate_hashes' in d: assert set(d['candidate_hashes'])==set(base)
  seen=set()
  for x in d['decisions']:
   r=x['reference'];assert r in base and r not in seen;(seen.add(r))
   status=x.get('status') or x.get('wording') or x.get('agency_wording') or x.get('disposition')
   assert isinstance(status,str),(n,r,x.keys())
   open_=status=='O' or 'bounded_open' in status
   counts[r]+=1
   by.setdefault(r,[]).append(n)
   if open_:opens.setdefault(r,[]).append(n)
  sources[n]={'path':f'evidence/{n}.json','sha256':pins[n],'decisions':len(seen),'open_rows':sum(n in ns for ns in opens.values())}
 last=ds['inheritance-blessing-return'];assert last==v.generate()
 assert (ROOT/v.PREVIEW).read_text()==v.render(last)
 changed=sum(base[k]!=last['candidate_hashes'][k] for k in base)
 chapters=[]
 for ch in range(1,51):
  rr=[k for k in base if k.startswith(f'Gen.{ch}.')]
  missing=[k for k in rr if k not in counts]
  chapters.append({'chapter':ch,'draft_verses':len(rr),'distinct_verse_decisions':len(rr)-len(missing),'no_explicit_overlay_decision':missing,'with_any_open_decision':sum(k in opens for k in rr)})
 return {'schema_version':1,'checkpoint':55,'scope':'Candidate coverage across all 50 chapters and explicit verse-level decisions in the 21 listed semantic/translation overlays. An open row in any overlay is retained as review history; it is not asserted still unresolved after subsequent review. Primary chapter ledgers are distinct from overlays.','draft_verses':len(base),'chapters':chapters,'candidate_changed_from_base':changed,'overlay_decision_rows':sum(counts.values()),'distinct_verse_decisions':len(counts),'verses_without_explicit_overlay_decision':len(base)-len(counts),'distinct_verses_with_any_open_decision':len(opens),'open_decision_rows':sum(map(len,opens.values())),'source_ledgers':sources,'pinned_predecessors':links,'latest_candidate_sha256':sha(v.PREVIEW),'latest_ledger_sha256':sha(v.OUT),'human_approved':0,'release':'BLOCKED'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();d=generate()
 if args.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
 else:assert read(OUT)==d
 print(json.dumps({k:x for k,x in d.items() if k not in ('chapters','source_ledgers','pinned_predecessors','scope')},indent=2))
 print('CHAPTER_GAPS',[(x['chapter'],len(x['no_explicit_overlay_decision'])) for x in d['chapters'] if x['no_explicit_overlay_decision']])
