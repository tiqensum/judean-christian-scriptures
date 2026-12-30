"""Checkpoint 044 — Hagar, divine messenger agency and covenant election."""
import argparse,csv,hashlib,json,re,xml.etree.ElementTree as E
from pathlib import Path
import jcs,abraham_inheritance_priesthood as ca,translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/hagar-agency-election/'
OUT='evidence/hagar-agency-election.json'
PREVIEW='translation/genesis-hagar-agency-election-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def H(s):return s.split()
def G(*rr):return [f'{b:02}.{c:02}.{v:02}' for b,c,a,z in rr for v in range(a,z+1)]
def R(b,c,a,z):return [f'{b}.{c}.{v}' for v in range(a,z+1)]
GROUPS=[
 ('hagar',R('Gen',16,1,16)+R('Gen',21,1,21)+H('Gen.3.17 Gen.11.30 Gen.17.18 Gen.17.19 Gen.17.20 Gen.17.21 Gen.25.18 Gen.30.1 Gen.30.2 Gen.30.3 Job.39.5 Job.39.6 Job.39.7 Job.39.8 Hos.8.9 Jer.2.24 Exod.2.23 Exod.2.24 Exod.2.25 Exod.3.7 Exod.3.8 Exod.3.9 Deut.24.14 Deut.24.15 Deut.24.17 Deut.24.18')+G((9,4,21,31))),
 ('agency',H('Gen.16.7 Gen.16.8 Gen.16.9 Gen.16.10 Gen.16.11 Gen.16.13 Gen.16.14 Gen.17.22 Gen.21.17 Gen.21.18 Gen.21.19 Gen.21.20 Gen.22.11 Gen.22.12 Gen.22.15 Gen.22.16 Gen.22.17 Gen.31.11 Gen.31.13 Gen.32.1 Gen.32.2 Gen.32.4 Gen.32.7 Gen.32.31')+R('Exod',3,1,12)+R('Exod',23,20,23)+R('Exod',33,1,3)+R('Exod',33,11,23)+R('Num',12,6,8)+R('Deut',4,12,16)+R('Judg',6,11,24)+R('Judg',13,3,23)+R('1Kgs',13,15,18)+H('Hag.1.13 Mal.2.7 Hos.12.4 Hos.12.5 Ps.103.20 Ps.103.21')+G((1,10,40,42),(4,1,14,18),(4,5,19,24),(4,12,44,50),(4,13,20,20),(4,14,7,11),(5,7,30,38),(19,1,1,14))),
 ('election',R('Gen',17,1,27)+R('Gen',18,9,15)+R('Gen',21,1,21)+R('Gen',25,9,18)+H('Gen.6.9 Gen.28.3 Gen.28.4 Gen.35.11 Gen.35.12 Gen.42.21 Gen.43.14 Gen.48.3 Gen.48.4 Gen.49.25 Exod.6.2 Exod.6.3 Exod.6.4 Exod.6.5 Exod.6.6 Exod.6.7 Exod.6.8 Deut.18.13 Lev.22.21 2Sam.14.5 Isa.54.1 Isa.54.2 Isa.54.3')+G((6,9,6,18),(6,11,17,24),(9,3,6,9),(9,3,14,29),(9,4,21,31),(19,11,11,12),(19,11,17,19))),
 ('sign',H('Gen.15.6 Gen.17.7 Gen.17.8 Gen.17.9 Gen.17.10 Gen.17.11 Gen.17.12 Gen.17.13 Gen.17.14 Gen.17.19 Gen.17.20 Gen.17.21 Gen.17.23 Gen.17.24 Gen.17.25 Gen.17.26 Gen.17.27 Gen.21.4 Gen.21.12 Gen.21.13 Deut.10.12 Deut.10.16 Deut.30.6 Jer.4.4 Jer.9.24 Jer.9.25')+G((5,15,1,11),(6,2,25,29),(6,4,9,17),(9,5,2,6),(9,6,15,16),(10,2,11,22),(12,2,9,13),(12,3,11,11),(20,2,21,23)))]
