"""Checkpoint 052 — Genesis 38–40 Tamar, integrity and interpretation."""
import argparse,csv,hashlib,json,re,xml.etree.ElementTree as E
from pathlib import Path
import jcs,bethel_succession_joseph as prior,translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/tamar-integrity-interpretation/'
OUT='evidence/tamar-integrity-interpretation.json'
PREVIEW='translation/genesis-tamar-integrity-interpretation-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
MARKS='†‡§¶◇◆○●◈△▴▵◊✦✧✩✪✫✬'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def generate():
 reg=jcs.read(D+'registry.json')
 for k,p in reg['file_sha256'].items():assert sha(D+k)==p,k
 he={v.get('osisID'):v for v in E.parse(ROOT/(D+'hebrew-selected.xml')).getroot().iter(NS+'verse')}
 assert set(he)=={r for b in reg['hebrew']['books'] for r in b['selected']}
 greek=dict(l.split(' ',1) for l in (ROOT/(D+'greek-selected.txt')).read_text().splitlines())
 assert len(greek)==reg['greek']['selected']
 oldg=dict(l.split(' ',1) for l in (ROOT/(prior.D+'greek-selected.txt')).read_text().splitlines())
 overlap=set(greek)&set(oldg);assert all(greek[k]==oldg[k] for k in overlap)
 corpus=jcs.corpus()
 assert sha(tc.SW)==tc.PIN
 sw={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 inv={k:[] for k in ["3063","8559","1121","1","251","802","4191","7451","3068","430","2233","2992","490","3427","1431","5414","3680","6945","2181","5234","6663","6664","2368","6616","4294","6162","7939","3045","3027","5307","8334","6485","6743","1288","1004","4672","2580","2617","5203","5375","2403","2398","4399","8130","8085","1697","3801","899","7622","1004","5470","8269","5631","2876","6318","2896","7451","8248","6440","2492","2472","6622","6623","2142","7911","1589","7760","609","6996","1961","3117","7969","7311","7725","5186","3318","398","3559","8086","5030","1696","5301","8045","2617","7725","5375","5921","1984","7646","5355","5315","6948","7843","2858","6616","6555","6556","6557","7194","8144","7223","6711","5127","5800","3985","4945","644","8299","5536","2751","7218","3205","8518","953","2803","3190","4960","7992"]}
 for r,v in he.items():
  for w in v.findall(NS+'w'):
   lemma=(w.get('lemma') or '').split('/')[-1].split(' ')[0]
   if lemma in inv:inv[lemma].append({'ref':r,'token':w.text,'id':w.get('id'),'morph':w.get('morph')})
 groups=[];w={};used=set()
 for key,refs in reg['groups'].items():
  rr=list(dict.fromkeys(refs))
  for r in list(rr):
   if r.startswith('Gen.'):
    v=corpus[r];txt=' '.join(t['display'] for t in v['tokens'])
    w[r]={'edition':'OSHB WLC Genesis','source':'sources/oshb/Gen.xml','text_sha256':jcs.digest(txt),'token_ids':[t['id'] for t in v['tokens']]}
    assert [x.get('id') for x in he[r].findall(NS+'w')]==[t['id'] for t in v['tokens']],r
    s=tc.native(r);q='Swete:01-gen.tsv.'+s
    if s in sw:w[q]={'edition':'Swete Genesis','source':tc.SW,'text_sha256':jcs.digest(sw[s])}
    else:
     w[q]={'edition':'Swete Genesis','source':tc.SW,'status':'NATIVE_LABEL_ABSENT','scope':'No row in pinned printed-edition projection; do not reconstruct missing text.'}
    rr.append(q)
   elif r in greek:w[r]={'edition':'Nestle 1904','source':D+'greek-selected.txt','text_sha256':jcs.digest(greek[r])}
   else:
    assert r in he,(key,r)
    ws=he[r].findall(NS+'w');w[r]={'edition':'OSHB WLC','source':D+'hebrew-selected.xml','text_sha256':jcs.digest(' '.join((x.text or '').replace('/','') for x in ws)),'token_ids':[x.get('id') for x in ws]}
  rr=list(dict.fromkeys(rr));used.update(rr);groups.append({'id':key,'references':rr})
 previous=jcs.read(prior.OUT)
 before={};ch=None
 for l in (ROOT/prior.PREVIEW).read_text().splitlines():
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)('+r'['+MARKS+r']*)\*\* (.*)$',l)
  if m:before[f'Gen.{ch}.{m[1]}']=m[3]
 assert len(before)==1533 and all(jcs.digest(v)==previous['candidate_hashes'][r] for r,v in before.items())
 dec={};after=before.copy();gd={q['id']:q['references'] for q in groups}
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];assert r not in dec and all(r in gd[n] for n in x['group'].split()),r
  assert x['status'] in ('P','O') and x['basis'] and (x['status']!='O' or x['alternative'])
  if x['old_span']:
   assert after[r].count(x['old_span'])==1,(r,x['old_span'])
   after[r]=after[r].replace(x['old_span'],x['new_span'])
  dec[r]={'reference':r,'status':x['status'],'groups':x['group'].split(),'before':before[r],'after':after[r],'basis':x['basis'],'alternative':x['alternative'],'release':'BLOCKED'}
 target={f'Gen.{c}.{i}' for c,n in [(38,30),(39,23),(40,23)] for i in range(1,n+1)}
 assert set(dec)==target
 return {'schema_version':1,'pins':{'prior_051_sha256':sha(prior.OUT),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'hebrew_books_scanned':len(reg['hebrew']['books']),'hebrew_verse_elements_scanned':sum(b['scanned'] for b in reg['hebrew']['books']),'hebrew_selected':len(he),'greek_selected':len(greek),'previous_greek_overlap':len(overlap),'diagnostic_witnesses':len(used),'swete_missing_labels':sum(q.get('status')=='NATIVE_LABEL_ABSENT' for q in w.values()),'reviewed':len(dec),'revised':sum(after[k]!=before[k] for k in after),'bounded_open':sum(x['status']=='O' for x in dec.values())},'inventory_scope':'targeted excerpt inventory, not exhaustive canonical lexical coverage','inventory':inv,'groups':groups,'diagnostic_witnesses':w,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for l in (ROOT/prior.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 051:'):l='**Checkpoint 052: Tamar, integrity and interpretation overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' ✬ marks Genesis 38–40 Tamar, integrity and interpretation decisions.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)('+r'['+MARKS+r']*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';v=dec.get(r);t=m[3]
   if v:assert v['before']==t;t=v['after'];l=f'**{m[1]}{m[2]}✬** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))