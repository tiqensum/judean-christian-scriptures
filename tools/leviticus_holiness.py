"""Checkpoint 072: Leviticus 10–12, scoped distinctions and reception."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/leviticus-holiness'
OUT=ROOT/'evidence/leviticus-holiness.json'; DRAFT=ROOT/'translation/leviticus-10-12-candidate.md'
PINS={'OSHB-Leviticus-10-12.xml':'4ab201fa64d74893ffea6ff50f920f5fb397ec0e0cf340ad90f88e09265fbd55','Swete-Leviticus-10-12.tsv':'05d092181f5e76568eda112192bee851a8a4e1c1e0ca4a8f3a2b9e904f3c35de','Nestle1904-holiness-reception.xml':'02fd1231423fbfe1a26ba5986fba653c96943ba7de699bc553efe4261a8112cf'}
EXPECTED=[f'{c}.{v}' for c,n in [(10,20),(11,47),(12,8)] for v in range(1,n+1)]
NT=['Luke.2.22','Luke.2.23','Luke.2.24','Acts.10.14','Acts.10.15','Acts.10.28','1Pet.1.14','1Pet.1.15','1Pet.1.16','Mark.7.18','Mark.7.19']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Leviticus-10-12.xml').getroot().findall('.//{*}verse'):
  ref=v.attrib['osisID'].removeprefix('Lev.')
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
def registry():
 return {'checkpoint':'072','sources':[{'path':'sources/leviticus-holiness/OSHB-Leviticus-10-12.xml','sha256':PINS['OSHB-Leviticus-10-12.xml'],'provenance':'OSHB openscriptures/morphhb wlc/Lev.xml Git blob 71dca6003694912dd283b5d4f7e98d0790a123f6, exact chapter elements extracted; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'},{'path':'sources/leviticus-holiness/Swete-Leviticus-10-12.tsv','sha256':PINS['Swete-Leviticus-10-12.tsv'],'provenance':'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/leviticus/10.htm, 11.htm, 12.htm; displayed English-adjusted labels; editorial headings and HTML stripped; underlying public domain; digital transcription GPL v3.0; attribute Eliran Wong.'},{'path':'sources/leviticus-holiness/Nestle1904-holiness-reception.xml','sha256':PINS['Nestle1904-holiness-reception.xml'],'provenance':'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain; preserve source attribution.','parents':{'xml/03-luke.xml':'e3691b4f82e4d64d5e02a8847de119862184010a','xml/05-acts.xml':'cabe645b749a59b747bafef3a68d8380ed4d3744','xml/21-1peter.xml':'a57519bf249e9404befb53fe6a45067d5de2dc16','xml/02-mark.xml':'89e8b868f1adac0cf9baaed1deac506a9d254e94'}}]}
CONTROLS=[
('10.1','אש זרה','πυρ αλλοτριον','Foreign fire'),
('10.1','אשר לא צוה אתם','ο ου προσεταξεν κυριος αυτοις','Not commanded'),
('10.2','ותאכל אותם','κατεφαγεν αυτους','Object consumed'),
('10.3','בקרבי אקדש','εν τοις εγγιζουσιν μοι αγιασθησομαι','Near and sanctified'),
('10.3','וידם אהרן','κατενυχθη Ααρων','Silent versus stricken'),
('10.6','יבכו','κλαυσονται','Others mourn'),
('10.7','שמן משחת יהוה','ελαιον της χρισεως το παρα Κυριου','Anointing as stated rationale'),
('10.9','יין ושכר','οινον και σικερα','Service drink restriction'),
('10.10','בין הקדש ובין החל','ανα μεσον των αγιων και των βεβηλων','Holy/common'),
('10.10','בין הטמא ובין הטהור','ανα μεσον των ακαθαρτων και των καθαρων','Unclean/clean'),
('10.11','ולהורת את בני ישראל','συμβιβασεις τους υιους Ισραηλ','Teaching duty'),
('10.13','במקום קדש','εν τοπω αγιω','Holy place'),
('10.14','במקום טהור','εν τοπω αγιω','Edition-specific clean/holy'),
('10.14','ובנתיך','ο οικος σου','Daughters/household'),
('10.15','ולבניך אתך','και ταις θυγατρασιν σου','Greek adds daughters'),
('10.16','דרש דרש משה','ζητων εξεζητησεν Μωσης','Diligent search'),
('10.17','לשאת את עון העדה','αφελητε την αμαρτιαν της συναγωγης','Bear iniquity/remove sin'),
('10.17','לכפר עליהם','εξιλασησθε περι αυτων','Atonement beneficiary'),
('10.18','לא הובא את דמה','ου γαρ εισηχθη του αιματος αυτου','Blood not brought inside'),
('10.19','הייטב בעיני יהוה','μη αρεστον εσται Κυριω','Aaron question'),
('10.20','וייטב בעיניו','ηρεσεν αυτω','Moses response'),
('11.3','מפרסת פרסה','διχηλουν οπλην','Hoof criterion'),
('11.3','מעלת גרה','αναγον μηρυκισμον','Cud criterion'),
('11.4','ופרסה איננו מפריס','οπλην δε ου διχηλει','Named camel category'),
('11.7','גרה לא יגר','ουκ αναγει μηρυκισμον','Pig lacks cud criterion'),
('11.9','סנפיר וקשקשת','πτερυγια και λεπιδες','Water criteria'),
('11.10','נפש החיה','ψυχης ζωσης','Aquatic living creature'),
('11.21','אשר לא כרעים','εχει σκελη','Ketiv negative versus Greek has; Qere separately stored'),
('11.24','יטמא עד הערב','ακαθαρτος εως εσπερας','Contact until evening'),
('11.25','יכבס בגדיו','πλυνει τα ιματια','Garment washing'),
('11.26','איננה שסעת','διχηλουν οπλην','Hebrew not split versus Greek split'),
('11.32','במים יובא','εις υδωρ βαφησεται','Water treatment'),
('11.32','וטהר','καθαρον εσται','Clean result'),
('11.33','ואתו תשברו','αυτο συντριβησεται','Break vessel'),
('11.35','תנור וכירים יתץ','κλιβανοι και κυθροποδες καθαιρεθησονται','Break cooking implements'),
('11.36','מקוה מים יהיה טהור','συναγωγης υδατος εσται καθαρον','Water remains clean'),
('11.37','טהור הוא','καθαρον εσται','Seed clean'),
('11.38','מים על זרע','υδωρ επι παν σπερμα','Wet seed'),
('11.39','לכם לאכלה','υμιν τουτο φαγειν','Permitted animal'),
('11.40','יכבס בגדיו','λουσεται υδατι','Swete additional bathing'),
('11.43','נפשתיכם','τας ψυχας υμων','Persons reflexively'),
('11.44','והייתם קדשים כי קדוש אני','αγιοι εσεσθε οτι αγιος ειμι εγω','Holiness ground'),
('11.45','המעלה אתכם מארץ מצרים','αναγαγων υμας εκ γης Αιγυπτου','Deliverance'),
('11.46','כל נפש החיה','πασης ψυχης','Creature category'),
('11.47','להבדיל בין הטמא ובין הטהר','διαστειλαι ανα μεσον των ακαθαρτων και ανα μεσον των καθαρων','Distinguish purity status'),
('12.2','וטמאה שבעת ימים','ακαθαρτος εσται επτα ημερας','Seven days'),
('12.3','ביום השמיני','τη ημερα τη ογδοη','Eighth-day circumcision'),
('12.4','בדמי טהרה','εν αιματι ακαθαρτω αυτης','Purification/unclean blood'),
('12.4','ואל המקדש לא תבא','εις το αγιαστηριον ουκ εισελευσεται','Sanctuary access'),
('12.5','וטמאה שבעים','ακαθαρτος εσται δις επτα ημερας','Two weeks'),
('12.5','ששים יום וששת ימים','εξηκοντα ημερας και εξ','Sixty-six days'),
('12.6','לבן או לבת','εφ υιω η επι θυγατρι','Son or daughter'),
('12.7','וכפר עליה וטהרה','εξιλασεται περι αυτης','Atonement for her'),
('12.8','לא תמצא ידה די שה','μη ευρισκη η χειρ αυτης το ικανον εις αμνον','Means condition'),
('12.8','שתי תרים או שני בני יונה','δυο τρυγονας η δυο νοσσους περιστερων','Two birds'),
('12.8','וטהרה','καθαρισθησεται','Purification result')
]
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Leviticus-10-12.tsv');gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
 assert list(gr)==EXPECTED and len(grows)==len(gr)
 ds=rows(S/'decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[]
 for r in ds:
  x=r['reference'];assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Lev.'+x,'hebrew':hb[x],'swete':{'displayed_reference':x,'text':gr[x],'sha256':sha(gr[x].encode())},'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})
 k=hb['11.21'];assert any(t.get('type')=='x-ketiv' and norm(t['text'])=='לא' for t in k['tokens'])
 assert any(r['attributes'].get('type')=='x-qere' and norm(r['text'])=='לו' for v in k['variant_notes'] for r in v['readings'])
 controls=[]
 for x,h,g,note in CONTROLS:
  assert norm(h) in norm(hb[x]['text']) and norm(g) in norm(gr[x]),(x,h,g,hb[x]['text'],gr[x])
  controls.append({'reference':'Lev.'+x,'hebrew_anchor':h,'swete_anchor':g,'note':note,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())})
 prior=json.loads((ROOT/'evidence/leviticus-consecration.json').read_text())
 priorrow=next(d for d in prior['decisions'] if d['reference']=='Lev.9.24')
 def evidence(x):
  if x=='9.24':return {'reference':'Lev.'+x,'hebrew_sha256':priorrow['hebrew']['sha256'],'swete_sha256':priorrow['swete']['sha256'],'reuse':'checkpoint 071'}
  return {'reference':'Lev.'+x,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())}
 formal=[]
 for r in rows(S/'formal-map.tsv'):
  refs=r['references'].split()
  formal.append({'theorem':r['theorem'],'source_references':['Lev.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Named procedural relations, edition distinctions or explicit countermodels. Model abstractions are not determinations of ontology, cause or universal policy.'})
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/HolinessDistinction.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-holiness-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Luke.2.22','καθαρισμου αυτων'),('Luke.2.24','ζευγος τρυγονων'),('Acts.10.15','ο θεος εκαθαρισεν'),('Acts.10.28','μηδενα κοινον η ακαθαρτον λεγειν ανθρωπον'),('1Pet.1.16','αγιοι εσεσθε οτι εγω αγιος'),('Mark.7.19','καθαριζων παντα τα βρωματα')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),ref
 return {'checkpoint':'072','base_checkpoint':'071','book':'Leviticus','source_registry':'sources/leviticus-holiness/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'mapping':{x:x for x in EXPECTED},'note':'Label alignment does not equate species or clauses; 11:13–19 named birds vary substantially by edition.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source':'Lev.10.10; 11.47','target':'Acts.10.14–15,28','relation':'Vision applies clean/common distinctions explicitly to human beings in Peter’s stated explanation; do not collapse animals and persons.'},{'source':'Lev.11.44–45','target':'1Pet.1.14–16','relation':'Holiness grounded in divine holiness, now addressed to conduct; preserve earlier food-law context.'},{'source':'Lev.11.2–47','target':'Mark.7.18–19','relation':'External food passage and καθαρίζων πάντα τὰ βρώματα retained as Greek; subject/syntax and wider legal consequences require separate review.'},{'source':'Lev.12.6–8','target':'Luke.2.22–24','relation':'Two birds match named means-dependent offering; Luke also cites firstborn consecration. Greek plural their purification retained; no moral culpability of mother or child inferred.'}],'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Leviticus 10–12','','Checkpoint 072; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
 for r in d['decisions']:
  _,c,v=r['reference'].split('.')
  if last!=c:out.extend(['## Leviticus '+c,'']);last=c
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
