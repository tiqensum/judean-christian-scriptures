"""Checkpoint 089: Numbers 34–36, boundaries, refuge, inheritance."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-boundaries-refuge-inheritance'
OUT=ROOT/'evidence/numbers-boundaries-refuge-inheritance.json'; DRAFT=ROOT/'translation/numbers-34-36-candidate.md'
PINS={'OSHB-Numbers-34-36.xml': 'dd1b60e292f6f4852338eafa8b0c4f31e8c6f131b54dec5d344f448d56470001', 'Swete-Numbers-34-36.tsv': '6926daaa1206af09547398c25d2d0c323d3f0778b9b72f9ca941c5047d08e6ed', 'Nestle1904-boundaries-refuge-inheritance-reception.xml': '24eb9eea5b9778fc740fb341f00e4d2bbd3d542a756ce38195238820f35698fa'}
EXPECTED=[f'{c}.{v}' for c,n in [(34,29),(35,34),(36,13)] for v in range(1,n+1)]
NT=['Matt.18.15', 'Matt.18.16', 'John.8.17', 'Acts.7.45', '2Cor.13.1', 'Gal.3.16', 'Gal.3.17', 'Gal.3.18', '1Tim.5.19', 'Heb.6.18', 'Heb.6.19', 'Heb.6.20', 'Heb.7.23', 'Heb.7.24', 'Heb.7.25', 'Heb.7.26', 'Heb.7.27', 'Heb.7.28', 'Heb.9.11', 'Heb.9.12', 'Heb.9.13', 'Heb.9.14', 'Heb.9.15', 'Heb.10.28', 'Heb.10.29']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-34-36.xml').getroot().findall('.//{*}verse'):
  ref=v.attrib['osisID'].removeprefix('Num.')
  tokens=[];pieces=[];variants=[]
  for w in v:
   k=w.tag.rsplit('}',1)[-1]
   if k in ('w','seg'):
    t=''.join(w.itertext());tokens.append({'kind':k,'text':t,**w.attrib});pieces.append(t.replace('/','') if k=='w' else t)
   elif k=='note':
    rs=[]
    for rdg in w.findall('.//{*}rdg'):
     rs.append({'attributes':rdg.attrib,'text':' '.join(''.join(x.itertext()) for x in rdg.findall('.//{*}w')),'words':[{'text':x.text,**x.attrib} for x in rdg.findall('.//{*}w')]})
    variants.append({'attributes':w.attrib,'catchword':w.findtext('{*}catchWord'), 'readings':rs,'xml':ET.tostring(w,encoding='unicode')})
  txt=' '.join(pieces).replace(' ־ ','־').replace(' ׃','׃')
  out[ref]={'native_reference':ref,'text':txt,'sha256':sha(txt.encode()),'tokens':tokens,'variant_notes':variants}
 assert list(out)==EXPECTED
 return out





GREEK_EXPECTED=EXPECTED
MAP={x:x for x in EXPECTED}
def registry():
 return {'checkpoint': '089', 'sources': [{'path': 'sources/numbers-boundaries-refuge-inheritance/OSHB-Numbers-34-36.xml', 'sha256': 'dd1b60e292f6f4852338eafa8b0c4f31e8c6f131b54dec5d344f448d56470001', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-boundaries-refuge-inheritance/Swete-Numbers-34-36.tsv', 'sha256': '6926daaa1206af09547398c25d2d0c323d3f0778b9b72f9ca941c5047d08e6ed', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/34.htm, 35.htm, 36.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-boundaries-refuge-inheritance/Nestle1904-boundaries-refuge-inheritance-reception.xml', 'sha256': '24eb9eea5b9778fc740fb341f00e4d2bbd3d542a756ce38195238820f35698fa', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/01-matthew.xml': '06088037280bbaa43359d063424e735e6c13787c', 'xml/04-john.xml': '493035c724ab2df8c14aaf962d62161524c7460b', 'xml/05-acts.xml': 'cabe645b749a59b747bafef3a68d8380ed4d3744', 'xml/08-2corinthians.xml': 'd5eed8e4a5b963076bba3bc8632160c25a8b4f45', 'xml/09-galatians.xml': '0450f4684782d4d7d41132644107643da7052a98', 'xml/15-1timothy.xml': 'eec404995bfaed32ccdff553559354fdab59b4e4', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6'}}]}
CONTROLS=[['34.4', 'ועבר צנה', 'και παρελευσεται Εννακ', 'Native place forms.'], ['34.6', 'הים הגדול', 'η θαλασσα η μεγαλη', 'Western boundary.'], ['34.7', 'גבול צפון', 'προς βορραν', 'North.'], ['34.10', 'לגבול קדמה', 'τα ορια ανατολων', 'East.'], ['34.13', 'בגורל', 'μετα κληρου', 'Lot.'], ['34.13', 'לתשעת המטות וחצי המטה', 'ταις εννεα φυλαις και τω ημισει φυλης Μανασση', 'Nine and half; Greek explicit Manasseh.'], ['34.15', 'שני המטות וחצי המטה', 'δυο φυλαι και ημισυ φυλης', 'Two and half.'], ['34.15', 'קדמה מזרחה', 'απο νοτου κατ ανατολας', 'Greek adds south.'], ['34.17', 'אלעזר הכהן ויהושע בן נון', 'Ελεαζαρ ο ιερευς και Ιησους ο του Ναυη', 'Two overall named officials.'], ['34.18', 'נשיא אחד נשיא אחד ממטה', 'αρχοντα ενα εκ φυλης', 'Representative.'], ['34.20', 'שמואל בן עמיהוד', 'Σαλαμιηλ υιος Σεμιουδ', 'Native name divergence.'], ['34.23', 'חניאל בן אפד', 'Ανειηλ υιος Σουφι', 'Native name divergence.'], ['34.28', 'פדהאל בן עמיהוד', 'Φαδαηλ υιος Βενιαμειουδ', 'Native name divergence.'], ['35.2', 'מנחלת אחזתם ערים לשבת', 'απο των κληρων κατασχεσεως αυτων πολεις κατοικειν', 'Cities out of inheritance.'], ['35.4', 'מקיר העיר וחוצה אלף אמה סביב', 'απο τειχους της πολεως και εξω δισχιλιους πηχεις κυκλω', '1000 vs 2000.'], ['35.5', 'אלפים באמה', 'δισχιλιους πηχεις', 'Shared side measure.'], ['35.5', 'והעיר בתוך', 'και η πολις μεσον', 'City in middle.'], ['35.6', 'שש ערי המקלט', 'τας εξ πολεις των φυγαδευτηριων', 'Six refuge.'], ['35.6', 'ארבעים ושתים עיר', 'τεσσερακοντα και δυο πολεις', '42 others.'], ['35.7', 'ארבעים ושמנה עיר', 'τεσσερακοντα και οκτω πολεις', '48.'], ['35.8', 'מאת הרב תרבו ומאת המעט תמעיטו', 'απο των τα πολλα πολλα και απο των ελαττονων ελαττω', 'Proportional city assignment.'], ['35.11', 'מכה נפש בשגגה', 'παταξας ψυχην ακουσιως', 'Inadvertent striking.'], ['35.12', 'מקלט מגאל', 'φυγαδευτηρια απο αγχιστευοντος το αιμα', 'Protection from goel.'], ['35.12', 'עד עמדו לפני העדה למשפט', 'εως αν στη εναντι της συναγωγης εις κρισιν', 'Until judgment.'], ['35.14', 'שלש הערים תתנו מעבר לירדן', 'τρεις πολεις δωσετε περαν του Ιορδανου', 'Three other side.'], ['35.14', 'שלש הערים תתנו בארץ כנען', 'τρεις πολεις δωσετε εν τη γη Χανααν', 'Three in Canaan.'], ['35.15', 'לבני ישראל ולגר ולתושב', 'τοις υιοις Ισραηλ και τω προσηλυτω τω παροικω', 'Named residence categories.'], ['35.20', 'בשנאה', 'δι εχθραν', 'Hatred.'], ['35.22', 'בלא איבה', 'ου δι εχθραν', 'Without enmity.'], ['35.23', 'ולא מבקש רעתו', 'ουδε ζητων κακοποιησαι αυτον', 'No seeking harm.'], ['35.24', 'ושפטו העדה', 'και κρινει η συναγωγη', 'Congregation judges.'], ['35.25', 'עד מות הכהן הגדל', 'εως αν αποθανη ο ιερευς ο μεγας', 'Until high priest death.'], ['35.28', 'ואחרי מות הכהן הגדל ישוב', 'μετα το αποθανειν τον ιερεα τον μεγαν επαναστραφησεται', 'Return condition.'], ['35.30', 'ועד אחד לא יענה', 'και μαρτυς εις ου μαρτυρησει', 'One witness insufficient.'], ['35.31', 'ולא תקחו כפר', 'και ου λημψεσθε λυτρα', 'First ransom prohibition.'], ['35.32', 'ולא תקחו כפר', 'ου λημψεσθε λυτρα', 'Second ransom prohibition.'], ['35.33', 'ולארץ לא יכפר', 'και ουκ εξιλασθησεται η γη', 'Atonement verb.'], ['35.33', 'כי הדם הוא יחניף את הארץ', 'το γαρ αιμα τουτο φονοκτονει την γην', 'Pollute vs murder land.'], ['35.34', 'שכן בתוך בני ישראל', 'κατασκηνων εν μεσω των υιων Ισραηλ', 'Presence.'], ['36.2', 'נחלת צלפחד אחינו לבנתיו', 'την κληρονομιαν Σαλπααδ του αδελφου ημων ταις θυγατρασιν αυτου', 'Daughters entitlement.'], ['36.4', 'ואם יהיה היבל', 'εαν δε γενηται η αφεσις', 'Jubilee concern.'], ['36.5', 'כן מטה בני יוסף דברים', 'Ουτως φυλη υιων Ιωσηφ λεγουσιν', 'Petition approval.'], ['36.6', 'לטוב בעיניהם תהיינה לנשים', 'Ου αρεσκει εναντιον αυτων εστωσαν γυναικες', 'Choice.'], ['36.6', 'אך למשפחת מטה אביהם', 'πλην εκ του δημου του πατρος αυτων', 'Clan constraint.'], ['36.7', 'ולא תסב נחלה', 'και ουχι περιστραφησεται κληρονομια', 'No tribal transfer.'], ['36.8', 'כל בת ירשת נחלה', 'πασα θυγατηρ αγχιστευουσα κληρονομιαν', 'Inheriting daughter scope.'], ['36.11', 'מחלה תרצה וחגלה ומלכה ונעה', 'Θερσα και Εγλα και Μελχα και Νουα και Μααλα', 'Same daughters, distinct order.'], ['36.12', 'ותהי נחלתן', 'και εγενετο η κληρονομια αυτων', 'Inheritance retained.']]
PRIOR={'numbers-peor-census-succession.json': ('3cbfecf62dec105449713e7e08c65297d9ac6f85c629d772cbb4be433f5226c2', ['Num.26.33', 'Num.26.53', 'Num.26.54', 'Num.26.55', 'Num.27.1', 'Num.27.7', 'Num.27.8', 'Num.27.11', 'Num.27.18', 'Num.27.21']), 'numbers-authority-mediation-inheritance.json': ('7c9be12e6f2f86335e86278f0ae2a76422f1b188c8fc805a65c830296f9ffa82', ['Num.18.20', 'Num.18.21', 'Num.18.24']), 'numbers-accountability-inheritance-journey.json': ('60f7552f0f08cf87f2db7b8bf0403748871bfe456febb094b51b2c6fad1a312a', ['Num.32.28', 'Num.32.29', 'Num.32.30', 'Num.32.33', 'Num.33.54']), 'numbers-purification-meribah-serpent.json': ('7db7b764aa56d1fbd0cabf4acfbf3b65b018dda14239e22d98b92e3ec95050aa', ['Num.19.11', 'Num.19.13', 'Num.19.20', 'Num.20.26', 'Num.20.28']), 'numbers-witness-intercession-accountability.json': ('2bb64db49387631da56bfa210ed31bdfe4b0f1090ac77782f7e83522faeaf9ce', ['Num.15.25', 'Num.15.27', 'Num.15.28', 'Num.15.30'])}
def prior_records():
 out={}
 for n,(pin,refs) in PRIOR.items():
  b=(ROOT/'evidence'/n).read_bytes();assert sha(b)==pin
  d=json.loads(b);rs=[]
  for ref in refs:
   r=next(x for x in d['decisions'] if x['reference']==ref)
   rs.append({'reference':ref,'hebrew_sha256':r['hebrew']['sha256'],'swete_sha256':r['swete']['sha256']})
  out[n]={'ledger':'evidence/'+n,'ledger_sha256':pin,'witnesses':rs}
 return out

def prior_evidence():
 p=prior_records();out={}
 for r in rows(S/'formal-map.tsv'):
  n=r['theorem'];ks=[]
  if any(x.startswith('34.') for x in r['references'].split()):ks=['numbers-peor-census-succession.json','numbers-accountability-inheritance-journey.json']
  if any(x.startswith('36.') for x in r['references'].split()):ks=['numbers-peor-census-succession.json']
  if n in ('refuge_plus_other','levite_city_total'):ks=['numbers-authority-mediation-inheritance.json']
  if n in ('before_priest_death_no_return','after_priest_death_return','pollution_and_dwelling'):ks=['numbers-purification-meribah-serpent.json']
  if 'case' in n or 'congregation' in n:ks=['numbers-witness-intercession-accountability.json']
  if ks:out[n]=[p[k] for k in ks]
 return out
def constraints(hb,gr):
 def ev(ref):return {'reference':'Num.'+ref,'hebrew_sha256':hb[ref]['sha256'],'swete_sha256':sha(gr[ref].encode())}
 def bind(ref,lemma):
  ts=[t for t in hb[ref]['tokens'] if lemma in t.get('lemma','').split('/')]
  assert ts,(ref,lemma)
  return {**ev(ref),'tokens':ts}
 return {'prior_witnesses':prior_records(),'allocation':{'west_half_units':19,'east_half_units':5,'total_half_units':24,'overall_officials':['Eleazar','Joshua'],'representatives':['Judah','Simeon','Benjamin','Dan','Manasseh','Ephraim','Zebulun','Issachar','Asher','Naphtali'],'witnesses':[ev('34.'+str(i)) for i in range(13,30)],'lot':bind('34.13','1486')},'cities':{'refuge':6,'other':42,'total':48,'east':3,'west':3,'wall_outward_hebrew':1000,'wall_outward_swete':2000,'shared_side_measure':2000,'geometry':'UNRESOLVED','witnesses':[ev('35.'+str(i)) for i in range(2,16)]},'judgment':{'prior_to_congregational_judgment':'protection','deliberate_and_inadvertent_distinct':True,'return_after_high_priest_death':True,'one_witness_insufficient':True,'plural_witnesses_not_automatic_verdict':True,'ransom_prohibitions':['guilty death','early return'],'nephesh':[bind(x,'5315') for x in ['35.11','35.15','35.30','35.31']],'ransom_noun':[ev('35.31'),ev('35.32')],'kipper_verb':ev('35.33'),'presence':ev('35.34'),'witnesses':[ev('35.'+str(i)) for i in range(11,35)]},'inheritance':{'hebrew_order':['Mahlah','Tirzah','Hoglah','Milcah','Noah'],'swete_order':['Tirzah','Hoglah','Milcah','Noah','Mahlah'],'earlier_order':['Mahlah','Noah','Hoglah','Milcah','Tirzah'],'choice_within_fathers_tribal_clan':True,'inheriting_daughters_scope':True,'inheritance_retained':True,'jubilee_petition_concern':True,'witnesses':[ev('36.'+str(i)) for i in range(1,14)]}}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-34-36.tsv');native_gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
 assert list(native_gr)==GREEK_EXPECTED and len(grows)==len(native_gr)
 gr={x:native_gr[MAP[x]] for x in EXPECTED}
 ds=rows(S/'decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[]
 for r in ds:
  x=r['reference'];assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Num.'+x,'hebrew':hb[x],'swete':{'displayed_reference':MAP[x],'text':gr[x],'sha256':sha(gr[x].encode())},'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})

 controls=[]
 for x,h,g,note in CONTROLS:
  assert norm(h) in norm(hb[x]['text']) and norm(g) in norm(gr[x]),(x,h,g,hb[x]['text'],gr[x])
  controls.append({'reference':'Num.'+x,'hebrew_anchor':h,'swete_anchor':g,'note':note,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())})
 def evidence(x):return {'reference':'Num.'+x,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())}
 formal=[];prior=prior_evidence()
 for r in rows(S/'formal-map.tsv'):
  refs=r['references'].split()
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped named textual categories and arithmetic; no inferred modern or universal enactment.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/BoundariesRefugeInheritance.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-boundaries-refuge-inheritance-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Heb.6.18', 'καταφυγοντες'), ('Heb.6.20', 'αρχιερευς'), ('Heb.7.24', 'ιερωσυνην'), ('Heb.10.28', 'μαρτυσιν'), ('Matt.18.16', 'μαρτυρων'), ('John.8.17', 'μαρτυρια'), ('Gal.3.18', 'κληρονομια')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'089','base_checkpoint':'088','book':'Numbers','source_registry':'sources/numbers-boundaries-refuge-inheritance/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(native_gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':GREEK_EXPECTED,'mapping':MAP,'note':'Both witnesses have 76 rows with identical displayed labels; textual divergences retained.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.35.11–15,25,28', 'target': 'Heb.6.18–20; Heb.7.23–28; Heb.9.11–15', 'relation': 'Refuge and priestly office are later reception comparisons; death and ongoing priesthood are distinct conditions, not automatic identity.'}, {'source': 'Num.35.30', 'target': 'Matt.18.15–16; John.8.17; 2Cor.13.1; 1Tim.5.19; Heb.10.28–29', 'relation': 'Witness plurality in distinct proceedings; no automatic sufficiency claim.'}, {'source': 'Num.34.17; 27.18–21', 'target': 'Acts.7.45', 'relation': 'Named Joshua and generation transition.'}, {'source': 'Num.36.2–12; 27.7–11', 'target': 'Gal.3.16–18', 'relation': 'Inheritance vocabulary; separate tribal allotment from Pauline promise argument.'}],'constraints':constraints(hb,gr),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 34–36','','Checkpoint 089; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
 for r in d['decisions']:
  _,c,v=r['reference'].split('.')
  if last!=c:out.extend(['## Numbers '+c,'']);last=c
  out.extend(['**'+v+('‡' if r['status']=='O' else '')+'** '+r['candidate'],''])
 return '\n'.join(out)
def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args();d=generate()
 for f,t in [(OUT,dump(d)),(DRAFT,render(d)),(S/'registry.json',dump(registry()))]:
  if a.check:assert f.read_text()==t,f
  else:f.write_text(t)
 print(d['metrics'])
if __name__=='__main__':main()
