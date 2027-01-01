"""Checkpoint 074: Leviticus 16–18, atonement, blood and life."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/leviticus-atonement'
OUT=ROOT/'evidence/leviticus-atonement.json'; DRAFT=ROOT/'translation/leviticus-16-18-candidate.md'
PINS={'OSHB-Leviticus-16-18.xml': '021aa283c67d1f5e4905706670f4143718c3f680677b731a91f4ced7af53ee0b', 'Swete-Leviticus-16-18.tsv': '1e725dd5043b6371019be6113b4e68a76dd71fe7a88c48f59fad9a8294a7fe30', 'Nestle1904-atonement-reception.xml': '820c23dce47360fb4887301a0c17982ec056934204b45bcf3cbbc6a3258afe2e'}
EXPECTED=[f'{c}.{v}' for c,n in [(16,34),(17,16),(18,30)] for v in range(1,n+1)]
NT=['Heb.9.6', 'Heb.9.7', 'Heb.9.8', 'Heb.9.9', 'Heb.9.10', 'Heb.9.11', 'Heb.9.12', 'Heb.9.13', 'Heb.9.14', 'Heb.9.22', 'Heb.9.23', 'Heb.9.24', 'Heb.9.25', 'Heb.9.26', 'Heb.9.27', 'Heb.9.28', 'Heb.10.1', 'Heb.10.2', 'Heb.10.3', 'Heb.10.4', 'Heb.10.10', 'Heb.10.11', 'Heb.10.12', 'Heb.10.13', 'Heb.10.14', 'Heb.10.19', 'Heb.10.20', 'Heb.10.21', 'Heb.10.22', 'Heb.13.11', 'Heb.13.12', 'Heb.13.13', 'Rom.10.4', 'Rom.10.5', 'Gal.3.10', 'Gal.3.11', 'Gal.3.12', 'Gal.3.13', 'Gal.3.14', 'Acts.15.19', 'Acts.15.20', 'Acts.15.28', 'Acts.15.29']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Leviticus-16-18.xml').getroot().findall('.//{*}verse'):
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
 return {'checkpoint': '074', 'sources': [{'path': 'sources/leviticus-atonement/OSHB-Leviticus-16-18.xml', 'sha256': '021aa283c67d1f5e4905706670f4143718c3f680677b731a91f4ced7af53ee0b', 'provenance': 'OSHB openscriptures/morphhb wlc/Lev.xml Git blob 71dca6003694912dd283b5d4f7e98d0790a123f6; exact selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/leviticus-atonement/Swete-Leviticus-16-18.tsv', 'sha256': '1e725dd5043b6371019be6113b4e68a76dd71fe7a88c48f59fad9a8294a7fe30', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/leviticus/16.htm, 17.htm, 18.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/leviticus-atonement/Nestle1904-atonement-reception.xml', 'sha256': '820c23dce47360fb4887301a0c17982ec056934204b45bcf3cbbc6a3258afe2e', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6', 'xml/06-romans.xml': 'dc214b6fa689ffeda7376775fa15d7394aab76b5', 'xml/09-galatians.xml': '0450f4684782d4d7d41132644107643da7052a98', 'xml/05-acts.xml': 'cabe645b749a59b747bafef3a68d8380ed4d3744'}}]}
CONTROLS=[('16.1', 'בקרבתם לפני יהוה', 'πυρ αλλοτριον', 'Drawing near / foreign fire'), ('16.2', 'ואל יבא בכל עת', 'μη εισπορευεσθω πασαν ωραν', 'Restricted time'), ('16.2', 'בענן אראה על הכפרת', 'εν γαρ νεφελη οφθησομαι επι του ιλαστηριου', 'Cloud appearance'), ('16.4', 'בגדי קדש הם', 'ιματια αγια εστιν', 'Holy garments'), ('16.5', 'שני שעירי עזים לחטאת', 'δυο χιμαρους εξ αιγων περι αμαρτιας', 'Two goats for purification'), ('16.6', 'וכפר בעדו ובעד ביתו', 'εξιλασεται περι αυτου και του οικου αυτου', 'For himself and household'), ('16.8', 'גורל אחד ליהוה וגורל אחד לעזאזל', 'κληρον ενα τω κυριω και κληρον ενα τω αποπομπαιω', 'Lot contrast'), ('16.9', 'ועשהו חטאת', 'προσοισει περι αμαρτιας', 'YHWH lot'), ('16.10', 'יעמד חי לפני יהוה לכפר עליו', 'στησει αυτον εναντι Κυριου ζωντα του εξιλασασθαι επ᾽ αυτου', 'Alive for atonement upon'), ('16.10', 'לשלח אתו לעזאזל המדברה', 'αποστειλαι αυτον εις την αποπομπην', 'Sending'), ('16.11', 'פר החטאת אשר לו', 'μοσχον τον περι της αμαρτιας', 'Priest bull'), ('16.12', 'מבית לפרכת', 'εσωτερον του καταπετασματος', 'Inside curtain'), ('16.13', 'וכסה ענן הקטרת את הכפרת', 'καλυψει η ατμις του θυμιαματος το ιλαστηριον', 'Incense cover'), ('16.14', 'שבע פעמים מן הדם', 'επτακις απο του αιματος', 'Seven sprinklings'), ('16.15', 'שעיר החטאת אשר לעם', 'χιμαρον τον περι της αμαρτιας τον περι του λαου', 'People goat'), ('16.16', 'וכפר על הקדש', 'εξιλασεται το αγιον', 'Atonement for holy place'), ('16.16', 'מטמאת בני ישראל', 'απο των ακαθαρσιων των υιων Ισραηλ', 'From impurities'), ('16.16', 'ומפשעיהם לכל חטאתם', 'απο των αδικηματων αυτων περι πασων των αμαρτιων αυτων', 'Transgressions and sins'), ('16.16', 'בתוך טמאתם', 'εν μεσω της ακαθαρσιας αυτων', 'Dwelling amid impurity'), ('16.17', 'וכל אדם לא יהיה באהל מועד', 'πας ανθρωπος ουκ εσται εν τη σκηνη του μαρτυριου', 'Exclusion interval'), ('16.17', 'ובעד כל קהל ישראל', 'περι πασης συναγωγης υιων Ισραηλ', 'Assembly beneficiary'), ('16.18', 'מדם הפר ומדם השעיר', 'απο του αιματος του μοσχου και απο του αιματος του χιμαρου', 'Both bloods'), ('16.19', 'וטהרו וקדשו', 'καθαριει αυτο και αγιασει αυτο', 'Cleanse and sanctify'), ('16.20', 'וכלה מכפר', 'συντελεσει εξιλασκομενος', 'Completion of sanctuary rites'), ('16.20', 'והקריב את השעיר החי', 'προσαξει τον χιμαρον τον ζωντα', 'Live goat presented'), ('16.21', 'וסמך אהרן את שתי ידו', 'επιθησει Ααρων τας χειρας αυτου', 'Ketiv hand and Qere hands'), ('16.21', 'והתודה עליו את כל עונת בני ישראל', 'εξαγορευσει επ᾽ αυτου πασας τας ανομιας των υιων Ισραηλ', 'Confession'), ('16.21', 'ונתן אתם על ראש השעיר', 'επιθησει αυτας επι την κεφαλην του χιμαρου', 'Place on head'), ('16.22', 'ונשא השעיר עליו את כל עונתם', 'λημψεται ο χιμαρος εφ᾽ εαυτω τας αδικιας αυτων', 'Bearing iniquity'), ('16.22', 'אל ארץ גזרה', 'εις γην αβατον', 'Cut-off / inaccessible land'), ('16.24', 'עלתו ואת עלת העם', 'το ολοκαρπωμα αυτου και το ολοκαρπωμα του λαου', 'Two burnt offerings'), ('16.26', 'ואחרי כן יבוא אל המחנה', 'μετα ταυτα εισελευσεται εις την παρεμβολην', 'Return after washing'), ('16.27', 'מחוץ למחנה', 'εξω της παρεμβολης', 'Carcasses outside camp'), ('16.29', 'תענו את נפשתיכם', 'ταπεινωσατε τας ψυχας υμων', 'Afflict/humble yourselves'), ('16.29', 'האזרח והגר הגר בתוככם', 'ο αυτοχθων και ο προσηλυτος ο προσκειμενος εν υμιν', 'Native and resident'), ('16.30', 'לטהר אתכם מכל חטאתיכם', 'καθαρισαι υμας απο πασων των αμαρτιων υμων', 'Cleansing from sins'), ('16.31', 'שבת שבתון', 'σαββατα σαββατων', 'Complete rest'), ('16.32', 'אשר ימלא את ידו', 'ον αν τελειωσουσιν τας χειρας αυτου', 'Hand filling'), ('16.33', 'מקדש הקדש', 'το αγιον του αγιου', 'Holy sanctuary'), ('16.34', 'אחת בשנה', 'απαξ του ενιαυτου', 'Once yearly'), ('17.3', 'מבית ישראל', 'των υιων Ισραηλ η των προσηλυτων', 'Greek adds sojourners'), ('17.4', 'דם יחשב לאיש ההוא', 'λογισθησεται τω ανθρωπω εκεινω αιμα', 'Blood reckoned'), ('17.5', 'זבחי שלמים', 'θυσιαν σωτηριου', 'Fellowship offering'), ('17.7', 'לשעירם', 'τοις ματαιοις', 'Goat-beings / vain things'), ('17.10', 'בנפש האכלת את הדם', 'επι την ψυχην την εσθουσαν το αιμα', 'Person eating'), ('17.11', 'נפש הבשר בדם הוא', 'η γαρ ψυχη πασης σαρκος αιμα αυτου εστιν', 'Life in blood / life is blood'), ('17.11', 'ואני נתתיו לכם על המזבח', 'εγω δεδωκα αυτο υμιν επι του θυσιαστηριου', 'Divine gift on altar'), ('17.11', 'לכפר על נפשתיכם', 'εξιλασκεσθαι περι των ψυχων υμων', 'Atonement for lives'), ('17.11', 'הדם הוא בנפש יכפר', 'το γαρ αιμα αυτου αντι της ψυχης εξιλασεται', 'By life / in place of life'), ('17.12', 'כל נפש מכם לא תאכל דם', 'πασα ψυχη εξ υμων ου φαγεται αιμα', 'Person shall not eat blood'), ('17.13', 'ושפך את דמו וכסהו בעפר', 'εκχεει το αιμα και καλυψει αυτο τη γη', 'Drain and cover'), ('17.14', 'נפש כל בשר דמו בנפשו הוא', 'η ψυχη πασης σαρκος αιμα αυτου εστιν', 'Blood-life relation'), ('17.15', 'וטמא עד הערב וטהר', 'ακαθαρτος εως εσπερας και καθαρος εσται', 'Temporary impurity'), ('17.16', 'ונשא עונו', 'λημψεται ανομημα αυτου', 'Bear his own iniquity'), ('18.3', 'ובחקתיהם לא תלכו', 'τοις νομιμοις αυτων ου πορευσεσθε', 'Do not walk in their statutes'), ('18.4', 'את משפטי תעשו ואת חקתי תשמרו', 'τα κριματα μου ποιησετε και τα προσταγματα μου φυλαξεσθε', 'Do and keep'), ('18.5', 'אשר יעשה אתם האדם וחי בהם', 'α ποιησας ανθρωπος ζησεται εν αυτοις', 'Live in/by them'), ('18.6', 'שאר בשרו', 'οικεια σαρκος αυτου', 'Close flesh kin'), ('18.17', 'שארה הנה', 'οικειαι γαρ σου εισιν', 'Her / your kin'), ('18.18', 'בחייה', 'ετι ζωσης αυτης', 'While living'), ('18.19', 'בנדת טמאתה', 'εν χωρισμω ακαθαρσιας αυτης', 'Menstrual impurity'), ('18.21', 'להעביר למלך', 'λατρευειν αρχοντι', 'Pass to Molech / serve a ruler'), ('18.24', 'נטמאו הגוים', 'εμιανθησαν τα εθνη', 'Nations defiled'), ('18.25', 'ותקא הארץ את ישביה', 'προσωχθισεν η γη τοις ενκαθημενοις επ᾽ αυτης', 'Vomiting / offended'), ('18.26', 'האזרח והגר הגר בתוככם', 'ο ενχωριος η ο προσγενομενος προσηλυτος εν υμιν', 'Both populations'), ('18.28', 'כאשר קאה את הגוי אשר לפניכם', 'ον τροπον προσωχθισεν τοις εθνεσιν τοις προ υμων', 'Same warning'), ('18.29', 'ונכרתו הנפשות העשת', 'εξολεθρευθησονται αι ψυχαι αι ποιουσαι', 'Persons doing acts'), ('18.30', 'ולא תטמאו בהם', 'ου μιανθησεσθε εν αυτοις', 'Do not defile selves')]
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Leviticus-16-18.tsv');gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
 assert list(gr)==EXPECTED and len(grows)==len(gr)
 ds=rows(S/'decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[]
 for r in ds:
  x=r['reference'];assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Lev.'+x,'hebrew':hb[x],'swete':{'displayed_reference':x,'text':gr[x],'sha256':sha(gr[x].encode())},'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})
 k=hb['16.21'];assert any(t.get('type')=='x-ketiv' and norm(t['text'])=='ידו' for t in k['tokens'])
 assert any(r['attributes'].get('type')=='x-qere' and norm(r['text'])=='ידיו' for v in k['variant_notes'] for r in v['readings'])
 controls=[]
 for x,h,g,note in CONTROLS:
  assert norm(h) in norm(hb[x]['text']) and norm(g) in norm(gr[x]),(x,h,g,hb[x]['text'],gr[x])
  controls.append({'reference':'Lev.'+x,'hebrew_anchor':h,'swete_anchor':g,'note':note,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())})
 def evidence(x):return {'reference':'Lev.'+x,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())}
 formal=[]
 for r in rows(S/'formal-map.tsv'):
  refs=r['references'].split()
  formal.append({'theorem':r['theorem'],'source_references':['Lev.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped procedural, lexical or logical model; the milestones omit other acts, named targets do not imply all duties completed, and no exhaustive ontology, modern law or metaphysics is established by the model.'})
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/AtonementBloodLife.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-atonement-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Heb.9.7','απαξ του ενιαυτου'),('Heb.9.22','σχεδον'),('Heb.13.11','εξω της παρεμβολης'),('Rom.10.5','ζησεται'),('Gal.3.12','ζησεται εν αυτοις'),('Acts.15.29','αιματος')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 prior=[]
 for ledger,ref,h,g,relation in [
  ('leviticus-purification.json','Lev.5.11','810bfbf62efdf2f246b0cf618fcac53a446d063fd94abf278cabb6bf943afecf','c914b595737dd3f2c6d6142391fc49a4ef8e1bf9e76f73e5e2692e74ec38190e','Means-adjusted fine flour purification offering'),
  ('leviticus-purification.json','Lev.5.13','72229214826f6bfa9731b303669e75ce0a07a48be6e45750437ef7e2687f4ca1','d9c6718bc741d3b498650afb14762c566387528b4719b7a08815beef62c53067','Named atonement and forgiveness in flour offering context'),
  ('leviticus-examination.json','Lev.14.53','dd383e784596aeddbc95621152763679c4a95b46be4783c22c7358e151f9c4b9','1c6ad8b5eeb2dab5d1e3a8b544a8c303b2a779a8e5f3ba41809a8a229c6ac412','Named house as target of atonement'),
  ('leviticus-examination.json','Lev.15.31','e3cf6ccacebc5d74dbd1112e8ceb071d4ae0adceee4a09e3a1a4a7312c2ef033','4c8c846c63d94ad92add3a201243f8ce49ed01acb0de72fe0cd054f239a9f3c4','Defilement of dwelling among people')]:
  d=json.loads((ROOT/'evidence'/ledger).read_text());x=next(v for v in d['decisions'] if v['reference']==ref)
  assert x['hebrew']['sha256']==h and x['swete']['sha256']==g
  assert sha(x['hebrew']['text'].encode())==h and sha(x['swete']['text'].encode())==g
  prior.append({'ledger':ledger,'reference':ref,'hebrew_sha256':h,'swete_sha256':g,'relation':relation,'reuse':True})
 return {'checkpoint':'074','base_checkpoint':'073','book':'Leviticus','source_registry':'sources/leviticus-atonement/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'mapping':{x:x for x in EXPECTED},'note':'Label alignment does not imply semantic equivalence. Preserve edition differences in 16:8–10, 16:20–21, 16:29, 17:11, 18:21 and 18:25–28; Hebrew gives the tenth of the seventh month, displayed Swete 16:29 omits the day.'},'source_controls':controls,'prior_context':prior,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Lev.16.2–34', 'target': 'Heb.9.6–14,22–28;10.1–4,10–14,19–22', 'relation': 'Annual restricted entry, blood, purification and named beneficiaries are received in Hebrews in an argument contrasting repeated priestly service and the Messiah’s offering. Preserve almost in Heb.9.22 and do not universalize the statement beyond the text.'}, {'source': 'Lev.16.27', 'target': 'Heb.13.11–13', 'relation': 'Blood brought into sanctuary and bodies burned outside camp; later outside-gate application in Hebrews.'}, {'source': 'Lev.17.10–14', 'target': 'Acts.15.19–20,28–29', 'relation': 'The council explicitly lists blood in its requirements; scope and continuity are separate exegetical questions.'}, {'source': 'Lev.18.5', 'target': 'Rom.10.4–5;Gal.3.10–14', 'relation': 'Paul receives the doing-and-living formula in arguments involving law, righteousness and faith. Original context and distinct arguments retained.'}],'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Leviticus 16–18','','Checkpoint 074; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
