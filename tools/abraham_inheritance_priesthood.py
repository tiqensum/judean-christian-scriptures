"""Checkpoint 043 — Abrahamic inheritance, priesthood and covenant."""
import argparse,csv,hashlib,json,re,xml.etree.ElementTree as E
from pathlib import Path
import jcs,babel_nations as ca,translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/abraham-inheritance-priesthood/'
OUT='evidence/abraham-inheritance-priesthood.json'
PREVIEW='translation/genesis-abraham-inheritance-priesthood-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def H(s):return s.split()
def G(*rr):return [f'{b:02}.{c:02}.{v:02}' for b,c,a,z in rr for v in range(a,z+1)]
def R(b,c,a,z):return [f'{b}.{c}.{v}' for v in range(a,z+1)]
GROUPS=[
 ('land',R('Gen',12,1,10)+R('Gen',13,5,18)+H('Gen.15.7 Gen.15.8 Gen.15.15 Gen.15.18 Gen.17.7 Gen.17.8 Gen.23.4 Gen.23.16 Gen.23.17 Gen.23.18 Gen.23.19 Gen.23.20 Gen.25.8 Gen.25.9 Gen.26.3 Gen.28.4 Gen.35.12 Gen.48.4 Gen.50.24 Exod.6.4 Exod.6.8 Lev.25.23 Lev.25.24 Josh.13.1 Josh.21.43 Josh.21.44 Josh.21.45 Josh.23.4 Josh.23.5 Josh.23.14 Ps.105.8 Ps.105.9 Ps.105.10 Ps.105.11 Ps.37.9 Ps.37.11 Ps.37.22 Ps.37.29 Ps.37.34 Isa.60.21 Dan.12.2 Dan.12.13')+R('Ezek',37,11,14)+R('Ezek',37,21,28)+G((1,5,5,5),(1,8,11,12),(1,22,23,33),(3,13,28,29),(5,7,2,8),(6,4,13,17),(6,8,16,25),(7,15,20,28),(19,11,8,19),(19,11,39,40),(19,12,22,24),(19,13,14,14),(27,21,1,5))),
 ('priesthood',R('Gen',14,16,24)+H('Gen.4.1 Gen.25.10 Gen.31.18 Deut.32.6 Ps.139.13 Prov.8.22 Ps.76.2 Ps.76.3 Ps.110.1 Ps.110.2 Ps.110.3 Ps.110.4 Num.18.20 Num.18.21 Num.18.24 2Sam.7.12 2Sam.7.13 2Sam.7.14 2Sam.7.15 2Sam.7.16 Zech.6.12 Zech.6.13')+G((1,22,41,46),(19,5,4,10),(19,6,13,20),(19,7,1,28),(19,8,1,2),(19,9,11,15))),
 ('faith',H('Gen.12.1 Gen.12.2 Gen.12.3 Gen.12.4 Gen.12.13 Gen.12.16 Gen.12.17 Gen.12.18 Gen.12.19 Gen.13.2 Gen.13.8 Gen.13.9 Gen.13.10 Gen.13.11 Gen.13.14 Gen.14.19 Gen.14.20 Gen.14.22 Gen.14.23 Gen.14.24')+R('Gen',15,1,8)+H('Gen.17.7 Gen.22.15 Gen.22.16 Gen.22.17 Gen.22.18 Gen.26.3 Gen.26.5')+G((6,4,1,25),(9,3,6,29),(19,11,8,19),(20,2,14,26))),
 ('covenant',R('Gen',15,7,21)+H('Gen.17.7 Gen.17.8 Gen.50.24 Gen.50.25 Exod.6.2 Exod.6.3 Exod.6.4 Exod.6.5 Exod.6.6 Exod.6.7 Exod.6.8 Exod.12.40 Exod.12.41 Jer.34.17 Jer.34.18 Jer.34.19 Jer.34.20')+G((5,7,5,8),(9,3,15,18),(19,6,13,20),(19,9,11,15))),
 ('burial',H('Gen.15.15 Gen.23.4 Gen.23.16 Gen.23.17 Gen.23.18 Gen.23.19 Gen.23.20 Gen.25.8 Gen.25.9 Gen.25.10')+G((5,7,15,16)))]
