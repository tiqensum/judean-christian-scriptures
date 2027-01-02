"""Numbers reconciliation: immutable witness ledgers, reversible editorial overlay."""
import json,csv,re,hashlib,unicodedata,xml.etree.ElementTree as ET,subprocess,argparse
from pathlib import Path
from collections import defaultdict,Counter
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence/numbers-reconciliation.json';DRAFT=ROOT/'translation/numbers-reconciliation-preview.md'
COUNTS=[54,34,51,49,31,27,89,26,23,36,35,16,33,45,41,35,28,32,22,29,35,41,30,25,19,65,23,31,39,17,54,42,56,29,34,13]
PARENT_BLOB='15339e5a99c7900cf37810f8d6d7f18c59ad0aa0'
PINS=[
('census-camp-levites','a053cffb81be13822f477d8a265f281aa8247de49d607f898a24bb7165076a39'),
('sanctuary-restitution-nazirite','46833945b3c4011fed75be5bf80b3e017336853207dd436feaa1a9387f3119b1'),
('dedication-consecration-guidance','120ba8bf4fced3178beb0c746c8130d54e073bef9d4e5925cac02c006e499091'),
('signals-spirit-prophecy','375ba49a59133e97ecea0c45c2fc6d500107d3e7f6cd65abbe2e318fd957a253'),
('witness-intercession-accountability','2bb64db49387631da56bfa210ed31bdfe4b0f1090ac77782f7e83522faeaf9ce'),
('authority-mediation-inheritance','7c9be12e6f2f86335e86278f0ae2a76422f1b188c8fc805a65c830296f9ffa82'),
('purification-meribah-serpent','7db7b764aa56d1fbd0cabf4acfbf3b65b018dda14239e22d98b92e3ec95050aa'),
('balaam-blessing-oracles','d162afb97ab8905180e0889aab0eb6af5f8b9bc9a6b155a9a05923aec3a31050'),
('peor-census-succession','3cbfecf62dec105449713e7e08c65297d9ac6f85c629d772cbb4be433f5226c2'),
('appointed-offerings-vows','2b942a2b40694e819c9c0679f38a40a5525131273f3f6ef5bf3f967ab9b03e20'),
('accountability-inheritance-journey','60f7552f0f08cf87f2db7b8bf0403748871bfe456febb094b51b2c6fad1a312a'),
('boundaries-refuge-inheritance','af67853c6fe354596cfbca2501e1aa0f4991cd2cbca9624cc8fa2de95919266c')]
CROSS=[
('exodus-priesthood.json','7f605eaaab685fdab29b394599a50ff8ceb91aedc9e4fa60e8e0ec64c6130e17','Exod.29.9 Exod.29.35 Exod.29.44'),
('leviticus-atonement.json','5a9528a15585be65de18076c5355b7706127a035bafbce451a98a26fa83b6bf2','Lev.16.16 Lev.17.11 Lev.18.25 Lev.18.28'),
('leviticus-holiness-justice.json','741363707021bf020110209d656b662fa5cb5165048f22b9126d0217e1393e34','Lev.19.15 Lev.19.34'),
('leviticus-jubilee-covenant.json','a628b6913c23bf0c57e456d4057038aa928a444d77b36d982ee8958ad0f40a14','Lev.25.10 Lev.25.23 Lev.25.32 Lev.25.33 Lev.25.34'),
('genesis-04-ledger.json','9cea15b12a6b1f6a302a4743293493c599c981f3021b65b2de245a3f0cea4149',''),
('genesis-09-ledger.json','418d5fdd65bac00f4af5beeab0ef86464aed204ce121a955fa428a44ae38694b',''),
('leviticus-reconciliation.json','cda41f442704b4de7b0e0ebb0c68cfc47e06fa140abbecfb5d5ae6265c2ddc49','')]
FAMILIES=[
('census-boundary-allotment','Counting for military service, dedication and land allocation use different memberships and purposes. Lot and relative size both named; nine-and-half plus two-and-half retain total twelve units. No new allotment algorithm.','1.46 2.32 3.39 7.84 26.51 26.53 26.54 26.55 26.56 32.33 33.54 34.13 34.14 34.15 35.8'),
('role-mediated-authority','Public leadership, priestly inquiry, Levite custody, congregation judgment and named kinsman are distinguishable assignments. Shared holiness does not automatically license each role. Levite cities are taken from other inheritances without contradicting the denied tribal portion.','3.6 3.10 4.15 8.19 10.8 16.3 17.5 18.7 18.20 18.21 20.28 27.18 27.21 31.29 31.30 34.17 35.2 35.12 35.24'),
('nephesh-context','Nephesh denotes persons, life, appetite/self or corpse contextually. No fixed metaphysical gloss or inference of intrinsic immortality.','6.6 11.6 19.11 23.10 29.7 30.3 31.35 31.50 35.11 35.30 35.31'),
('ruach-context','Shared lexical root does not identify all contextual effects: elder prophecy, different disposition, wind, named leadership qualification and divine relation to spirits.','11.25 11.26 11.31 14.24 16.22 24.2 27.16 27.18'),
('atonement-and-ransom','Named ritual reparation, atonement, forgiveness, removal of pollution, and ransom are related but not interchangeable. Kipper verb and kopher noun are retained in distinct judgments. Blood and land presence constrain the final passage without importing external theological axioms.','5.6 5.7 5.8 8.19 15.25 15.28 17.11 17.12 17.13 19.13 25.13 31.50 35.31 35.32 35.33 35.34'),
('accountability-and-testimony','Observation, interpretation, communal and individual wrongdoing, deterrence, intercession and actual judgment are separate. One witness fails numerical gate; plurality is not a verdict.','13.23 13.31 13.33 14.11 14.19 14.24 15.24 15.28 15.30 16.22 26.64 32.24 35.12 35.24 35.30'),
('purification-residence','Corpse contact, time-bound gates, washing and restored access are discrete named conditions. Resident comparability is textual within each statute.','5.2 5.3 6.9 19.9 19.11 19.12 19.13 19.19 19.20 31.19 31.23 31.24 35.15'),
('covenant-inheritance-retention','Named exceptions, descent and inheritance, tribal limits and choice within the father’s clan coexist. Both petitions are affirmed; no contradiction between the daughters’ entitlement and retention. Jubilee question is a particular petition, not a general repeal.','14.24 26.33 26.65 27.1 27.7 27.8 27.11 32.29 32.30 34.13 36.2 36.4 36.5 36.6 36.7 36.8 36.9 36.11 36.12'),
('calendar-vows','Calendar, alternative Passover appointment, offering categories and vow response conditions are distinguishable. Spoken obligation continues into the land grant.','6.2 9.3 9.10 9.11 28.16 29.1 29.7 30.3 30.16 32.24 33.3'),
('balaam-peor','The source report of constrained speech and blessing remains distinct from the explicit later internal attribution of Peor to Balaam; later reception is linked without reconstructing unwritten narrative.','22.12 23.6 24.2 24.13 25.1 25.3 25.9 25.13 31.8 31.16'),
('land-presence-refuge','Land pollution and divine indwelling, city refuge, adjudication and return after priestly death are separate constraints. No automatic equation with later reception of high priesthood.','5.3 19.13 19.20 35.2 35.4 35.5 35.6 35.8 35.11 35.12 35.15 35.24 35.25 35.28 35.30 35.31 35.32 35.33 35.34')]
DISCREPANCIES=[
('1.46','Swete first census components total 603650 against stated 603550; Hebrew components agree.'),
('2.32','Swete grand total agrees, but camp subtotals Ephraim/Dan retain divergence.'),
('4.3','Hebrew 30 and Swete 25 lower entry age for named service rolls; distinguish chapter 8 assignment.'),
('23.6','Greek spirit addition; preserve witness attribution.'),
('24.7','Hebrew Agag versus Greek Gog.'),
('24.17','Hebrew sceptre versus Greek human ruler expression.'),
('25.19','Hebrew 25:19 shares Greek 26:1 with Hebrew 26:1.'),
('26.51','Swete census component sum 570930 against stated 601730; preserve edition order and quantities.'),
('30.1','Hebrew 30:1 corresponds to Greek 29:40; following labels shift.'),
('30.16','Native pronoun alternatives, keep scoped.'),
('31.36','Swete party sheep 335500, Hebrew 337500; 2000 short relative to total.'),
('33.36','Greek extra departure and camp transition.'),
('34.4','Hebrew ketiv/qere and differing native place forms.'),
('35.4','Hebrew wall-outward 1000 cubits, Greek 2000; both give 2000 side measure in 35:5. Geometry unresolved.'),
('35.33','Hebrew land pollution and Greek murder-the-land wording.'),
('36.11','Daughters’ order differs across witnesses and from chapters 26–27; names retained by membership rather than ordinal.')]
FORMAL_REFS=['1.46 34.13 34.14 34.15','1.46 7.84 34.18','1.46 26.51','1.20 1.46','26.5 26.51','3.6 18.20 18.21 35.2 35.7','3.10 16.3 18.7','27.18 27.21 34.17','20.28 27.21','35.12 35.24','27.7 27.8 36.12','26.33 27.1 36.11','26.53 26.54 26.55 33.54','28.16 33.3','30.3 30.16 32.24','6.9 12.14 31.19','13.30 14.6 26.65','24.2 25.3 31.16','19.10 35.15','33.36 36.11']
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def dump(o):return json.dumps(o,ensure_ascii=False,indent=2)+'\n'
def rows(p):return list(csv.DictReader(p.read_text().splitlines(),delimiter='\t'))
def shape(x):return (x.tag,sorted(x.attrib.items()),(x.text or '').strip(),[(shape(c),(c.tail or '').strip()) for c in x])
def generate(parent=None):
 by={};segments=[];source_verse_shapes={};greeks={};gmap=defaultdict(list);source_files=0;nt={};nt_occurrences=0;metrics=Counter()
 for i,(slug,pin) in enumerate(PINS,78):
  f=ROOT/'evidence'/('numbers-'+slug+'.json');assert sha(f.read_bytes())==pin,f
  d=json.loads(f.read_text());assert int(d['checkpoint'])==i
  s=ROOT/Path(d['source_registry']).parent
  for n,h in d['source_sha256'].items():assert sha((s/n).read_bytes())==h,(s,n);source_files+=1
  hx=next(n for n in d['source_sha256'] if n.startswith('OSHB-'))
  gx=next(n for n in d['source_sha256'] if n.startswith('Swete-'))
  hv={x.attrib['osisID']:x for x in ET.parse(s/hx).getroot().findall('.//{*}verse')}
  gv={r['chapter']+'.'+r['verse']:r['text'] for r in rows(s/gx)}
  used=set()
  for r in d['decisions']:
   key=r['reference'];x=key.removeprefix('Num.');assert key not in source_verse_shapes
   h=hv[key];source_verse_shapes[key]=shape(h)
   htext=' '.join(''.join(t.itertext()).replace('/','') for t in h if t.tag.rsplit('}',1)[-1] in ('w','seg'))
   assert norm(htext)==norm(r['hebrew']['text']),key
   g=r['swete'];gref=g.get('displayed_reference',g.get('native_reference'));used.add(gref)
   if gref in greeks:assert greeks[gref]==g['text'],gref
   greeks[gref]=g['text'];gmap[gref].append(key)
   assert gv[gref]==g['text'] and sha(g['text'].encode())==g['sha256'],key
   assert sha(r['hebrew']['text'].encode())==r['hebrew']['sha256'],key
   assert sha(r['candidate'].encode())==r['candidate_sha256'] and r['status'] in ('P','O') and r['release']=='BLOCKED',key
   by[x]=r
  assert len(hv)==len(d['decisions']) and used==set(gv),(slug,used^set(gv))
  for ref,tokens in d['reception_witnesses'].items():
   nt_occurrences+=1
   if ref in nt:assert nt[ref]==tokens,(ref,slug)
   nt[ref]=tokens
  metrics.update(d['metrics'])
  segments.append({'checkpoint':d['checkpoint'],'file':str(f.relative_to(ROOT)),'sha256':pin,'source_files':len(d['source_sha256']),'metrics':d['metrics']})
 expected=[f'{c}.{v}' for c,n in enumerate(COUNTS,1) for v in range(1,n+1)]
 assert list(by)==expected and len(greeks)==1288 and len(by)==1289
 assert {k:v for k,v in gmap.items() if len(v)>1}=={'26.1':['Num.25.19','Num.26.1']}
 if parent:
  assert subprocess.check_output(['git','hash-object',str(parent)],text=True).strip()==PARENT_BLOB
  vv={x.attrib['osisID']:shape(x) for x in ET.parse(parent).getroot().findall('.//{*}verse')}
  assert vv==source_verse_shapes
 def ev(x):
  a=by[x];return {'reference':a['reference'],'hebrew_sha256':a['hebrew']['sha256'],'swete_sha256':a['swete']['sha256'],'swete_displayed_reference':a['swete'].get('displayed_reference',a['swete'].get('native_reference'))}
 families=[{'family':name,'scope':note,'evidence':[ev(x) for x in refs.split()]} for name,note,refs in FAMILIES]
 # For contextual lexical families, expose exact morphHB tokens rather than impose one gloss.
 for family,lemmas in [('nephesh-context',['5315']),('ruach-context',['7307']),('atonement-and-ransom',['3722 a','3724 a','3724 b','3724'])]:
  f=next(x for x in families if x['family']==family)
  for item in f['evidence']:
   row=by[item['reference'].removeprefix('Num.')]
   item['lexical_tokens']=[t for t in row['hebrew']['tokens'] if set(t.get('lemma','').split('/'))&set(lemmas)]
 cross=[]
 for file,pin,refs in CROSS:
  f=ROOT/'evidence'/file;assert sha(f.read_bytes())==pin
  d=json.loads(f.read_text());e=[]
  for ref in refs.split():
   a=next(r for r in d['decisions'] if r['reference']==ref)
   e.append({'reference':ref,'hebrew_sha256':a['hebrew']['sha256'],'swete_sha256':a['swete']['sha256']})
  cross.append({'file':str(f.relative_to(ROOT)),'sha256':pin,'witnesses':e,'scope':'Reference custody only; distinct literary and legal contexts retained.'})
 module=ROOT/'formal/NumbersBookReconciliation.lean';names=re.findall(r'^theorem (\w+)',module.read_text(),re.M);assert len(names)==len(FORMAL_REFS)
 formal=[{'theorem':n,'sources':[ev(x) for x in refs.split()],'scope':'Composition of scoped prior projections; proof does not establish historical or external theological claims.'} for n,refs in zip(names,FORMAL_REFS)]
 overlay=[];preview=[];opens=[]
 # Reversible term harmonization only when the specific Hebrew lemma is attested.
 replacements=[('burnt offering','ascending offering','5930 a'),('peace offering','well-being offering','8002'),('sacrifice of fellowship','sacrifice of well-being','8002'),('fellowship sacrifice','well-being sacrifice','8002')]
 for x,a in by.items():
  new=a['candidate'];changes=[]
  for old,repl,lemma in replacements:
   tok=[t for t in a['hebrew']['tokens'] if lemma in t.get('lemma','').split('/')]
   if not tok:continue
   for o,n in [(old,repl),(old.capitalize(),repl.capitalize())]:
    count=new.count(o)
    if count:new=new.replace(o,n);changes.append({'old':o,'new':n,'count':count,'lemma':lemma,'witness_tokens':tok})
  if changes:overlay.append({**ev(x),'prior_candidate':a['candidate'],'prior_sha256':a['candidate_sha256'],'candidate':new,'candidate_sha256':sha(new.encode()),'changes':changes,'status':a['status'],'release':'BLOCKED'})
  if a['status']=='O':opens.append({**ev(x),'alternatives':a['basis_and_alternatives']})
  preview.append({'reference':a['reference'],'candidate':new,'status':a['status'],'candidate_sha256':sha(new.encode()),'release':'BLOCKED'})
 return {'checkpoint':'089','scope':'Numbers 1–36','parent_oshb_git_blob':PARENT_BLOB,'chapter_counts':COUNTS,'segments':segments,'metrics':{**metrics,'chapters':36,'source_files_rehashed':source_files,'distinct_greek_rows':len(greeks),'distinct_nt_reception_verses':len(nt),'nt_reception_occurrences':nt_occurrences,'reconciliation_theorems':len(formal),'overlay_verses':len(overlay),'families':len(families),'open_register':len(opens)},'native_alignment_duplicates':{k:v for k,v in gmap.items() if len(v)>1},'native_label_shifts':[{**ev(x),'hebrew_native':x} for x in by if ev(x)['swete_displayed_reference']!=x],'families':families,'cross_book_sources':cross,'discrepancies':[{**ev(x),'note':note} for x,note in DISCREPANCIES],'formal_module_sha256':sha(module.read_bytes()),'formal_mapping':formal,'overlay':overlay,'open_register':opens,'preview':preview,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 1–36','','Reconciled Hebrew-primary candidate preview; ‡ denotes preserved bounded-open decision. The original checkpoint ledgers remain immutable. Reversible term overlays are recorded in evidence/numbers-reconciliation.json.',''];last=''
 for a in d['preview']:
  _,c,v=a['reference'].split('.')
  if c!=last:out.extend(['## Numbers '+c,'']);last=c
  out.extend(['**'+v+('‡' if a['status']=='O' else '')+'** '+a['candidate'],''])
 return '\n'.join(out)
def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--parent',type=Path);a=p.parse_args();d=generate(a.parent)
 for f,t in [(OUT,dump(d)),(DRAFT,render(d))]:
  if a.check:assert f.read_text()==t,f
  else:f.write_text(t)
 print(d['metrics'])
if __name__=='__main__':main()
