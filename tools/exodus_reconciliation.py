"""Immutable checkpoint 056–068 reconciliation, original full-corpus order, explicit overlay."""
import argparse,csv,hashlib,json,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'sources/exodus-reconciliation'
OUT=ROOT/'evidence/exodus-reconciliation.json'
DRAFT=ROOT/'translation/exodus-reconciliation-preview.md'
MANIFEST=SOURCE/'baseline.json'
EXPECTED_PARENT={'hebrew':'cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd','swete':'6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9'}
COUNTS=[22,25,22,31,23,30,29,28,35,29,10,51,22,31,27,36,16,27,25,26,37,30,33,18,40,37,21,43,46,38,18,35,23,35,35,38,29,31,43,38]
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(o):return json.dumps(o,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def csvrows(b):return list(csv.DictReader(b.decode().splitlines(),delimiter='\t'))
def ref(r):return r['chapter']+'.'+r['verse']
def load_base(base):
 m=json.loads(MANIFEST.read_text());assert len(m)==13
 decisions={};source_bytes={'hebrew':{},'swete':{}};order={'hebrew':[],'swete':[]};chapter_ledgers=[]
 for item in m:
  p=base/item['path'];b=p.read_bytes();assert sha(b)==item['sha256'],p
  d=json.loads(b);assert d['checkpoint']==item['checkpoint'] and d['release']=='BLOCKED'
  source=base/Path(d['source_registry']).parent
  names=list(d['source_sha256'])
  for n,h in d['source_sha256'].items():assert sha((source/n).read_bytes())==h,(source,n)
  pairs={}
  for k,n in zip(('hebrew','swete'),names[:2]):
   s=(source/n).read_bytes();lines=s.splitlines(keepends=True);rr=csvrows(s)
   assert lines[0]==b'chapter\tverse\ttext\n'
   assert len(lines)==len(rr)+1
   pairs[k]={ref(x):x['text'] for x in rr}
   for row,line in zip(rr,lines[1:]):
    x=ref(row);assert x not in source_bytes[k],(k,x)
    source_bytes[k][x]=line;order[k].append(x)
  chapter_ledgers.append({'checkpoint':d['checkpoint'],'ledger':item['path'],'sha256':item['sha256'],'metrics':d['metrics']})
  for r in d['decisions']:
   x=r['reference'].removeprefix('Exod.');assert x not in decisions
   assert r['hebrew']['native_reference']==x and r['hebrew']['text']==pairs['hebrew'][x]
   for k in ('hebrew','swete'):
    a=r[k]
    if a['text'] is not None:assert a['text']==pairs[k][a['native_reference']] and sha(a['text'].encode())==a['sha256'],(x,k)
   assert sha(r['candidate'].encode())==r['candidate_sha256'] and r['status'] in ('P','O') and r['release']=='BLOCKED'
   decisions[x]=r
 expected=[f'{c}.{v}' for c,n in enumerate(COUNTS,1) for v in range(1,n+1)]
 assert list(decisions)==expected and len(expected)==1213
 assert order['hebrew']==expected
 native=(SOURCE/'swete-native-order.txt').read_text().splitlines()
 assert len(native)==len(set(native))==1165 and set(native)==set(order['swete'])
 # The previous chapter slices preserve relative order but not full-corpus interleaving.
 for k,refs in [('hebrew',expected),('swete',native)]:
  reconstructed=b'chapter\tverse\ttext\n'+b''.join(source_bytes[k][x] for x in refs)
  assert sha(reconstructed)==EXPECTED_PARENT[k],(k,sha(reconstructed))
 primary=[r['swete']['native_reference'] for r in decisions.values() if r['swete']['text'] is not None]
 assert len(primary)==len(set(primary))==1161
 supplements=[x for x in native if x not in primary];assert set(supplements)=={'25.34b','38.20b','39.1b','39.40b'}
 return decisions,native,order['swete'],chapter_ledgers,supplements
# Explicit reversible substitutions only; no historical decision overwritten.
REVISIONS={}
for r in ['10.25','18.12','20.24','24.5','31.9','32.6','35.16']:
 REVISIONS[r]=[('burnt offering','ascending offering','olah')]
for r in ['25.17','25.18','25.19','25.20','25.21','25.22','26.34','30.6']:
 REVISIONS[r]=[('kapporet','atonement-cover','kapporet')]
for r in ['31.7','35.12']:REVISIONS[r]=[('atonement cover','atonement-cover','kapporet')]
REVISIONS['32.6'].append(('fellowship offerings','well-being offerings','shelamim'))
# Named comparisons, with exact Hebrew diagnostic anchors; not a token census.
FAMILIES=[
 ('nephesh','Context distinguishes countable person, endangered life, appetite and experience; no uniform metaphysical gloss.', [('1.5','נפש'),('4.19','נפשך'),('15.9','נפשי'),('21.23','נפש תחת נפש'),('23.9','נפש הגר'),('30.12','נפשו')]),
 ('ruach','Wind, breath, disposition, and divine enabling of crafts remain context-specific.', [('6.9','רוח'),('10.13','רוח קדים'),('14.21','רוח קדים'),('15.10','ברוחך'),('28.3','רוח חכמה'),('31.3','רוח אלהים'),('35.31','רוח אלהים')]),
 ('hardening','Preserve three roots and attributed subjects, including divine and human agency; prediction does not erase agency.', [('4.21','אחזק'),('7.3','אקשה'),('8.11','והכבד'),('9.12','ויחזק'),('10.1','הכבדתי'),('14.8','ויחזק')]),
 ('atonement','Ransom, altar purification, life-related census atonement, and Moses’ tentative intercession are distinct. Kapporet is an object.', [('21.30','כפר'),('25.17','כפרת'),('29.36','כפרים'),('30.12','כפר נפשו'),('30.16','לכפר'),('32.30','אכפרה'),('37.6','כפרת')]),
 ('offerings','Ascending offering is a consistent candidate for olah; grain offering for cultic minchah; well-being offering for shelamim. No equivalence of the procedures.', [('20.24','עלתיך'),('24.5','עלת'),('24.5','שלמים'),('30.9','עלה ומנחה'),('32.6','שלמים'),('40.29','העלה ואת המנחה')]),
 ('presence','Dwelling promise and observed presence do not imply unrestricted entry; departure requires lifting.', [('25.8','ושכנתי בתוכם'),('29.45','ושכנתי'),('33.14','פני ילכו'),('40.34','וכבוד יהוה מלא'),('40.35','ולא יכל משה לבוא'),('40.37','ולא יסעו')]),
 ('sanctity','Spatial holy of holies and intensive most holy apply in different constructions; keep scope and persons/objects distinct.', [('26.33','קדש הקדשים'),('29.37','קדש קדשים'),('30.10','קדש קדשים'),('40.10','קדש קדשים')]),
 ('covenant','Blood of covenant, written words, renewed covenant, exclusive worship, graciousness and non-clearance remain distinguishable.', [('24.8','דם הברית'),('34.7','ונקה לא ינקה'),('34.10','כרת ברית'),('34.27','כרתי אתך ברית')]),
 ('work','Requirements, voluntary contribution, surplus stop, completed work, inspection and blessing remain staged.', [('25.9','תבנית'),('35.5','נדיב לבו'),('36.6','ויכלא'),('36.7','והותר'),('39.32','ותכל'),('39.43','וירא משה'),('40.33','ויכל משה')]),
 ('census_and_variants','Preserve edition totals separately: gold 730 vs 720, bronze 2400 vs 1500, court 15 vs 150; silver arithmetic reconciles.', [('38.15','חמש עשרה'),('38.24','שבע מאות ושלשים'),('38.25','מאת ככר'),('38.26','מחצית השקל'),('38.29','אלפים וארבע מאות')]),
 ('priesthood','Generational terms are preserved without deciding later priesthood semantics in Exodus.', [('28.1','לכהנו לי'),('29.9','לחקת עולם'),('40.15','לכהנת עולם לדרתם')]),
 ('veil','Moses’ literal sequence of speaking, covering and uncovering stays distinct from Paul’s later interpretation.', [('34.29','קרן עור פניו'),('34.33','מסוה'),('34.34','יסיר'),('34.35','מסוה')])]
def reception(base):
 import xml.etree.ElementTree as ET
 p=SOURCE/'Nestle1904-2Cor3-7-18.xml';assert sha(p.read_bytes())=='9477ecee9fee0fab127ccc129dcd4330201b3978cdb4ebf611b88c68c1cb8ad2'
 groups={}
 for w in ET.parse(p).getroot():
  a,ordinal=w.attrib['osisId'].split('!');i=int(a.split('.')[-1])
  arr=groups.setdefault(i,[]);assert int(ordinal)==len(arr)+1;arr.append(w.text)
 assert list(groups)==list(range(7,19))
 old=(base/'sources/exodus-renewal/Greek-2Cor3-14-18.txt').read_text().splitlines()
 for l in old:
  a,b=l.split(' ',1);i=int(a[-2:]);assert norm(b)==norm(' '.join(groups[i]))
 return {'source':'biblicalhumanities/Nestle1904 xml/08-2corinthians.xml','parent_git_blob':'d5eed8e4a5b963076bba3bc8632160c25a8b4f45','new_verses':7,'overlap_verses':5,'rows':[{'reference':f'2 Cor 3:{i}','words':w,'text':' '.join(w)} for i,w in groups.items()],'interpretation':'3:7–13 recovers ministry, condemnation/righteousness, passing and remaining glory, and veil purpose in Paul’s discourse. Exodus 34:29–35 reports Moses’ physical veil actions; Paul supplies a later interpretation, not missing wording in Exodus.'}
def generate(base=ROOT):
 ds,native,slice_order,ledgers,supp=load_base(base)
 rows=[];overlay=[];family=[]
 for x,r in ds.items():
  c=r['candidate']
  for old,new,term in REVISIONS.get(x,[]):
   assert old in c,(x,old);original=c;c=c.replace(old,new)
   overlay.append({'reference':'Exod.'+x,'family':term,'old_fragment':old,'new_fragment':new,'before':original,'after':c,'old_candidate_sha256':r['candidate_sha256'],'hebrew_sha256':r['hebrew']['sha256'],'status':r['status'],'release':'BLOCKED'})
  rows.append({'reference':'Exod.'+x,'status':r['status'],'candidate_sha256':r['candidate_sha256'],'reconciled_sha256':sha(c.encode()),'swete_native_reference':r['swete']['native_reference'],'candidate':c,'release':'BLOCKED'})
 for name,note,anchors in FAMILIES:
  checks=[]
  for x,a in anchors:
   assert norm(a) in norm(ds[x]['hebrew']['text']),(name,x,a,ds[x]['hebrew']['text'])
   checks.append({'reference':'Exod.'+x,'anchor':a,'hebrew_sha256':ds[x]['hebrew']['sha256'],'swete_native_reference':ds[x]['swete']['native_reference'],'swete_sha256':ds[x]['swete'].get('sha256')})
  family.append({'family':name,'decision':note,'checks':checks})
 return {'checkpoint':'069','base_checkpoint':'068','baseline_ledgers':ledgers,'parent_sha256':EXPECTED_PARENT,'metrics':{'chapters':40,'draft_verses':len(rows),'bounded_open':sum(r['status']=='O' for r in rows),'swete_rows':len(native),'primary_pairs':1161,'without_distinct_primary':52,'supplemental':4,'revision_operations':len(overlay),'revised_verses':len(REVISIONS),'family_groups':len(family),'family_checks':sum(len(f['checks']) for f in family),'new_reception_verses':7},'native_swete_order':native,'chapter_slice_order_differs':native!=slice_order,'cross_chapter_interleaving':{'after_36.7':native[native.index('36.7')+1:native.index('36.8')],'after_36.38_before_36.34,36b':native[native.index('36.38')+1:native.index('36.34,36b')]},'supplemental_native_labels':supp,'lexical_families':family,'overlay':overlay,'reception':reception(base),'decisions':rows,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# JCS Exodus 1–40 — reconciliation preview','','Checkpoint 069: exact source alignment and reversible lexical overlay. ‡ remains bounded-open.','']
 last=''
 for r in d['decisions']:
  _,c,v=r['reference'].split('.')
  if c!=last:out.extend(['## Exodus '+c,'']);last=c
  out.extend(['**'+v+('‡' if r['status']=='O' else '')+'** '+r['candidate'],''])
 return '\n'.join(out)
def main():
 p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,default=ROOT);p.add_argument('--check',action='store_true');a=p.parse_args();d=generate(a.baseline)
 for f,s in [(OUT,dump(d)),(DRAFT,render(d))]:
  if a.check:assert f.read_text()==s,f
  else:f.write_text(s)
 print(d['metrics'])
if __name__=='__main__':main()
