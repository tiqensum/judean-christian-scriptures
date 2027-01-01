"""Immutable Leviticus reconciliation: pinned checkpoint ledgers and reversible overlay."""
import json,csv,re,hashlib,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence/leviticus-reconciliation.json';DRAFT=ROOT/'translation/leviticus-reconciliation-preview.md'
BASE=ROOT/'evidence/leviticus-coverage-077.json'
BASE_SHA='888ece019fb56f5c46a96f1d1a37c342cd77391708d913c16823e01c384cdb3f'
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def dump(o):return json.dumps(o,ensure_ascii=False,indent=2)+'\n'
def rows(p):return list(csv.DictReader(p.read_text().splitlines(),delimiter='\t'))
REVISIONS={}
for x in '14.13 14.19 14.20 14.22 14.31 15.15 15.30 16.3 16.5 16.24 17.8 22.18 23.12 23.18 23.37'.split():REVISIONS[x]=[('burnt offering','ascending offering','עלת' if x=='16.24' else 'עלה',2 if x=='16.24' else 1)]
for x in ['19.5','22.21']:REVISIONS[x]=[('sacrifice of fellowship','sacrifice of well-being','שלמים',1)]
REVISIONS['17.5']=[('sacrifices of fellowship','sacrifices of well-being','שלמים',1)]
REVISIONS['23.19']=[('fellowship sacrifice','well-being sacrifice','שלמים',1)]
# Exodus reconciliation chose atonement-cover for the same object, not an event.
REVISIONS['16.2']=[('the cover','the atonement-cover','כפרת',2)]
FAMILIES=[
 ('offering-kinds','Ascending, grain, well-being, purification, and reparation retain different objects, routes and named outcomes. Flour purification names atonement and forgiveness without its own blood; no denial of wider altar context.', [('1.3','עלה'),('2.1','מנחה'),('3.1','שלמים'),('4.3','לחטאת'),('5.11','עשירת האפה'),('5.13','ונסלח'),('5.15','לאשם'),('7.11','שלמים')]),
 ('restitution-redemption','Principal plus fifth in specified repair and redemption cases is shared arithmetic, not interchangeable legal authorization; obligation, recipient and redemption eligibility remain local.', [('5.16','חמישתו'),('5.24','חמשתיו'),('22.14','חמשיתו'),('25.25','גאלו'),('27.13','חמישתו'),('27.31','חמשיתו'),('27.33','לא יגאל')]),
 ('holiness-purity','Holy/common and clean/unclean are independent classification axes; bodily uncleanness and restricted service are not moral worth or blanket loss of entitlement.', [('10.10','בין הקדש ובין החל'),('11.44','והתקדשתם'),('12.8','וטהרה'),('14.57','הטמא'),('20.8','מקדשכם'),('21.22','יאכל'),('21.23','לא יבא'),('22.6','וטמאה'),('22.7','וטהר')]),
 ('examination-restoration','Examination, observed condition, waiting, washing, admission and restored access are discrete conditions. No automatic modern disease identification.', [('13.3','וראהו הכהן'),('13.11','לא יסגרנו'),('14.8','ואחר יבוא אל המחנה'),('14.19','מטמאתו'),('15.31','משכני'),('22.6','עד הערב'),('22.7','ובא השמש')]),
 ('atonement-targets','Priest, people, altar and sanctuary are distinct targets; purification, forgiveness and restored access are related but not synonyms. The cover is an object, not an event.', [('8.15','לכפר עליו'),('9.7','וכפר בעדך'),('10.17','לשאת את עון העדה'),('16.2','הכפרת'),('16.16','וכפר על הקדש'),('16.30','לטהר אתכם'),('17.11','בנפש יכפר')]),
 ('nephesh-life','Countable person, life, corpse, appetite or self are context-sensitive; preserve the blood/life witness divergence without importing an external anthropology.', [('2.1','ונפש'),('7.20','והנפש'),('11.44','נפשתיכם'),('17.11','נפש הבשר בדם'),('21.1','לנפש'),('22.6','נפש'),('26.11','נפשי')]),
 ('justice-resident','Shared judgments in named cases, neighbor and resident love, poor provision, and debt-holder-independent release do not erase every status distinction.', [('19.15','בצדק תשפט'),('19.18','ואהבת לרעך'),('19.34','ואהבת לו'),('24.22','משפט אחד'),('25.35','והחזקת בו'),('25.46','לרשת אחזה'),('25.54','ויצא בשנת היבל')]),
 ('presence-covenant','Presence and regulated access coexist. Land defilement, exile and discipline do not imply annulment. Remembrance and correction do not erase judgment.', [('9.23','כבוד יהוה'),('10.1','אשר לא צוה'),('15.31','משכני'),('16.2','ואל יבא בכל עת'),('18.28','ולא תקיא'),('26.11','משכני'),('26.40','והתודו'),('26.44','להפר בריתי')]),
 ('calendar-release','Annual atonement named seventh month tenth, evening boundary, yearly rest and Jubilee count are distinct appointments. Preserve edition-specific anchor and release divergence.', [('16.29','בעשור לחדש'),('23.11','ממחרת השבת'),('23.27','יום הכפרים'),('23.32','מערב עד ערב'),('25.8','תשע וארבעים'),('25.10','שנת החמשים'),('25.28','עד שנת היובל')]),
 ('valuation-property','Land belongs to YHWH; redemption and inheritance depend on case; vow assessment according to means is not intrinsic worth.', [('25.23','לי הארץ'),('25.30','לא יצא ביבל'),('25.32','גאלת עולם'),('27.5','ולנקבה עשרת שקלים'),('27.8','יד הנדר'),('27.21','לכהן תהיה אחזתו'),('27.24','ישוב השדה')])]
