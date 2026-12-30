"""Checkpoint 040: Cain and Abel convergence."""
import argparse,csv,hashlib,json,re,xml.etree.ElementTree as E
from pathlib import Path
import jcs,seed_spirit_faith as ssf,translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/cain-abel/'
OUT='evidence/cain-abel.json'
PREVIEW='translation/genesis-cain-abel-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def g(b,c,a,z):return [f'{b:02}.{c:02}.{v:02}' for v in range(a,z+1)]
def G(*rr):return [v for r in rr for v in g(*r)]
def H(s):return s.split()
GROUPS=[
 ('desire',H('Gen.3.16 Gen.4.7 Gen.29.2 Gen.49.9 Gen.49.14 Gen.49.3 Gen.32.21 Job.11.15 Num.6.26 Song.7.11 Exod.23.5 Num.22.27 Prov.16.32')+G((6,6,12,14),(9,5,16,25),(20,1,13,15))),
 ('offering',H('Gen.3.21 Gen.4.3 Gen.4.4 Gen.4.5 Gen.4.7 Gen.32.21 Gen.43.26 Exod.29.14 Lev.2.1 Lev.5.11 Lev.5.12 Lev.5.13 Lev.17.11 1Sam.15.22 Ps.50.8 Ps.50.16 Ps.51.17 Ps.51.19 Prov.15.8 Prov.21.3 Prov.21.27 Isa.1.11 Isa.1.17 Hos.6.6 Amos.5.22 Amos.5.24 Mic.6.8')+G((1,9,10,13),(1,12,1,8),(2,12,28,34),(19,9,22,22),(19,11,4,6),(19,13,15,16),(23,3,11,12))),
 ('agency',H('Gen.4.5 Gen.4.6 Gen.4.7 Gen.4.8 Gen.4.9 Prov.16.32 Ezek.18.21 Ezek.18.23 Ezek.18.30')+G((6,6,1,23),(6,7,7,25),(6,8,1,14),(9,5,16,25),(10,4,25,32),(20,1,12,18),(23,3,4,15),(26,1,11,11))),
 ('blood',H('Gen.4.10 Gen.4.11 Gen.4.12 Gen.4.13 Gen.4.14 Gen.4.15 Gen.4.16 Gen.4.23 Gen.4.24 Gen.9.5 Gen.9.6 Gen.50.17 Lev.5.1 Ps.32.5 Exod.32.32 Exod.32.33 Exod.32.34')+G((1,5,21,26),(1,18,21,35),(1,23,35,36),(3,6,27,36),(6,12,17,21),(19,11,4,4),(19,12,24,24),(19,9,18,28)))]
