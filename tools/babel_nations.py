"""Checkpoint 042 — source-bound Noah household, Babel and nations reconciliation."""
import argparse,csv,hashlib,json,re,xml.etree.ElementTree as E
from pathlib import Path
import jcs,noah_covenant as ca,translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/babel-nations/'
OUT='evidence/babel-nations.json'
PREVIEW='translation/genesis-babel-nations-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def H(s):return s.split()
def G(*rr):return [f'{b:02}.{c:02}.{v:02}' for b,c,a,z in rr for v in range(a,z+1)]
def R(b,c,a,z):return [f'{b}.{c}.{v}' for v in range(a,z+1)]
GROUPS=[
 ('household',R('Gen',9,18,27)+H('Gen.9.1 Gen.9.6 Gen.9.9 Gen.9.10 Gen.9.17 Gen.10.6 Gen.10.15 Gen.10.18 Gen.10.19 Lev.18.6 Lev.18.7 Lev.18.8 Lev.20.11 Lev.20.17 Deut.24.16 Ezek.18.19 Ezek.18.20 Ezek.18.21 Ezek.18.22 Ezek.18.23')+R('Josh',2,8,14)+R('Josh',6,22,25)+R('Deut',9,4,6)+G((1,1,1,6),(5,10,34,36),(12,3,9,11))),
 ('nations',R('Gen',10,1,32)+R('Gen',11,10,12)+H('Gen.9.19 Gen.1.26 Gen.1.27 Gen.1.28 Gen.9.7 Gen.12.2 Gen.12.3 Deut.32.8 Deut.32.9 1Chr.1.7 1Chr.1.10 1Chr.1.18 1Chr.1.19')+G((3,3,34,38),(5,17,24,28),(27,7,9,10))),
 ('babel',R('Gen',11,1,9)+H('Gen.1.28 Gen.9.1 Gen.9.7 Gen.2.8 Gen.3.24 Gen.4.16 Gen.4.17 Gen.10.5 Gen.10.8 Gen.10.9 Gen.10.10 Gen.10.11 Gen.10.20 Gen.10.25 Gen.10.31 Gen.10.32 Gen.13.11 Gen.12.2 Gen.12.3 Job.42.2 Ps.33.10 Ps.33.11 Zeph.3.8 Zeph.3.9 Zeph.3.10')+G((5,2,1,13),(5,2,37,41),(10,2,11,22),(27,7,9,10))),
 ('election',R('Gen',11,26,32)+R('Gen',12,1,3)+H('Gen.10.32 Gen.11.4 Gen.11.9 Gen.18.18 Gen.18.19 Gen.22.18 Gen.28.14')+R('Deut',7,6,9)+R('Deut',9,4,6)+R('Isa',2,2,4)+R('Isa',19,23,25)+R('Isa',56,3,8)+R('Mic',4,1,5)+R('Jer',18,7,10)+R('Ps',87,1,7)+G((1,28,18,20),(5,10,34,36),(5,17,24,28),(6,4,9,17),(6,9,6,9),(6,11,17,24),(9,3,6,9),(9,3,14,16),(9,3,26,29),(12,3,9,11),(27,5,9,10),(27,7,9,10),(27,21,22,27),(27,22,1,2)))]
def generate():
 reg=jcs.read(D+'registry.json')
 for k,p in reg['file_sha256'].items():assert sha(D+k)==p
 he={v.get('osisID'):v for v in E.parse(ROOT/(D+'hebrew-selected.xml')).getroot().iter(NS+'verse')}
 assert set(he)=={r for b in reg['hebrew']['books'] for r in b['selected']} and len(he)==217
 greek=dict(l.split(' ',1) for l in (ROOT/(D+'greek-selected.txt')).read_text().splitlines())
 assert len(greek)==reg['greek']['selected']==117
 oldg=dict(l.split(' ',1) for l in (ROOT/('sources/noah-covenant/greek-selected.txt')).read_text().splitlines())
 overlap=set(greek)&set(oldg);assert all(greek[k]==oldg[k] for k in overlap)
 corpus=jcs.corpus()
 sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 inv={k:[] for k in ('6172','779','5650','1368','6440','6924','8193','1219','2161','4209','1101','6327','8034','4940','1471','5971','1288')}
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
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆○●]*)\*\* (.*)$',l)
  if m:before[f'Gen.{ch}.{m[1]}']=m[3]
 assert len(before)==1533 and all(jcs.digest(v)==prior['candidate_hashes'][r] for r,v in before.items())
 dec={};after=before.copy();gd={q['id']:q['references'] for q in groups}
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];assert r not in dec and any(r in gd[n] for n in x['group'].split())
  if x['old_span']:
   assert after[r].count(x['old_span'])==1,(r,x['old_span'])
   after[r]=after[r].replace(x['old_span'],x['new_span'])
  dec[r]={'reference':r,'status':x['status'],'groups':x['group'].split(),'before':before[r],'after':after[r],'basis':x['basis'],'alternative':x['alternative'],'release':'BLOCKED'}
 return {'schema_version':1,'pins':{'prior_041_sha256':sha(ca.OUT),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'hebrew_books_scanned':len(reg['hebrew']['books']),'hebrew_verse_elements_scanned':sum(b['scanned'] for b in reg['hebrew']['books']),'hebrew_selected':len(he),'greek_selected':len(greek),'previous_greek_overlap':len(overlap),'diagnostic_witnesses':len(used),'reviewed':len(dec),'revised':sum(after[k]!=before[k] for k in after),'bounded_open':sum(x['status']=='O' for x in dec.values())},'inventory_scope':'token inventory within targeted excerpts only; not a whole-book or canonical lexeme inventory','inventory':inv,'groups':groups,'diagnostic_witnesses':w,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for l in (ROOT/ca.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 041:'):l='**Checkpoint 042: Noah household, peoples, Babel and Abrahamic election overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' ◈ marks Babel and nations decisions.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆○●]*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';v=dec.get(r);t=m[3]
   if v:assert v['before']==t;t=v['after'];l=f'**{m[1]}{m[2]}◈** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))