def shape(x):
 return (x.tag,sorted(x.attrib.items()),(x.text or '').strip(),[(shape(c),(c.tail or '').strip()) for c in x])
def generate(parent=None):
 assert sha(BASE.read_bytes())==BASE_SHA
 base=json.loads(BASE.read_text());by={};segments=[];source_verse_shapes={};greeks={};source_files=0
 for seg in base['segments']:
  p=ROOT/seg['file'];assert sha(p.read_bytes())==seg['sha256']
  d=json.loads(p.read_text());s=ROOT/Path(d['source_registry']).parent
  for n,h in d['source_sha256'].items():assert sha((s/n).read_bytes())==h,(s,n);source_files+=1
  hx=next(n for n in d['source_sha256'] if n.startswith('OSHB-'))
  gx=next(n for n in d['source_sha256'] if n.startswith('Swete-'))
  hv={x.attrib['osisID']:x for x in ET.parse(s/hx).getroot().findall('.//{*}verse')}
  gv={r['chapter']+'.'+r['verse']:r['text'] for r in rows(s/gx)}
  for r in d['decisions']:
   key=r['reference'];x=key.removeprefix('Lev.');assert key not in source_verse_shapes
   h=hv[key];source_verse_shapes[key]=shape(h)
   htext=' '.join(''.join(t.itertext()).replace('/','') for t in h if t.tag.rsplit('}',1)[-1] in ('w','seg'))
   assert norm(htext)==norm(r['hebrew']['text']),key
   g=r['swete'];gref=g.get('displayed_reference',g.get('native_reference'));assert gref not in greeks
   greeks[gref]=g['text'];assert gv[gref]==g['text'] and sha(g['text'].encode())==g['sha256'],key
   assert sha(r['hebrew']['text'].encode())==r['hebrew']['sha256'],key
   assert sha(r['candidate'].encode())==r['candidate_sha256'] and r['status'] in ('P','O') and r['release']=='BLOCKED',key
   by[x]=r
  assert len(hv)==len(d['decisions']) and len(gv)==len(d['decisions'])
  segments.append({'checkpoint':d['checkpoint'],'file':seg['file'],'sha256':seg['sha256'],'source_files':len(d['source_sha256']),'metrics':d['metrics']})
 assert ['Lev.'+x for x in by]==list(base['verse_index']) and len(greeks)==len(by)==859
 if parent:
  vv={x.attrib['osisID']:shape(x) for x in ET.parse(parent).getroot().findall('.//{*}verse')}
  assert vv==source_verse_shapes
 families=[]
 for name,note,anchors in FAMILIES:
  rr=[]
  for x,h in anchors:
   a=by[x];assert norm(h) in norm(a['hebrew']['text']),(name,x,h,a['hebrew']['text'])
   rr.append({'reference':a['reference'],'hebrew_anchor':h,'hebrew_sha256':a['hebrew']['sha256'],'swete_sha256':a['swete']['sha256']})
  families.append({'family':name,'scope':note,'evidence':rr})
 formal=[]
 refs=["5.16 5.24 22.14 27.13 27.31","5.11 5.13","1.4 2.2 5.11 5.13","8.15 16.16 17.11","10.10 21.22 21.23","15.7 22.6 22.7","14.8 16.2","12.8 27.8","16.29 24.22 25.41 25.54","26.14 26.18 26.44","19.34 25.28 25.30"]
 module=ROOT/'formal/BookReconciliation.lean';names=re.findall(r'^theorem (\w+)',module.read_text(),re.M)
 assert len(names)==len(refs)
 for n,rs in zip(names,refs):
  formal.append({'theorem':n,'sources':[{'reference':by[x]['reference'],'hebrew_sha256':by[x]['hebrew']['sha256'],'swete_sha256':by[x]['swete']['sha256']} for x in rs.split()],'scope':'Cross-module composition from specified existing models; matched numeric or boolean structure does not identify all textual procedures.'})
 overlay=[];preview=[]
 for x,a in by.items():
  new=a['candidate'];revs=REVISIONS.get(x,[])
  for old,repl,anchor,count in revs:
   assert norm(anchor) in norm(a['hebrew']['text']),(x,anchor)
   assert new.count(old)==count,(x,old,new)
   new=new.replace(old,repl)
  if revs:overlay.append({'reference':a['reference'],'prior_candidate':a['candidate'],'prior_sha256':a['candidate_sha256'],'candidate':new,'candidate_sha256':sha(new.encode()),'changes':revs,'status':a['status'],'release':'BLOCKED'})
  preview.append({'reference':a['reference'],'candidate':new,'status':a['status']})
 assert len(overlay)==len(REVISIONS)
 return {'checkpoint':'078','base_checkpoint':'077','scope':'Book-level evidence replay and bounded terminology overlay; no unresolved witness or classification promoted.','base_sha256':BASE_SHA,'segments':segments,'metrics':{'native_verses':len(by),'unique_swete_rows':len(greeks),'source_files_rehashed':source_files,'bounded_open_carried':sum(a['status']=='O' for a in by.values()),'reversible_verse_overlays':len(overlay),'semantic_families':len(families),'semantic_anchors':sum(len(f['evidence']) for f in families),'cross_module_theorems':len(formal)},'families':families,'formal_module_sha256':sha(module.read_bytes()),'formal_mapping':formal,'overlay':overlay,'open_register':[{'reference':a['reference'],'basis_and_alternatives':a['basis_and_alternatives'],'candidate_sha256':a['candidate_sha256']} for a in by.values() if a['status']=='O'],'preview':preview,'release':'BLOCKED'}
def render(d):
 out=['# Leviticus — reconciliation preview (checkpoint 078)','','Original ledgers remain immutable. ‡ = bounded-open.',''];last=''
 for r in d['preview']:
  _,c,v=r['reference'].split('.')
  if c!=last:out.extend(['## Leviticus '+c,'']);last=c
  out.extend(['**'+v+('‡' if r['status']=='O' else '')+'** '+r['candidate'],''])
 return '\n'.join(out)
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--parent',type=Path);a=p.parse_args()
 d=generate(a.parent)
 for f,t in [(OUT,dump(d)),(DRAFT,render(d))]:
  if a.check:assert f.read_text()==t,f
  else:f.write_text(t)
 print(d['metrics'])
