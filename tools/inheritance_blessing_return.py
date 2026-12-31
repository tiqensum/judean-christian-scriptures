"""Checkpoint 055 — Genesis 47–50 inheritance, blessing and return."""
import argparse,csv,hashlib,json,re,xml.etree.ElementTree as E
from pathlib import Path
import jcs,surety_reconciliation_migration as prior,translation_closure as tc
ROOT=Path(__file__).resolve().parents[1]
D='sources/inheritance-blessing-return/'
OUT='evidence/inheritance-blessing-return.json'
PREVIEW='translation/genesis-inheritance-blessing-return-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
MARKS='†‡§¶◇◆○●◈△▴▵◊✦✧✩✪✫✬✭✮✯'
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
 inv={k:[] for k in ["430","3068","7307","2451","2450","995","5234","2142","7911","6622","6623","2472","2492","5375","7218","7965","7651","8141","7647","7458","8045","3559","4116","6485","7235","2567","1250","1715","7668","3899","400","7666","3605","622","6908","5414","3027","1004","776","3772","2472","4714","6547","3130","3478","3290","4519","669","6509","5382","3254","1","251","1121","7657","6235","6240","259","2421","5315","4191","7200","8085","3045","1696","1697","571","539","7270","6172","974","5254","7650","2416","816","6869","1245","1818","853","3701","7725","7401","3372","1527","2015","2300","2617","2580","7356","7355","1288","4503","6168","6148","6213","2398","7121","7937","8549","3212","5103","8478","539","2009","3318","559","3581","7230","6213","3557","7130","7725","4941","8334","3820","4390","5194","6311","5307","5674","6186","8254","4578","1107","2748","6470","8138","6496","6487","6651","5401","3678","86","7062","1060","1062","6040","5999","3651","2008","7921","4870","4932","4301","2603","3648","8441","6810","6812","4864","7937","572","7585","6887","6869","7592","8539","1058","194","7706","1375","5172","1589","4672","5771","6663","5355","7194","2963","4241","4376","7611","6413","3423","6313","7264","5699","410","4759","2233","3409","4735","7462","3384","157","3205","3206","802","2487","8071","7971","3701","2091","8441","6213","6680","7668","5650","7970","7969","8346","8337","7657","8147","702","6240","3372","3381","5927","6148","8478","1481","4033","6310","2945","5674","5892","2549","2569","2706","8393","2617","571","7650","7812","4296","4136","6951","5769","7919","1350","4397","4393","7926","319","7613","6349","4380","2555","5315","3519","7626","2710","7886","3349","3444","4942","4522","561","8233","6339","46","68","5139","2029","1478","7495","2590","6588","2403","2803","6485","6106","727","8478","2421","3557"]}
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
 target={f'Gen.{c}.{i}' for c,n in [(47,31),(48,22),(49,33),(50,26)] for i in range(1,n+1)}
 assert set(dec)==target
 return {'schema_version':1,'pins':{'prior_054_sha256':sha(prior.OUT),'registry_sha256':sha(D+'registry.json'),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'hebrew_books_scanned':len(reg['hebrew']['books']),'hebrew_verse_elements_scanned':sum(b['scanned'] for b in reg['hebrew']['books']),'hebrew_selected':len(he),'greek_selected':len(greek),'previous_greek_overlap':len(overlap),'diagnostic_witnesses':len(used),'swete_missing_labels':sum(q.get('status')=='NATIVE_LABEL_ABSENT' for q in w.values()),'reviewed':len(dec),'revised':sum(after[k]!=before[k] for k in after),'bounded_open':sum(x['status']=='O' for x in dec.values())},'inventory_scope':'targeted excerpt inventory, not exhaustive canonical lexical coverage','inventory':inv,'groups':groups,'diagnostic_witnesses':w,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for l in (ROOT/prior.PREVIEW).read_text().splitlines():
  if l.startswith('**Checkpoint 054:'):l='**Checkpoint 055: inheritance, blessing and return overlay, provisional.**'
  if l.startswith('All fifty chapters preserved.'):l+=' ✯ marks Genesis 47–50 inheritance, blessing and return decisions.'
  m=re.fullmatch(r'## Genesis (\d+)',l)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)('+r'['+MARKS+r']*)\*\* (.*)$',l)
  if m:
   r=f'Gen.{ch}.{m[1]}';v=dec.get(r);t=m[3]
   if v:assert v['before']==t;t=v['after'];l=f'**{m[1]}{m[2]}✯** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(l)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))