def generate():
 reg=jcs.read(D+'registry.json')
 for k,p in reg['file_sha256'].items():assert sha(D+k)==p
 he={x.get('osisID'):x for x in E.parse(ROOT/(D+'hebrew-selected.xml')).getroot().iter(NS+'verse')}
 assert len(he)==sum(b['selected'] for b in reg['hebrew']['books'])==556
 assert len(reg['hebrew']['books'])==39 and sum(b['scanned'] for b in reg['hebrew']['books'])==23213
 def lex(w):return (w.get('lemma') or '').split('/')[-1].split(' ')[0]
 inv={k:[] for k in ('8669','7613','8159','7257','4910_8669','5375_face_guilt')}
 for r,v in he.items():
  ws=v.findall(NS+'w');ls={lex(w) for w in ws}
  for w in ws:
   l=lex(w);keys=[]
   if l in ('8669','7613','8159','7257'):keys.append(l)
   if l=='4910' and '8669' in ls:keys.append('4910_8669')
   if l=='5375' and ls.intersection(('6440','5771')):keys.append('5375_face_guilt')
   for k in keys:inv[k].append({'ref':r,'token':w.text,'morph':w.get('morph'),'id':w.get('id')})
 assert {k:len(inv[k]) for k in ('8669','7613','8159','7257')}=={'8669':3,'7613':14,'8159':15,'7257':30}
 hits={r for b in reg['hebrew']['books'] for r in b['hits']};main={x['ref'] for ll in inv.values() for x in ll};assert main<=hits
 greek=dict(l.split(' ',1) for l in (ROOT/(D+'greek-selected.txt')).read_text().splitlines())
 assert len(greek)==reg['greek']['selected']==311
 oldg=dict(l.split(' ',1) for p in (ssf.D, 'sources/divine-sonship/') for l in (ROOT/(p+'greek-selected.txt')).read_text().splitlines())
 overlap=set(greek)&set(oldg);assert all(greek[k]==oldg[k] for k in overlap)
 prior=jcs.read(ssf.OUT);assert prior==ssf.generate()
 corpus=jcs.corpus();sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 groups=[];w={};used=set()
 for k,refs in GROUPS:
  rr=list(dict.fromkeys(refs))
  for r in list(rr):
   if r.startswith('Gen.'):
    v=corpus[r];txt=' '.join(t['display'] for t in v['tokens'])
    w[r]={'edition':'OSHB WLC Genesis','source':'sources/oshb/Gen.xml','text_sha256':jcs.digest(txt),'token_ids':[t['id'] for t in v['tokens']]}
    s=tc.native(r);q='Swete:01-gen.tsv.'+s;w[q]={'edition':'Swete Genesis','source':tc.SW,'text_sha256':jcs.digest(sw[s])};rr.append(q)
   elif r in greek:w[r]={'edition':'Nestle 1904','source':D+'greek-selected.txt','text_sha256':jcs.digest(greek[r])}
   else:
    assert r in he,(k,r)
    ws=he[r].findall(NS+'w');w[r]={'edition':'OSHB WLC','source':D+'hebrew-selected.xml','text_sha256':jcs.digest(' '.join((x.text or '').replace('/','') for x in ws)),'token_ids':[x.get('id') for x in ws]}
  rr=list(dict.fromkeys(rr));used.update(rr);groups.append({'id':k,'references':rr})
 before={};ch=None
 for l in (ROOT/ssf.PREVIEW).read_text().splitlines():
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆]*)\*\* (.*)$',l)
  if m:before[f'Gen.{ch}.{m[1]}']=m[3]
 assert len(before)==1533 and all(jcs.digest(v)==prior['candidate_hashes'][r] for r,v in before.items())
 dec={};after=before.copy();gd={q['id']:q['references'] for q in groups}
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];assert r not in dec and any(r in gd[n] for n in x['group'].split())
  if x['old_span']:assert after[r].count(x['old_span'])==1;after[r]=after[r].replace(x['old_span'],x['new_span'])
  dec[r]={'reference':r,'status':x['status'],'groups':x['group'].split(),'before':before[r],'after':after[r],'basis':x['basis'],'alternative':x['alternative'],'release':'BLOCKED'}
 assert len(dec)==18
 return {'schema_version':1,'pins':{'prior_039_sha256':sha(ssf.OUT),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'hebrew_books_scanned':39,'hebrew_verse_elements_scanned':23213,'hebrew_selected':len(he),'greek_selected':len(greek),'previous_greek_overlap':len(overlap),'diagnostic_witnesses':len(used),'selected_hebrew_candidate_hits':len(hits),'direct_main_text_hit_verses':len(main),'reviewed':len(dec),'revised':sum(after[k]!=before[k] for k in after),'bounded_open':sum(x['status']=='O' for x in dec.values())},'inventory':inv,'groups':groups,'diagnostic_witnesses':w,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for l in (ROOT/ssf.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 039:'):l='**Checkpoint 040: Cain, Abel, sin, sacrifice and acceptance overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' ○ marks Cain/Abel decisions.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇◆]*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';v=dec.get(r);t=m[3]
   if v:assert v['before']==t;t=v['after'];l=f'**{m[1]}{m[2]}○** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))
