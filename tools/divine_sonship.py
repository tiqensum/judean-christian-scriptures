"""Checkpoint 038 source-linked overlay; no acceptance of theological axioms."""
import argparse,csv,hashlib,itertools,json,re,sys
from pathlib import Path
import jcs
import sonship_adversary as sa
import translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/divine-sonship/'
OUT='evidence/divine-sonship.json'
PREVIEW='translation/genesis-divine-sonship-candidate.md'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def g(b,c,a,z):return [f'{b:02}.{c:02}.{v:02}' for v in range(a,z+1)]
def G(*rr):return [v for r in rr for v in g(*r)]
def H(s):return s.split()
# Each entire passage is a context witness; highlighted verse observations in review.
GROUPS=[
('likeness',H('Gen.1.26 Gen.1.27 Gen.5.1 Gen.5.2 Gen.5.3 Exod.4.22 Hos.11.1 2Sam.7.12 2Sam.7.14 Ps.2.7 Ps.89.27')+G((3,3,23,38),(3,1,32,35),(4,1,12,18),(6,8,29,30),(7,15,45,49),(19,1,1,14),(19,2,10,18)),
 'Creation likeness, filial relation, representative Son and conformity. Shared property does not imply identical generation or identity.'),
('completion',G((1,4,1,11),(3,2,40,52),(11,2,5,11),(19,2,10,18),(19,4,14,16),(19,5,5,10),(19,7,26,28),(19,10,10,14),(19,12,1,3),(20,1,12,18),(21,2,21,25)),
 'Actual innocence, testing, learned obedience, completion and exaltation distinct. Hebrews perfection may involve final vocational/efficacy relation, not proof of prior sin.'),
('abiding',H('Gen.4.7 Gen.6.5 Gen.8.21')+G((4,1,12,13),(4,3,1,21),(20,1,12,18),(21,1,22,25),(23,1,1,10),(23,2,1,29),(23,3,1,24),(23,4,1,21),(23,5,1,21)),
 'Retain 3:9 modal force and textual seed/abiding condition; scope and protector referent open; do not substitute habitual gloss or assume all birth only future.'),
('life',H('Gen.2.7 Gen.3.19 Gen.3.22 Gen.3.24 Gen.6.3')+G((3,20,27,40),(6,5,12,21),(6,6,1,23),(6,8,1,39),(7,15,1,58),(9,4,1,7),(10,1,3,14),(15,6,16,16),(16,1,8,12),(22,1,1,11),(23,3,1,3)),
 'Dependent life, death, present adoption and bodily redemption, participation and bestowed life. No modal equivalence of deathlessness and impeccability.'),
('inheritance',H('Gen.12.1 Gen.12.3 Gen.17.7 Gen.17.19 Gen.21.12 Gen.22.17 Gen.22.18 Gen.26.4 Gen.28.14 Gen.49.10 2Sam.7.12 2Sam.7.13 2Sam.7.14 2Sam.7.16 Ps.2.7 Ps.89.27 Ps.89.28')+G((3,1,32,35),(5,2,22,36),(5,13,16,39),(6,1,1,7),(6,4,13,25),(6,9,1,13),(9,3,1,29),(9,4,1,31),(19,5,5,6),(19,11,8,19),(19,11,39,40)),
 'Abraham and David promises converge in Messiah, heirship through promise/faith not just descent, representative singular and collective coexist.'),
('credit',H('Gen.15.6 Gen.18.19 Gen.22.16 Gen.22.18')+G((6,4,1,25),(9,3,1,14),(19,11,8,19),(20,2,14,26)),
 'Righteousness credited before circumcision; offering and faith completion later. Explicit contextual YHWH reckoner preference without changing Hebrew pronouns.'),
('victory',H('Gen.3.15')+G((6,16,17,20),(7,15,20,28),(7,15,54,57),(19,2,14,18),(23,3,5,10),(27,12,7,12),(27,20,1,10)),
 'Representative and corporate victory, no direct unique New Testament quotation fixing each Genesis 3:15 pronoun or root.')]
def finite():
 rules=[
 ('abiding',3,lambda b,s,x:not(b and s and x)),
 ('absolute_birth',2,lambda b,x:not(b and x)),
 ('completion',4,lambda i,t,c,p:not(i and p)),
 ('adoption',4,lambda a,f,r,s:a and f and (not s or r)),
 ('life',4,lambda u,r,m,e:not(u and r and m and e)),
 ('participation',3,lambda p,i,d:p and not(i and d)),
 ('heir',3,lambda h,d,n:not h or not n or d),
 ('credit',4,lambda c,o,r,n:c and o and (not n or r))]
 return {k:{'tested':2**n,'allowed':[list(x) for x in itertools.product((False,True),repeat=n) if f(*x)]} for k,n,f in rules}