def generate():
 reg=jcs.read(D+'registry.json')
 for k,p in reg['file_sha256'].items():assert sha(D+k)==p
 he={v.get('osisID'):v for v in E.parse(ROOT/(D+'hebrew-selected.xml')).getroot().iter(NS+'verse')}
 assert set(he)=={r for b in reg['hebrew']['books'] for r in b['selected']} and len(he)==280
 greek=dict(l.split(' ',1) for l in (ROOT/(D+'greek-selected.txt')).read_text().splitlines())
 assert len(greek)==reg['greek']['selected']==165
 oldg=dict(l.split(' ',1) for l in (ROOT/('sources/abraham-inheritance-priesthood/greek-selected.txt')).read_text().splitlines())
 overlap=set(greek)&set(oldg);assert all(greek[k]==oldg[k] for k in overlap)
 corpus=jcs.corpus()
 sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 inv={k:[] for k in ('4397','3068','7200','7210','6031','6040','8085','3458','6501','7706','8549','61','4135','226','1285','3772','2233','6711')}
 for r,v in he.items():
  for w in v.findall(NS+'w'):
   k=(w.get('lemma') or '').split('/')[-1].split(' ')[0]
   if k in inv:inv[k].append({'ref':r,'token':w.text,'id':w.get('id'),'morph':w.get('morph')})
 groups=[];w={};used=set()
 for k,refs in GROUPS:
  rr=list(dict.fromkeys(refs))
  for r in list(rr):
   if r.startswith('Gen.'):
    v=corpus[r];txt=' '.join(t['display'] for t in v['tokens'])
    w[r]={'edition':'OSHB WLC Genesis','source':'sources/oshb/Gen.xml','text_sha256':jcs.digest(txt),'token_ids':[t['id'] for t in v['tokens']]}
    assert [x.get('id') for x in he[r].findall(NS+'w')]==[t['id'] for t in v['tokens']],r
    s=tc.native(r);q='Swete:01-gen.tsv.'+s;w[q]={'edition':'Swete Genesis','source':tc.SW,'text_sha256':jcs.digest(sw[s])};rr.append(q)
   elif r in greek:w[r]={'edition':'Nestle 1904','source':D+'greek-selected.txt','text_sha256':jcs.digest(greek[r])}
   else:
    assert r in he,(k,r)
    ws=he[r].findall(NS+'w');w[r]={'edition':'OSHB WLC','source':D+'hebrew-selected.xml','text_sha256':jcs.digest(' '.join((x.text or '').replace('/','') for x in ws)),'token_ids':[x.get('id') for x in ws]}
  rr=list(dict.fromkeys(rr));used.update(rr);groups.append({'id':k,'references':rr})
 prior=jcs.read(ca.OUT)
 before={};ch=None
 for l in (ROOT/ca.PREVIEW).read_text().splitlines():
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆○●◈△]*)\*\* (.*)$',l)
  if m:before[f'Gen.{ch}.{m[1]}']=m[3]
 assert len(before)==1533 and all(jcs.digest(v)==prior['candidate_hashes'][r] for r,v in before.items())
 dec={};after=before.copy();gd={q['id']:q['references'] for q in groups}
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];assert r not in dec and any(r in gd[n] for n in x['group'].split()),r
  if x['old_span']:
   assert after[r].count(x['old_span'])==1,(r,x['old_span'])
   after[r]=after[r].replace(x['old_span'],x['new_span'])
  dec[r]={'reference':r,'status':x['status'],'groups':x['group'].split(),'before':before[r],'after':after[r],'basis':x['basis'],'alternative':x['alternative'],'release':'BLOCKED'}
 return {'schema_version':1,'pins':{'prior_043_sha256':sha(ca.OUT),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'hebrew_books_scanned':len(reg['hebrew']['books']),'hebrew_verse_elements_scanned':sum(b['scanned'] for b in reg['hebrew']['books']),'hebrew_selected':len(he),'greek_selected':len(greek),'previous_greek_overlap':len(overlap),'diagnostic_witnesses':len(used),'reviewed':len(dec),'revised':sum(after[k]!=before[k] for k in after),'bounded_open':sum(x['status']=='O' for x in dec.values())},'inventory_scope':'token inventory within targeted excerpts only; not a whole-book or canonical lexeme inventory','inventory':inv,'groups':groups,'diagnostic_witnesses':w,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for l in (ROOT/ca.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 043:'):l='**Checkpoint 044: Hagar, divine messenger agency and covenant election overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' ▴ marks Hagar, agency and covenant election decisions.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆○●◈△]*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';v=dec.get(r);t=m[3]
   if v:assert v['before']==t;t=v['after'];l=f'**{m[1]}{m[2]}▴** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))
