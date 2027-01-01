"""Checkpoint 078: Numbers 1–3, registered hosts, camp and Levite substitution."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-census-camp-levites'
OUT=ROOT/'evidence/numbers-census-camp-levites.json'; DRAFT=ROOT/'translation/numbers-1-3-candidate.md'
PINS={'OSHB-Numbers-1-3.xml': '4554bc7f04b589275f7c662ba94dcc3777051b2423821ef71b63a0775ad83948', 'Swete-Numbers-1-3.tsv': '720e9220f1e0d35fd131fb035c77842280076c24b2f28e26851a34b34e62fafc', 'Nestle1904-census-camp-levites-reception.xml': 'ed554e4aa3526493cd14f463b3717a240d0e4c0e9f1acd117916c2bdc9f14f18'}
EXPECTED=[f'{c}.{v}' for c,n in [(1,54),(2,34),(3,51)] for v in range(1,n+1)]
NT=['Luke.2.22', 'Luke.2.23', 'Luke.2.24', 'Heb.7.11', 'Heb.7.12', 'Heb.7.13', 'Heb.7.14', 'Heb.9.6', 'Heb.9.7', 'Heb.9.8', 'Heb.9.9', 'Heb.9.10', '1Pet.2.5', '1Pet.2.9']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-1-3.xml').getroot().findall('.//{*}verse'):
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
def registry():
 return {'checkpoint': '078', 'sources': [{'path': 'sources/numbers-census-camp-levites/OSHB-Numbers-1-3.xml', 'sha256': '4554bc7f04b589275f7c662ba94dcc3777051b2423821ef71b63a0775ad83948', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-census-camp-levites/Swete-Numbers-1-3.tsv', 'sha256': '720e9220f1e0d35fd131fb035c77842280076c24b2f28e26851a34b34e62fafc', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/1.htm, 2.htm, 3.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-census-camp-levites/Nestle1904-census-camp-levites-reception.xml', 'sha256': 'ed554e4aa3526493cd14f463b3717a240d0e4c0e9f1acd117916c2bdc9f14f18', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/03-luke.xml': 'e3691b4f82e4d64d5e02a8847de119862184010a', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6', 'xml/21-1peter.xml': 'a57519bf249e9404befb53fe6a45067d5de2dc16'}}]}
CONTROLS=[['1.1', '1.1', 'באחד לחדש השני בשנה השנית', 'εν μια του μηνος του δευτερου ετους δευτερου', 'Date'], ['1.2', '1.2', 'למשפחתם לבית אבתם במספר שמות', 'κατα συγγενιας κατ οικους πατριων κατα αριθμον εξ ονοματος', 'Registration'], ['1.3', '1.3', 'מבן עשרים שנה ומעלה', 'απο εικοσαετους και επανω', 'Twenty and upward'], ['1.3', '1.3', 'כל יצא צבא', 'πας ο εκπορευομενος εν δυναμει', 'Host eligibility'], ['1.9', '1.9', 'לזבולן אליאב', 'των Ζαβουλων Ελιαβ', 'Zebulun leader'], ['1.10', '1.9', 'לאפרים אלישמע', 'των Εφραιμ Ελεισαμα', 'Ephraim leader shared displayed row'], ['1.10', '1.10', 'למנשה גמליאל', 'των Μανασση Γαμαλιηλ', 'Manasseh leader'], ['1.14', '1.14', 'בן דעואל', 'υιος Ραγουηλ', 'Deuel / Raguel'], ['1.16', '1.16', 'קריאי העדה', 'επικλητοι της συναγωγης', 'Written reading, called ones'], ['1.18', '1.18', 'ויתילדו על משפחתם', 'επηξονουσαν κατα γενεσεις αυτων', 'Ancestry'], ['1.21', '1.21', 'ששה וארבעים אלף וחמש מאות', 'εξ και τεσσερακοντα χιλιαδες και φ', 'Reuben 46500'], ['1.23', '1.23', 'תשעה וחמשים אלף ושלש מאות', 'εννεα και πεντηκοντα χιλιαδες και τριακοσιοι', 'Simeon 59300'], ['1.25', '1.37', 'חמשה וארבעים אלף ושש מאות וחמשים', 'πεντε και τεσσερακοντα χιλιαδες και εξακοσιοι και πεντηκοντα', 'Gad 45650'], ['1.27', '1.25', 'ארבעה ושבעים אלף ושש מאות', 'τεσσαρες και εβδομηκοντα χιλιαδες και εξακοσιοι', 'Judah 74600'], ['1.29', '1.27', 'ארבעה וחמשים אלף וארבע מאות', 'τεσσαρες και πεντηκοντα χιλιαδες και τετρακοσιοι', 'Issachar 54400'], ['1.31', '1.29', 'שבעה וחמשים אלף וארבע מאות', 'επτα και πεντηκοντα χιλιαδες και τετρακοσιοι', 'Zebulun 57400'], ['1.33', '1.31', 'ארבעים אלף וחמש מאות', 'τεσσερακοντα χιλιαδες και πεντακοσιοι', 'Ephraim 40500'], ['1.35', '1.33', 'שנים ושלשים אלף ומאתים', 'δυο και τριακοντα χιλιαδες και τριακοσιοι', 'Manasseh 32200 / 32300'], ['1.37', '1.35', 'חמשה ושלשים אלף וארבע מאות', 'πεντε και τριακοντα χιλιαδες και τετρακοσιοι', 'Benjamin 35400'], ['1.39', '1.39', 'שנים וששים אלף ושבע מאות', 'δυο και εξηκοντα χιλιαδες και επτακοσιοι', 'Dan 62700'], ['1.41', '1.41', 'אחד וארבעים אלף וחמש מאות', 'μια και τεσσερακοντα χιλιαδες και πεντακοσιοι', 'Asher 41500'], ['1.43', '1.43', 'שלשה וחמשים אלף וארבע מאות', 'τρεις και πεντηκοντα χιλιαδες και τετρακοσιοι', 'Naphtali 53400'], ['1.44', '1.44', 'שנים עשר איש', 'δωδεκα ανδρες', 'Twelve'], ['1.46', '1.46', 'שש מאות אלף ושלשת אלפים וחמש מאות וחמשים', 'εξακοσιαι χιλιαδες και τρισχιλιοι και πεντακοσιοι και πεντηκοντα', 'Stated aggregate'], ['1.47', '1.47', 'לא התפקדו בתוכם', 'ουκ επεσκεπησαν εν τοις υιοις Ισραηλ', 'Separate'], ['1.49', '1.49', 'מטה לוי לא תפקד', 'την φυλην την Λευει ου συνεπισκεψη', 'Excluded Levi'], ['1.50', '1.50', 'על משכן העדת', 'επι την σκηνην του μαρτυριου', 'Custody'], ['1.51', '1.51', 'והזר הקרב יומת', 'ο αλλογενης ο προσπορευομενος αποθανετω', 'Unauthorized approach'], ['1.53', '1.53', 'ולא יהיה קצף', 'και ουκ εσται αμαρτημα', 'Wrath / sin'], ['2.2', '2.2', 'איש על דגלו באתת', 'κατα ταγμα κατα σημειας', 'Standards/signs'], ['2.3', '2.3', 'קדמה מזרחה', 'κατα νοτον κατ ανατολας', 'East / south-east wording'], ['2.4', '2.4', 'ארבעה ושבעים אלף ושש מאות', 'τεσσαρες και εβδομηκοντα χιλιαδες και εξακοσιοι', 'Judah component'], ['2.6', '2.6', 'ארבעה וחמשים אלף וארבע מאות', 'τεσσαρες και πεντηκοντα χιλιαδες και τετρακοσιοι', 'Issachar'], ['2.8', '2.8', 'שבעה וחמשים אלף וארבע מאות', 'επτα και πεντηκοντα χιλιαδες και τετρακοσιοι', 'Zebulun'], ['2.9', '2.9', 'מאת אלף ושמנים אלף וששת אלפים וארבע מאות', 'εκατον ογδοηκοντα χιλιαδες και εξακισχιλιοι και τετρακοσιοι', 'Judah subtotal'], ['2.9', '2.9', 'ראשנה יסעו', 'πρωτοι εξαρουσιν', 'First'], ['2.10', '2.10', 'תימנה', 'προς λιβα', 'South / southwest'], ['2.11', '2.11', 'ששה וארבעים אלף וחמש מאות', 'εξ και τεσσερακοντα χιλιαδες και πεντακοσιοι', 'Reuben'], ['2.13', '2.13', 'תשעה וחמשים אלף ושלש מאות', 'εννεα και πεντηκοντα χιλιαδες και τριακοσιοι', 'Simeon'], ['2.14', '2.14', 'בן רעואל', 'υιος Ραγουηλ', 'Reuel'], ['2.15', '2.15', 'חמשה וארבעים אלף ושש מאות וחמשים', 'πεντε και τεσσερακοντα χιλιαδες και εξακοσιοι και πεντηκοντα', 'Gad'], ['2.16', '2.16', 'מאת אלף ואחד וחמשים אלף וארבע מאות וחמשים', 'εκατον πεντηκοντα μια χιλιαδες και τετρακοσιοι και πεντηκοντα', 'Reuben subtotal'], ['2.16', '2.16', 'ושנים יסעו', 'δευτεροι εξαρουσιν', 'Second'], ['2.17', '2.17', 'מחנה הלוים בתוך המחנת', 'η παρεμβολη των Λευειτων μεσον των παρεμβολων', 'Interposed'], ['2.19', '2.19', 'ארבעים אלף וחמש מאות', 'τεσσερακοντα χιλιαδες και πεντακοσιοι', 'Ephraim'], ['2.21', '2.21', 'שנים ושלשים אלף ומאתים', 'δυο και τριακοντα χιλιαδες και τετρακοσιοι', '32200 / 32400'], ['2.23', '2.23', 'חמשה ושלשים אלף וארבע מאות', 'πεντε και τριακοντα χιλιαδες και τετρακοσιοι', 'Benjamin'], ['2.24', '2.24', 'מאת אלף ושמנת אלפים ומאה', 'εκατον χιλιαδες και οκτακισχιλιοι και εκατον', 'Ephraim stated subtotal'], ['2.24', '2.24', 'ושלשים יסעו', 'τριτοι εξαρουσιν', 'Third'], ['2.26', '2.26', 'שנים וששים אלף ושבע מאות', 'δυο και εξηκοντα χιλιαδες και πεντακοσιοι', '62700 / 62500'], ['2.28', '2.28', 'אחד וארבעים אלף וחמש מאות', 'μια και τεσσερακοντα χιλιαδες και πεντακοσιοι', 'Asher'], ['2.30', '2.30', 'שלשה וחמשים אלף וארבע מאות', 'τρεις και πεντηκοντα χιλιαδες και τετρακοσιοι', 'Naphtali'], ['2.31', '2.31', 'מאת אלף ושבעה וחמשים אלף ושש מאות', 'εκατον και ν επτα χιλιαδες και εξακοσιοι', 'Dan stated subtotal abbreviated Greek'], ['2.31', '2.31', 'לאחרנה יסעו', 'εσχατοι εξαρουσιν', 'Last'], ['2.32', '2.32', 'שש מאות אלף ושלשת אלפים וחמש מאות וחמשים', 'εξακοσιαι χιλιαδες και τρισχιλιοι πεντακοσιοι πεντηκοντα', 'Stated grand total'], ['2.33', '2.33', 'והלוים לא התפקדו', 'οι δε Λευειται ου συνεπεσκεπησαν', 'Not counted'], ['3.4', '3.4', 'בהקרבם אש זרה', 'προσφεροντων αυτων πυρ αλλοτριον', 'Foreign fire'], ['3.6', '3.6', 'ושרתו אתו', 'λειτουργησουσιν αυτω', 'Service to Aaron'], ['3.7', '3.7', 'משמרת כל העדה', 'τας φυλακας των υιων Ισραηλ', 'Congregational charge'], ['3.9', '3.9', 'נתונם נתונם המה לו', 'δεδομενοι δομα ουτοι μοι εισιν', 'Given to him/me'], ['3.10', '3.10', 'ושמרו את כהנתם', 'φυλαξουσιν την ιερατιαν αυτων', 'Priesthood'], ['3.12', '3.12', 'תחת כל בכור פטר רחם', 'αντι παντος πρωτοτοκου διανοιγοντος μητραν', 'Substitution for firstborn'], ['3.13', '3.13', 'הקדשתי לי כל בכור בישראל', 'ηγιασα εμοι παν πρωτοτοκον εν Ισραηλ', 'Prior consecration'], ['3.15', '3.15', 'כל זכר מבן חדש ומעלה', 'παν αρσενικον απο μηνιαιου και επανω', 'Levite scope'], ['3.22', '3.22', 'שבעת אלפים וחמש מאות', 'επτακισχιλιοι και πεντακοσιοι', 'Gershon 7500'], ['3.25', '3.25', 'ומשמרת בני גרשון', 'η φυλακη υιων Γεδσων', 'Gershon charge'], ['3.28', '3.28', 'שמנת אלפים ושש מאות', 'οκτακισχιλιοι και εξακοσιοι', 'Kohath 8600'], ['3.31', '3.31', 'הארן והשלחן והמנרה והמזבחת', 'η κιβωτος και η τραπεζα και η λυχνια και τα θυσιαστηρια', 'Kohath charge'], ['3.34', '3.34', 'ששת אלפים ומאתים', 'εξακισχιλιοι και πεντηκοντα', 'Merari 6200 / 6050'], ['3.36', '3.36', 'קרשי המשכן ובריחיו ועמדיו ואדניו', 'τας κεφαλιδας της σκηνης και τους μοχλους αυτης και τους στυλους αυτης και τας βασεις αυτης', 'Merari structure'], ['3.38', '3.38', 'שמרים משמרת המקדש', 'φυλασσοντες τας φυλακας του αγιου', 'Sanctuary charge'], ['3.39', '3.39', 'שנים ועשרים אלף', 'δυο και εικοσι χιλιαδες', 'Stated Levites 22000'], ['3.40', '3.40', 'כל בכר זכר לבני ישראל מבן חדש ומעלה', 'παν πρωτοτοκον αρσεν των υιων Ισραηλ απο μηνιαιου και επανω', 'Firstborn scope'], ['3.41', '3.41', 'ואת בהמת הלוים תחת כל בכור', 'και τα κτηνη των Λευειτων αντι παντων των πρωτοτοκων', 'Animal substitution'], ['3.43', '3.43', 'שנים ועשרים אלף שלשה ושבעים ומאתים', 'δυο και εικοσι χιλιαδες τρεις και εβδομηκοντα και διακοσιοι', '22273'], ['3.45', '3.45', 'קח את הלוים תחת כל בכור', 'λαβετε τους Λευειτας αντι παντων των πρωτοτοκων', 'Levites instead'], ['3.46', '3.46', 'השלשה והשבעים והמאתים העדפים', 'τρεις και εβδομηκοντα και διακοσιοι οι πλεοναζοντες', '273'], ['3.47', '3.47', 'חמשת חמשת שקלים לגלגלת', 'πεντε σικλους κατα κεφαλην', 'Five per head'], ['3.47', '3.47', 'עשרים גרה השקל', 'εικοσι οβολους του σικλου', 'Units'], ['3.48', '3.48', 'ונתתה הכסף לאהרן ולבניו', 'δωσεις το αργυριον Ααρων και τοις υιοις αυτου', 'Recipient'], ['3.50', '3.50', 'חמשה וששים ושלש מאות ואלף', 'χιλιους τριακοσιους εξηκοντα πεντε', '1365']]

def content_mapping():
 m={x:[x] for x in EXPECTED};m['1.10']=['1.9','1.10']
 # 1:24–37: the named tribe, not the displayed row number, supplies the counterpart.
 for a,b in [(24,36),(26,24),(28,26),(30,28),(32,30),(34,32),(36,34)]:
  m[f'1.{a}']=[f'1.{b}'];m[f'1.{a+1}']=[f'1.{b+1}']
 return m

def census_arithmetic():
 # Each component is tied to numeral anchors in CONTROLS. Read displayed numerals,
 # including phi=500 (1:21) and nu=50 (2:31), without normalizing the reported totals.
 tribes=['Reuben','Simeon','Gad','Judah','Issachar','Zebulun','Ephraim','Manasseh','Benjamin','Dan','Asher','Naphtali']
 hh=[46500,59300,45650,74600,54400,57400,40500,32200,35400,62700,41500,53400]
 g1=hh.copy();g1[7]=32300
 g2=hh.copy();g2[7]=32400;g2[9]=62500
 group=[[3,4,5],[0,1,2],[6,7,8],[9,10,11]]
 camp_stated=[186400,151450,108100,157600]
 hcamp=[sum(hh[i] for i in a) for a in group];gcamp=[sum(g2[i] for i in a) for a in group]
 assert sum(hh)==603550 and sum(g1)==603650 and sum(g2)==603550
 assert hcamp==camp_stated and gcamp==[186400,151450,108300,157400]
 hc=[7500,8600,6200];gc=[7500,8600,6050];assert sum(hc)==22300 and sum(gc)==22150
 assert 22273-22000==273 and 273*5==1365
 return {'tribes':tribes,'chapter1':{'hebrew_components':hh,'swete_components_content_order':g1,'hebrew_sum':sum(hh),'swete_sum':sum(g1),'stated_each':603550},'chapter2':{'hebrew_components':hh,'swete_components':g2,'camp_order':['Judah','Reuben','Ephraim','Dan'],'stated_camps_each':camp_stated,'hebrew_camp_sums':hcamp,'swete_camp_sums':gcamp,'stated_grand_each':603550,'hebrew_sum':sum(hh),'swete_sum':sum(g2)},'chapter3':{'clans':['Gershon','Kohath','Merari'],'hebrew_components':hc,'swete_components':gc,'hebrew_sum':sum(hc),'swete_sum':sum(gc),'stated_levites_each':22000,'firstborn_each':22273,'named_excess_each':273,'shekels_each':5,'redemption_silver_each':1365},'status':'UNRESOLVED_COMPONENT_AGGREGATE_DISCREPANCIES'}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-1-3.tsv');gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
 assert list(gr)==EXPECTED and len(grows)==len(gr)
 ds=rows(S/'decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[];mapping=content_mapping()
 for r in ds:
  x=r['reference'];assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Num.'+x,'hebrew':hb[x],'swete':{'displayed_reference':x,'text':gr[x],'sha256':sha(gr[x].encode())},'content_swete':[{'displayed_reference':y,'sha256':sha(gr[y].encode())} for y in mapping[x]],'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})
 k=hb['1.16'];assert any(norm(n['catchword'] or '')=='קריאי' and any(r['attributes'].get('type')=='x-qere' and norm(r['text'])=='קרואי' for r in n['readings']) for n in k['variant_notes'])

 controls=[]
 for x,y,h,g,note in CONTROLS:
  assert y in mapping[x],(x,y)
  assert norm(h) in norm(hb[x]['text']) and norm(g) in norm(gr[y]),(x,y,h,g,hb[x]['text'],gr[y])
  controls.append({'reference':'Num.'+x,'swete_reference':y,'hebrew_anchor':h,'swete_anchor':g,'note':note,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[y].encode())})
 def evidence(x):return {'reference':'Num.'+x,'hebrew_sha256':hb[x]['sha256'],'displayed_swete_sha256':sha(gr[x].encode()),'content_swete':[{'reference':y,'sha256':sha(gr[y].encode())} for y in mapping[x]]}
 formal=[]
 for r in rows(S/'formal-map.tsv'):
  refs=r['references'].split()
  formal.append({'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped census classes, arithmetic of stated witness numerals, distinct assigned service and substitution; no silent source harmonization, inferred total population or independent historicity claim.'})
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/CensusCampLevites.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-census-camp-levites-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Luke.2.23','διανοιγον μητραν'),('Heb.7.14','Ιουδα'),('Heb.9.6','ιερεις'),('1Pet.2.9','βασιλειον ιερατευμα')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'078','base_checkpoint':'077','book':'Numbers','source_registry':'sources/numbers-census-camp-levites/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'displayed_mapping':{x:x for x in EXPECTED},'content_mapping':mapping,'note':'All displayed rows retained. Content mapping identifies displaced named tribal blocks and overlapping Ephraim leader row; does not declare textual equivalence. Witness aggregate discrepancies are not emended.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.3.12–13,40–45', 'target': 'Luke.2.22–24', 'relation': 'Firstborn consecration grounded in Exodus; Luke references law of firstborn, not direct Numbers citation.'}, {'source': 'Num.3.3,6–10', 'target': 'Heb.7.11–14;Heb.9.6–10', 'relation': 'Levitical and Aaronic assignments compared with later priesthood and sanctuary access arguments; do not equate roles.'}, {'source': 'Num.3.6–10', 'target': '1Pet.2.5,9', 'relation': 'Later priesthood imagery; not an alteration of census membership or Aaronic appointment.'}],'census_arithmetic':census_arithmetic(),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 1–3','','Checkpoint 078; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
