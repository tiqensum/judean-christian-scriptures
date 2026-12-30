"""Seed/spirit/faith convergence, checkpoint 039."""
import argparse,csv,hashlib,json,re,xml.etree.ElementTree as E
from pathlib import Path
import jcs,divine_sonship as ds,translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/seed-spirit-faith/'
OUT='evidence/seed-spirit-faith.json'
PREVIEW='translation/genesis-seed-spirit-faith-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def g(b,c,a,z):return [f'{b:02}.{c:02}.{v:02}' for v in range(a,z+1)]
def G(*rr):return [v for r in rr for v in g(*r)]
def H(s):return s.split()
GROUPS=[
 ('victory',H('Gen.3.15 Gen.4.7 Job.9.17 Ps.139.11 Num.35.21 Num.35.22 Ezek.25.15 Ezek.35.5')+G((4,8,37,44),(6,16,20,20),(7,15,20,28),(9,3,16,16),(9,3,29,29),(19,2,14,18),(23,3,8,12),(27,12,1,17),(27,20,1,3))),
 ('spirit',H('Gen.3.22 Gen.5.32 Gen.6.3 Gen.6.17 Gen.7.6 Gen.7.15 Gen.7.22 Gen.8.1 Gen.9.28 Gen.11.10 Gen.11.11 Gen.11.12 Gen.11.13 Gen.47.9 Gen.49.16 Deut.32.36 1Sam.2.10 Job.33.4 Job.34.14 Job.34.15 Job.36.31 Ps.104.29 Ps.104.30 Ezek.37.1 Ezek.37.11 Ezek.37.14')+G((4,6,63,63),(6,8,11,11),(21,3,20,20),(22,3,9,9))),
 ('credit',H('Gen.15.6 Gen.18.19 Gen.22.16 Gen.22.18 Gen.26.5 Gen.12.4 Gen.17.10 Gen.22.12 Exod.19.5 Deut.30.20 1Sam.15.22 Ps.32.2 Ps.106.30 Ps.106.31')+G((6,4,1,25),(9,3,6,14),(19,6,13,20),(19,11,17,19),(20,2,14,26))),
 ('blessing',H('Gen.12.3 Gen.18.18 Gen.22.18 Gen.26.4 Gen.28.14 Gen.48.20 Deut.29.18 Ps.72.17 Isa.65.16 Jer.4.2')+G((5,3,25,26),(9,3,8,8),(9,3,14,16),(9,3,29,29)))]
def generate():
 reg=jcs.read(D+'registry.json')
 for k,p in reg['file_sha256'].items():assert sha(D+k)==p
 he={x.get('osisID'):x for x in E.parse(ROOT/(D+'hebrew-selected.xml')).getroot().iter(NS+'verse')}
 assert len(he)==sum(b['selected'] for b in reg['hebrew']['books'])==640
 assert len(reg['hebrew']['books'])==39 and sum(b['scanned'] for b in reg['hebrew']['books'])==23213
 def lex(w):return (w.get('lemma') or '').split('/')[-1].split(' ')[0]
 inv={k:[] for k in ('7779','1777','342','1288_N','1288_t','539_h','2803_moral','8085_6963')}
 for r,v in he.items():
  ws=v.findall(NS+'w');ls={lex(w) for w in ws}
  for w in ws:
   l=lex(w);m=w.get('morph','');keys=[]
   if l in ('7779','1777','342'):keys.append(l)
   if l=='1288' and 'VN' in m:keys.append('1288_N')
   if l=='1288' and 'Vt' in m:keys.append('1288_t')
   if l=='539' and 'Vh' in m:keys.append('539_h')
   if l=='2803' and ls.intersection(('6666','2403','5771','2399','539')):keys.append('2803_moral')
   if l=='8085' and '6963' in ls:keys.append('8085_6963')
   for k in keys:inv[k].append({'ref':r,'token':w.text,'morph':m,'id':w.get('id')})
 assert {k:len(inv[k]) for k in ('7779','1777','342','1288_N','1288_t','539_h')}=={'7779':4,'1777':24,'342':5,'1288_N':3,'1288_t':7,'539_h':51}
 # The full source scan includes matches within notes; ensure direct-main rows are included, not claim embedded notes are independent tokens.
 hits={r for b in reg['hebrew']['books'] for r in b['hits']}
 main={x['ref'] for ll in inv.values() for x in ll};assert main<=hits
 greek=dict(l.split(' ',1) for l in (ROOT/(D+'greek-selected.txt')).read_text().splitlines())
 assert len(greek)==reg['greek']['selected']==304
 oldg=dict(l.split(' ',1) for l in (ROOT/(ds.D+'greek-selected.txt')).read_text().splitlines())
 overlap=set(greek)&set(oldg);assert all(greek[k]==oldg[k] for k in overlap)
 prior=jcs.read(ds.OUT);assert prior==ds.generate()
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
 for l in (ROOT/ds.PREVIEW).read_text().splitlines():
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇]*)\*\* (.*)$',l)
  if m:before[f'Gen.{ch}.{m[1]}']=m[3]
 assert len(before)==1533 and all(jcs.digest(v)==prior['candidate_hashes'][r] for r,v in before.items())
 dec={};after=before.copy();gd={q['id']:q['references'] for q in groups}
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];assert r not in dec and any(r in gd[n] for n in x['group'].split())
  if x['old_span']:assert after[r].count(x['old_span'])==1;after[r]=after[r].replace(x['old_span'],x['new_span'])
  dec[r]={'reference':r,'status':x['status'],'groups':x['group'].split(),'before':before[r],'after':after[r],'basis':x['basis'],'alternative':x['alternative'],'release':'BLOCKED'}
 assert len(dec)==19
 return {'schema_version':1,'pins':{'prior_038_sha256':sha(ds.OUT),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'hebrew_books_scanned':39,'hebrew_verse_elements_scanned':23213,'hebrew_selected':len(he),'greek_selected':len(greek),'previous_greek_overlap':len(overlap),'diagnostic_witnesses':len(used),'selected_hebrew_candidate_hits':len(hits),'direct_main_text_hit_verses':len(main),'reviewed':len(dec),'revised':sum(after[k]!=before[k] for k in after),'bounded_open':sum(x['status']=='O' for x in dec.values())},'inventory':inv,'groups':groups,'diagnostic_witnesses':w,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for l in (ROOT/ds.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 038:'):l='**Checkpoint 039: offspring, spirit, faith and blessing overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' ◆ marks the focused seed/spirit/faith decisions.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§¶◇]*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';v=dec.get(r);t=m[3]
   if v:assert v['before']==t;t=v['after'];l=f'**{m[1]}{m[2]}◆** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))