def generate():
 reg=jcs.read(D+'registry.json')
 for k,p in reg['file_sha256'].items():assert sha(D+k)==p
 he={v.get('osisID'):v for v in E.parse(ROOT/(D+'hebrew-selected.xml')).getroot().iter(NS+'verse')}
 assert set(he)=={r for b in reg['hebrew']['books'] for r in b['selected']} and len(he)==204
 greek=dict(l.split(' ',1) for l in (ROOT/(D+'greek-selected.txt')).read_text().splitlines())
 assert len(greek)==reg['greek']['selected']==196
 oldg=dict(l.split(' ',1) for l in (ROOT/('sources/babel-nations/greek-selected.txt')).read_text().splitlines())
 overlap=set(greek)&set(oldg);assert all(greek[k]==oldg[k] for k in overlap)
 corpus=jcs.corpus()
 sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 inv={k:[] for k in ('1616','8453','272','3423','5414','7069','3548','4643','7650','3772','1285','539','2803','6666','2233')}
 for r,v in he.items():
  for w in v.findall(NS+'w'):
   k=(w.get('lemma') or '').split('/')[-1].split(' ')[0]
   if k in inv:inv[k].append({'ref':r,'token':w.text,'id':w.get('id'),'morph':w.get('morph')})
 ps={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/(D+'swete-psalms.tsv')).read_text().splitlines(),delimiter='\t')}
 cross=reg['prior_swete_crossrefs'];assert sha(cross['path'])==cross['sha256']
 ex={x['book']+'.'+x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/cross['path']).read_text().splitlines(),delimiter='\t')}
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
  for ss in ({'land':['36.9','36.11','36.22','36.29','36.34'],'priesthood':['75.2','75.3','109.1','109.4']}.get(k,[])):
   q='Swete:25-ps.tsv.'+ss;w[q]={'edition':'Swete Psalms','source':D+'swete-psalms.tsv','text_sha256':jcs.digest(ps[ss])};rr.append(q)
  if k=='covenant':
   q='Swete:Exodus.12.40';w[q]={'edition':'Swete Exodus','source':cross['path'],'text_sha256':jcs.digest(ex['Exodus.12.40'])};rr.append(q)
  rr=list(dict.fromkeys(rr));used.update(rr);groups.append({'id':k,'references':rr})
 prior=jcs.read(ca.OUT)
 before={};ch=None
 for l in (ROOT/ca.PREVIEW).read_text().splitlines():
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆○●◈]*)\*\* (.*)$',l)
  if m:before[f'Gen.{ch}.{m[1]}']=m[3]
 assert len(before)==1533 and all(jcs.digest(v)==prior['candidate_hashes'][r] for r,v in before.items())
 dec={};after=before.copy();gd={q['id']:q['references'] for q in groups}
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];assert r not in dec and any(r in gd[n] for n in x['group'].split()),r
  if x['old_span']:
   assert after[r].count(x['old_span'])==1,(r,x['old_span'])
   after[r]=after[r].replace(x['old_span'],x['new_span'])
  dec[r]={'reference':r,'status':x['status'],'groups':x['group'].split(),'before':before[r],'after':after[r],'basis':x['basis'],'alternative':x['alternative'],'release':'BLOCKED'}
 return {'schema_version':1,'pins':{'prior_042_sha256':sha(ca.OUT),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'hebrew_books_scanned':len(reg['hebrew']['books']),'hebrew_verse_elements_scanned':sum(b['scanned'] for b in reg['hebrew']['books']),'hebrew_selected':len(he),'greek_selected':len(greek),'previous_greek_overlap':len(overlap),'diagnostic_witnesses':len(used),'reviewed':len(dec),'revised':sum(after[k]!=before[k] for k in after),'bounded_open':sum(x['status']=='O' for x in dec.values())},'inventory_scope':'token inventory within targeted excerpts only; not a whole-book or canonical lexeme inventory','inventory':inv,'groups':groups,'diagnostic_witnesses':w,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for l in (ROOT/ca.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 042:'):l='**Checkpoint 043: Abrahamic inheritance, priesthood and covenant overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' △ marks Abrahamic inheritance and priesthood decisions.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆○●◈]*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';v=dec.get(r);t=m[3]
   if v:assert v['before']==t;t=v['after'];l=f'**{m[1]}{m[2]}△** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))
