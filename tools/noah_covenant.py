"""Checkpoint 041 — source-bound Noah covenant reconciliation."""
import argparse,csv,hashlib,json,re,xml.etree.ElementTree as E
from pathlib import Path
import jcs,cain_abel as ca,translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/noah-covenant/'
OUT='evidence/noah-covenant.json'
PREVIEW='translation/genesis-noah-covenant-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def H(s):return s.split()
def G(*rr):return [f'{b:02}.{c:02}.{v:02}' for b,c,a,z in rr for v in range(a,z+1)]
GROUPS=[
 ('heart',H('Gen.6.5 Gen.6.6 Gen.6.8 Gen.6.9 Gen.8.21 Gen.9.6 Gen.9.29 Deut.31.21 1Chr.28.9 1Chr.29.18 Ps.78.38 Ps.78.39 Ezek.36.26 Ezek.36.27')+G((6,5,12,21),(6,8,1,14),(19,11,6,7))),
 ('sacrifice',H('Gen.8.20 Gen.8.21 Lev.1.9 Lev.5.11 Lev.5.12 Lev.5.13 Lev.17.11 Ps.50.8 Ps.50.12 Ps.50.13 Ps.50.14 Ps.51.18 Ps.51.19 Ps.51.20 Ps.51.21')+G((10,5,1,2),(11,4,18,18),(19,9,18,28))),
 ('life',H('Gen.1.26 Gen.1.27 Gen.1.28 Gen.1.29 Gen.3.19 Gen.4.10 Gen.4.15 Gen.9.1 Gen.9.2 Gen.9.3 Gen.9.4 Gen.9.5 Gen.9.6 Gen.9.7 Lev.17.10 Lev.17.11 Lev.17.12 Lev.17.13 Lev.17.14 Deut.12.23 Num.35.11 Num.35.19 Num.35.22 Num.35.24 Num.35.25 Num.35.30 Num.35.31 Num.35.33')+G((5,15,19,29),(5,21,25,25),(6,12,17,21),(6,13,1,4),(1,5,21,26))),
 ('covenant',H('Gen.6.18 Gen.8.1 Gen.8.21 Gen.8.22 Gen.9.8 Gen.9.9 Gen.9.10 Gen.9.11 Gen.9.12 Gen.9.13 Gen.9.14 Gen.9.15 Gen.9.16 Gen.9.17 Gen.17.7 Gen.17.11 Exod.2.24 Exod.6.5 Exod.31.13 Lev.26.42 Ps.105.8 Ps.106.45 Isa.54.9 Isa.54.10 Ps.7.13 Ps.7.14 Hab.3.9')+G((1,24,36,44),(19,11,7,7),(21,3,18,22),(22,2,4,9),(22,3,3,13),(27,21,1,5)))]
def generate():
 reg=jcs.read(D+'registry.json')
 for k,p in reg['file_sha256'].items():assert sha(D+k)==p
 he={v.get('osisID'):v for v in E.parse(ROOT/(D+'hebrew-selected.xml')).getroot().iter(NS+'verse')}
 assert set(he)=={r for b in reg['hebrew']['books'] for r in b['selected']} and len(he)==260
 greek=dict(l.split(' ',1) for l in (ROOT/(D+'greek-selected.txt')).read_text().splitlines())
 assert len(greek)==reg['greek']['selected']==108
 oldg=dict(l.split(' ',1) for l in (ROOT/('sources/cain-abel/greek-selected.txt')).read_text().splitlines())
 overlap=set(greek)&set(oldg);assert all(greek[k]==oldg[k] for k in overlap)
 corpus=jcs.corpus()
 sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 inv={k:[] for k in ('3336','5207','7198')}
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
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆○]*)\*\* (.*)$',l)
  if m:before[f'Gen.{ch}.{m[1]}']=m[3]
 assert len(before)==1533 and all(jcs.digest(v)==prior['candidate_hashes'][r] for r,v in before.items())
 dec={};after=before.copy();gd={q['id']:q['references'] for q in groups}
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];assert r not in dec and any(r in gd[n] for n in x['group'].split())
  if x['old_span']:
   assert after[r].count(x['old_span'])==1,(r,x['old_span'])
   after[r]=after[r].replace(x['old_span'],x['new_span'])
  dec[r]={'reference':r,'status':x['status'],'groups':x['group'].split(),'before':before[r],'after':after[r],'basis':x['basis'],'alternative':x['alternative'],'release':'BLOCKED'}
 return {'schema_version':1,'pins':{'prior_040_sha256':sha(ca.OUT),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'hebrew_books_scanned':len(reg['hebrew']['books']),'hebrew_verse_elements_scanned':sum(b['scanned'] for b in reg['hebrew']['books']),'hebrew_selected':len(he),'greek_selected':len(greek),'previous_greek_overlap':len(overlap),'diagnostic_witnesses':len(used),'reviewed':len(dec),'revised':sum(after[k]!=before[k] for k in after),'bounded_open':sum(x['status']=='O' for x in dec.values())},'inventory_scope':'selected 11 books, all tagged tokens of H3336, H5207, H7198 in those books; not a whole-canon inventory','inventory':inv,'groups':groups,'diagnostic_witnesses':w,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for l in (ROOT/ca.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 040:'):l='**Checkpoint 041: Noah, sacrifice, blood, human life and covenant overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' ● marks Noah covenant decisions.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆○]*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';v=dec.get(r);t=m[3]
   if v:assert v['before']==t;t=v['after'];l=f'**{m[1]}{m[2]}●** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))