def generate():
 reg=jcs.read(D+'registry.json');assert sha(D+'greek-selected.txt')==reg['projection_sha256']
 greek=dict(line.split(' ',1) for line in (ROOT/(D+'greek-selected.txt')).read_text().splitlines());assert len(greek)==reg['selected']==1186
 prefixes={'adoption':r'^υιοθεσ','immortality':r'^αθανασ','incorruption':r'^αφθαρ','perfect':r'^(τελειο|τετελει|ετελει|τελειω|τελειου|τελειωθ)'}
 hits={}
 for r,t in greek.items():
  words=re.findall(r'[^\W\d_]+',sa.normalized(t));h={k:[v for v in words if re.match(p,v)] for k,p in prefixes.items()};h={k:v for k,v in h.items() if v}
  if h:hits[r]=h
 assert hits==reg['surface_prefix_hits']
 requested={ref for r in reg['ranges'] for ref in g(*r)}
 assert requested-set(greek)==set(reg['requested_range_absences'])
 assert set(greek)==(requested-set(reg['requested_range_absences']))|set(hits)
 prior=jcs.read(sa.OUT);assert prior==sa.generate()
 _,w,_,oldg=sa.read_sources();overlap=sorted(set(greek)&set(oldg));assert all(greek[k]==oldg[k] for k in overlap)
 corpus=jcs.corpus();sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 ws={};groups=[];used=set()
 for k,rr,desc in GROUPS:
  rset=list(dict.fromkeys(rr))
  for r in list(rset):
   if r.startswith('Gen.'):
    q=corpus[r];text=' '.join(t['display'] for t in q['tokens'])
    ws[r]={'edition':'OSHB WLC Genesis','source':'sources/oshb/Gen.xml','token_ids':[t['id'] for t in q['tokens']],'text_sha256':jcs.digest(text)}
    native=tc.native(r);s='Swete:01-gen.tsv.'+native;ws[s]={'edition':'Swete','source':tc.SW,'text_sha256':jcs.digest(sw[native])};rset.append(s)
   elif r in greek:ws[r]={'edition':'Nestle 1904','source':D+'greek-selected.txt','text_sha256':jcs.digest(greek[r])}
   else:
    assert r in w,(k,r)
    q=w[r];ws[r]={**{a:b for a,b in q.items() if a!='text'},'text_sha256':jcs.digest(q['text'])}
  rset=list(dict.fromkeys(rset));used.update(rset);groups.append({'id':k,'references':rset,'observation':desc})
 ptext=(ROOT/sa.PREVIEW).read_text();before={};ch=None
 for line in ptext.splitlines():
  m=re.fullmatch(r'## Genesis (\d+)',line)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶]*)\*\* (.*)$',line)
  if m:before[f'Gen.{ch}.{m[1]}']=m[3]
 assert len(before)==len(prior['candidate_hashes'])==1533
 assert all(jcs.digest(v)==prior['candidate_hashes'][r] for r,v in before.items())
 gd={g['id']:g for g in groups};dec=[]
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];names=x['group'].split();assert r in before and x['status'] in ('P','O') and any(r in gd[k]['references'] for k in names);assert r not in {q['reference'] for q in dec}
  dec.append({'reference':r,'wording':'context_preferred' if x['status']=='P' else 'bounded_open','groups':names,'before_sha256':jcs.digest(before[r]),'after_sha256':jcs.digest(before[r]),'candidate':before[r],'basis':x['basis'],'alternative':x['alternative'],'reopen':x['reopen'],'release':'BLOCKED'})
 assert len(dec)==27
 for r,t in greek.items():
  if r not in ws:ws[r]={'edition':'Nestle 1904','source':D+'greek-selected.txt','text_sha256':jcs.digest(t)}
 return {'schema_version':1,'scope':'Source-linked provisional reconciliation; selected edition references, not independent manuscripts. No human approval or new wording changes.','pins':{'prior_037_sha256':sha(sa.OUT),'prior_preview_sha256':sha(sa.PREVIEW),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'greek_source_verse_rows_scanned':reg['scanned'],'greek_selected_rows':len(greek),'surface_prefix_hit_rows':len(hits),'exact_overlap_with_037_greek':len(overlap),'diagnostic_witnesses':len(used),'additional_context_or_inventory_rows':len(set(greek)-used),'groups':len(groups),'reviewed_genesis_verses':len(dec),'context_preferred':sum(q['wording']=='context_preferred' for q in dec),'bounded_open':sum(q['wording']=='bounded_open' for q in dec),'revisions':0,'release_blocked':1533},'groups':groups,'witnesses':ws,'prefix_inventory':hits,'decisions':dec,'conditional_models':finite(),'candidate_hashes':prior['candidate_hashes'],'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference'] for x in d['decisions']};out=[];ch=None
 for l in (ROOT/sa.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 037:'):l='**Checkpoint 038: divine sonship, perfection and inheritance overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' ◇ marks this pass; unchanged wording, updated context constraints.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶]*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';assert jcs.digest(m[3])==d['candidate_hashes'][r]
   if r in dec:l=f'**{m[1]}{m[2]}◇** {m[3]}'
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))
