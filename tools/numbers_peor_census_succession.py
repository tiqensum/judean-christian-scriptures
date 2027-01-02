"""Checkpoint 086: Numbers 25–27, Peor, census, succession."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-peor-census-succession'
OUT=ROOT/'evidence/numbers-peor-census-succession.json'; DRAFT=ROOT/'translation/numbers-25-27-candidate.md'
PINS={'OSHB-Numbers-25-27.xml': '57121baf365af9dbefca5d7d0f0e4ae74e7c5b4dcbdc82ab75bb0ffa62a7b6c8', 'Swete-Numbers-25-27.tsv': 'b0d3dc227351a02cc2bc5d58597798f219b5198b91caa2011077458d20451526', 'Nestle1904-peor-census-succession-reception.xml': 'fa9af74214273b172330b42b7fd8599aa310dc38f902f07fed0826db55a765d9'}
EXPECTED=[f'{c}.{v}' for c,n in [(25,19),(26,65),(27,23)] for v in range(1,n+1)]
NT=['Matt.9.36', 'Mark.6.34', 'John.10.3', 'John.10.4', 'John.10.9', 'John.10.11', '1Cor.10.7', '1Cor.10.8', '1Cor.10.9', 'Heb.3.16', 'Heb.3.17', 'Heb.3.18', 'Heb.3.19', 'Heb.4.8', 'Rev.2.14']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-25-27.xml').getroot().findall('.//{*}verse'):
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


GREEK_EXPECTED=[f'{c}.{v}' for c,n in [(25,18),(26,65),(27,23)] for v in range(1,n+1)]
MAP={x:x for x in EXPECTED};MAP['25.19']='26.1'
for first,last,start in [(15,18,24),(19,22,15),(23,25,19),(26,27,22),(28,37,32),(38,43,42),(44,47,28)]:
 for v in range(first,last+1):MAP[f'26.{v}']=f'26.{start+v-first}'
assert set(MAP.values())==set(GREEK_EXPECTED)
assert len(MAP)-len(set(MAP.values()))==1
def registry():
 return {'checkpoint': '086', 'sources': [{'path': 'sources/numbers-peor-census-succession/OSHB-Numbers-25-27.xml', 'sha256': '57121baf365af9dbefca5d7d0f0e4ae74e7c5b4dcbdc82ab75bb0ffa62a7b6c8', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-peor-census-succession/Swete-Numbers-25-27.tsv', 'sha256': 'b0d3dc227351a02cc2bc5d58597798f219b5198b91caa2011077458d20451526', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/25.htm, 26.htm, 27.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-peor-census-succession/Nestle1904-peor-census-succession-reception.xml', 'sha256': 'fa9af74214273b172330b42b7fd8599aa310dc38f902f07fed0826db55a765d9', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/01-matthew.xml': '06088037280bbaa43359d063424e735e6c13787c', 'xml/02-mark.xml': '89e8b868f1adac0cf9baaed1deac506a9d254e94', 'xml/04-john.xml': '493035c724ab2df8c14aaf962d62161524c7460b', 'xml/07-1corinthians.xml': 'fc48dc627d5faaae96e552805887fd1652950271', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6', 'xml/27-revelation.xml': '0158878c8b1a32b5241139af685f4dd1eac8130b'}}]}
CONTROLS=[['25.1', 'ויחל העם לזנות', 'εβεβηλωθη ο λαος εκπορνευσαι', 'Prostitution/profanation.'], ['25.2', 'לזבחי אלהיהן', 'ταις θυσιαις των ειδωλων αυτων', 'Sacrifices.'], ['25.2', 'ויאכל העם וישתחוו לאלהיהן', 'εφαγεν ο λαος των θυσιων αυτων και προσεκυνησαν τοις ειδωλοις αυτων', 'Eating and worship.'], ['25.3', 'ויצמד ישראל לבעל פעור', 'ετελεσθη Ισραηλ τω Βεελφεγωρ', 'Attach/initiation.'], ['25.4', 'כל ראשי העם', 'παντας τους αρχηγους του λαου', 'Heads.'], ['25.4', 'והוקע אותם ליהוה', 'παραδειγματισον αυτους Κυριω', 'Expose/example.'], ['25.5', 'שפטי ישראל', 'ταις φυλαις Ισραηλ', 'Judges/tribes.'], ['25.6', 'והמה בכים פתח אהל מועד', 'αυτοι δε εκλαιον παρα την θυραν της σκηνης του μαρτυριου', 'Weeping.'], ['25.7', 'פינחס בן אלעזר בן אהרן הכהן', 'Φεινεες υιος Ελεαζαρ υιος Ααρων του ιερεως', 'Lineage.'], ['25.8', 'ותעצר המגפה מעל בני ישראל', 'επαυσατο η πληγη απο υιων Ισραηλ', 'Plague stopped.'], ['25.9', 'ארבעה ועשרים אלף', 'τεσσαρες και εικοσι χιλιαδες', '24,000.'], ['25.11', 'השיב את חמתי מעל בני ישראל', 'κατεπαυσεν τον θυμον μου απο υιων Ισραηλ', 'Wrath turned.'], ['25.11', 'בקנאו את קנאתי בתוכם', 'εν τω ζηλωσαι μου τον ζηλον εν αυτοις', 'Zeal.'], ['25.12', 'את בריתי שלום', 'διαθηκην ειρηνης', 'Covenant of peace.'], ['25.13', 'לו ולזרעו אחריו', 'αυτω και τω σπερματι αυτου μετ αυτον', 'Seed.'], ['25.13', 'ברית כהנת עולם', 'διαθηκη ιερατιας αιωνια', 'Priesthood covenant.'], ['25.13', 'ויכפר על בני ישראל', 'εξιλασατο περι των υιων Ισραηλ', 'Atonement.'], ['25.14', 'זמרי בן סלוא', 'Ζαμβρει υιος Σαλμων', 'Zimri.'], ['25.15', 'כזבי בת צור', 'Χασβει θυγατηρ Σουρ', 'Cozbi.'], ['25.18', 'על דבר פעור', 'δια Φογωρ', 'Peor.'], ['25.19', 'ויהי אחרי המגפה', 'Και εγενετο μετα την πληγην', 'Shared Greek 26:1 first clause.'], ['26.1', 'ויאמר יהוה אל משה', 'και ελαλησεν Κυριος προς Μωυσην', 'Shared Greek 26:1 speech clause.'], ['26.2', 'מבן עשרים שנה ומעלה', 'απο εικοσαετους και επανω', '20 years.'], ['26.2', 'כל יצא צבא בישראל', 'πας ο εκπορευομενος παραταξασθαι εν Ισραηλ', 'Named census class.'], ['26.7', 'שלשה וארבעים אלף ושבע מאות ושלשים', 'τρεις και τεσσερακοντα χιλιαδες και επτακοσιοι και τριακοντα', 'Reuben 43,730.'], ['26.9', 'בעדת קרח', 'εν τη συναγωγη Κορε', 'Korah.'], ['26.10', 'ותבלע אתם ואת קרח', 'κατεπιεν αυτους και Κορε', 'Korah named.'], ['26.11', 'ובני קרח לא מתו', 'οι δε υιοι Κορε ουκ απεθανον', 'Sons did not die.'], ['26.14', 'שנים ועשרים אלף ומאתים', 'δυο και εικοσι χιλιαδες και διακοσιοι', 'Simeon 22,200.'], ['26.18', 'ארבעים אלף וחמש מאות', 'τεσσαρες και τεσσερακοντα χιλιαδες και πεντακοσιοι', 'Gad 40,500 vs 44,500.'], ['26.19', 'וימת ער ואונן בארץ כנען', 'απεθανεν Ηρ και Αυναν εν γη Χανααν', 'Judah lineage.'], ['26.22', 'ששה ושבעים אלף וחמש מאות', 'εξ και εβδομηκοντα χιλιαδες και πεντακοσιοι', 'Judah 76,500.'], ['26.25', 'ארבעה וששים אלף ושלש מאות', 'τεσσαρες και εξηκοντα χιλιαδες και τριακοσιοι', 'Issachar 64,300.'], ['26.27', 'ששים אלף וחמש מאות', 'εξηκοντα χιλιαδες και πεντακοσιοι', 'Zebulun 60,500.'], ['26.28', 'מנשה ואפרים', 'Μανασση και Εφραιμ', 'Joseph.'], ['26.33', 'לא היו לו בנים כי אם בנות', 'ουκ εγενοντο αυτω υιοι αλλ η θυγατερες', 'No sons.'], ['26.33', 'מחלה ונעה חגלה מלכה ותרצה', 'Μαλα και Νουα και Εγλα και Μελχα και Θερσα', 'Five names.'], ['26.34', 'שנים וחמשים אלף ושבע מאות', 'δυο και πεντηκοντα χιλιαδες και επτακοσιοι', 'Manasseh 52,700.'], ['26.35', 'לבכר משפחת הבכרי', 'τω Σουταλα δημος ο Σουταλαει', 'Swete Becher omitted.'], ['26.37', 'שנים ושלשים אלף וחמש מאות', 'δυο και τριακοντα χιλιαδες και πεντακοσιοι', 'Ephraim 32,500.'], ['26.39', 'לחופם משפחת החופמי', 'τω Σωφαν δημος ο Σωφανει', 'Swete Hupham omitted.'], ['26.41', 'חמשה וארבעים אלף ושש מאות', 'πεντε και τριακοντα χιλιαδες και πεντακοσιοι', 'Benjamin 45,600 vs 35,500.'], ['26.43', 'ארבעה וששים אלף וארבע מאות', 'τεσσαρες και εξηκοντα χιλιαδες και χ', 'Dan 64,400 vs 64,600.'], ['26.46', 'בת אשר שרח', 'θυγατρος Ασηρ Καρα', 'Serah/Kara.'], ['26.47', 'שלשה וחמשים אלף וארבע מאות', 'τρεις και τεσσερακοντα χιλιαδες και χ', 'Asher 53,400 vs 43,600.'], ['26.50', 'חמשה וארבעים אלף וארבע מאות', 'τριακοντα χιλιαδες και τριακοσιοι', 'Naphtali 45,400 vs 30,300.'], ['26.51', 'שש מאות אלף ואלף שבע מאות ושלשים', 'εξακοσιαι χιλιαδες και χιλιοι και επτακοσιοι τριακοντα', 'Stated 601,730.'], ['26.53', 'תחלק הארץ בנחלה במספר שמות', 'μερισθησεται η γη κληρονομειν εξ αριθμου ονοματων', 'By number.'], ['26.54', 'לרב תרבה נחלתו ולמעט תמעיט נחלתו', 'τοις πλειοσιν πλεονασεις την κληρονομιαν και τοις ελαττοσιν ελαττωσεις την κληρονομιαν', 'Relative size.'], ['26.55', 'בגורל יחלק את הארץ', 'δια κληρων μερισθησεται η γη', 'Lot.'], ['26.56', 'על פי הגורל', 'εκ του κληρου', 'Lot.'], ['26.58', 'משפחת הקרחי', 'δημος ο Κορε', 'Korah family.'], ['26.61', 'אש זרה לפני יהוה', 'πυρ αλλοτριον εναντι Κυριου', 'Strange fire.'], ['26.62', 'שלשה ועשרים אלף', 'τρεις και εικοσι χιλιαδες', 'Levites 23,000.'], ['26.62', 'כל זכר מבן חדש ומעלה', 'παν αρσενικον απο μηνιαιου και επανω', 'Month threshold.'], ['26.62', 'לא התפקדו בתוך בני ישראל', 'ου γαρ συνεπεσκεπησαν εν μεσω υιων Ισραηλ', 'Separate count.'], ['26.62', 'לא נתן להם נחלה', 'ου διδοται αυτοις κληρος', 'No land inheritance.'], ['26.64', 'לא היה איש מפקודי משה ואהרן', 'ουκ ην ανθρωπος των επεσκεμμενων υπο Μωυση και Ααρων', 'Prior census.'], ['26.65', 'מות ימתו במדבר', 'Θανατω αποθανουνται εν τη ερημω', 'Death declaration.'], ['26.65', 'כי אם כלב בן יפנה ויהושע בן נון', 'πλην Χαλεβ υιος Ιεφοννη και Ιησους ο του Ναυη', 'Named exceptions.'], ['27.1', 'מחלה נעה וחגלה ומלכה ותרצה', 'Μαλα και Νουα και Εγλα και Μελχα και Θερσα', 'Same five names.'], ['27.2', 'לפני משה ולפני אלעזר הכהן', 'εναντι Μωυση και εναντι Ελεαζαρ του ιερεως', 'Public petition.'], ['27.3', 'כי בחטאו מת ובנים לא היו לו', 'δια αμαρτιαν αυτου απεθανεν και υιοι ουκ εγενοντο αυτω', "Father's death, no sons."], ['27.4', 'למה יגרע שם אבינו', 'μη εξαλειφθητω το ονομα του πατρος ημων', 'Name.'], ['27.4', 'תנה לנו אחזה בתוך אחי אבינו', 'δοτε ημιν κατασχεσιν εν μεσω αδελφων πατρος ημων', 'Holding.'], ['27.5', 'ויקרב משה את משפטן לפני יהוה', 'προσηγαγεν Μωυσης την κρισιν αυτων εναντι Κυριου', 'Refer case.'], ['27.7', 'כן בנות צלפחד דברת', 'Ορθως θυγατερες Σαλπααδ λελαληκασιν', 'Approved.'], ['27.7', 'והעברת את נחלת אביהן להן', 'περιθησεις τον κληρον του πατρος αυτων αυταις', 'Transfer.'], ['27.8', 'ובן אין לו', 'και υιος μη ην αυτω', 'No son.'], ['27.8', 'והעברתם את נחלתו לבתו', 'περιθησετε την κληρονομιαν αυτου τη θυγατρι αυτου', 'Daughter.'], ['27.9', 'ואם אין לו בת', 'εαν δε μη η θυγατηρ αυτω', 'Next condition.'], ['27.9', 'ונתתם את נחלתו לאחיו', 'δωσετε την κληρονομιαν τω αδελφω αυτου', 'Brothers.'], ['27.10', 'ואם אין לו אחים', 'εαν δε μη ωσιν αυτω αδελφοι', 'No brothers.'], ['27.10', 'לאחי אביו', 'τω αδελφω του πατρος αυτου', "Father's brothers."], ['27.11', 'לשארו הקרב אליו ממשפחתו', 'τω οικειω τω εγγιστα αυτου εκ της φυλης αυτου', 'Nearest kin.'], ['27.11', 'לחקת משפט', 'δικαιωμα κρισεως', 'Statute of judgment.'], ['27.12', 'הר העברים הזה', 'τουτο το ορος Ναβαυ', 'Greek specifies Nebo.'], ['27.13', 'ונאספת אל עמיך', 'προστεθηση προς τον λαον σου', 'Gathered.'], ['27.14', 'מריתם פי במדבר צן', 'παρεβητε το ρημα μου εν τη ερημω Σειν', 'Meribah.'], ['27.16', 'אלהי הרוחת לכל בשר', 'ο θεος των πνευματων και πασης σαρκος', 'God of spirits.'], ['27.16', 'איש על העדה', 'ανθρωπον επι της συναγωγης', 'Appoint.'], ['27.17', 'ולא תהיה עדת יהוה כצאן אשר אין להם רעה', 'ουκ εσται η συναγωγη Κυριου ωσει προβατα οις ουκ εστιν ποιμην', 'Shepherd.'], ['27.18', 'איש אשר רוח בו', 'ανθρωπον ος εχει πνευμα εν εαυτω', 'Ruach.'], ['27.18', 'וסמכת את ידך עליו', 'επιθησεις τας χειρας σου επ αυτον', 'Singular/plural hand.'], ['27.19', 'לפני אלעזר הכהן ולפני כל העדה', 'εναντι Ελεαζαρ του ιερεως', 'Before priest and congregation.'], ['27.20', 'ונתתה מהודך עליו', 'δωσεις της δοξης σου επ αυτον', 'Part of splendor.'], ['27.21', 'במשפט האורים', 'την κρισιν των δηλων', 'Inquiry Urim.'], ['27.21', 'על פיו יצאו ועל פיו יבאו', 'επι τω στοματι αυτου εξελευσονται και επι τω στοματι αυτου εισελευσονται', 'At his mouth.'], ['27.22', 'ויעמדהו לפני אלעזר הכהן ולפני כל העדה', 'εστησεν αυτον εναντιον Ελεαζαρ του ιερεως και εναντι πασης συναγωγης', 'Public act.'], ['27.23', 'ויסמך את ידיו עליו', 'επεθηκεν τας χειρας αυτου επ αυτον', 'Both hands in execution.']]

def prior_evidence():
 out={}
 for fn,expected,refs,ns in [
 ('numbers-census-camp-levites.json','a053cffb81be13822f477d8a265f281aa8247de49d607f898a24bb7165076a39',['Num.1.22','Num.1.23','Num.1.34','Num.1.35','Num.1.45','Num.1.46','Num.1.47','Num.3.39'],['hebrew_first_to_second_difference','simeon_decrease','manasseh_increase','levites_second_delta','second_hebrew_same_tribes','second_swete_same_tribes','second_levite_month_gate','second_military_year_gate']),
 ('numbers-witness-intercession-accountability.json','2bb64db49387631da56bfa210ed31bdfe4b0f1090ac77782f7e83522faeaf9ce',['Num.14.29','Num.14.30','Num.14.38'],['two_named_exceptions','caleb_named_exception','joshua_named_exception']),
 ('numbers-authority-mediation-inheritance.json','7c9be12e6f2f86335e86278f0ae2a76422f1b188c8fc805a65c830296f9ffa82',['Num.16.32','Num.17.12','Num.18.7','Num.18.19','Num.18.20','Num.18.24'],['korah_sons_explicitly_spared','zeal_atonement_stated','priesthood_covenant_stated','leadership_not_priestly_inquiry','inquiry_role_not_joshua_commission'])]:
  p=ROOT/'evidence'/fn;b=p.read_bytes();assert sha(b)==expected
  d=json.loads(b);rs=[]
  for ref in refs:
   r=next(x for x in d['decisions'] if x['reference']==ref)
   rs.append({'reference':ref,'hebrew_sha256':r['hebrew']['sha256'],'swete_sha256':r['swete']['sha256']})
  for n in ns:out[n]={'ledger':'evidence/'+fn,'ledger_sha256':expected,'witnesses':rs}
 return out
def constraints(hb,gr):
 def pin(path,expected):
  b=(ROOT/path).read_bytes();assert sha(b)==expected,(path,sha(b));return json.loads(b)
 def bind(ref,lemma):
  ts=[t for t in hb[ref]['tokens'] if lemma in t.get('lemma','').split('/')]
  assert ts,(ref,lemma)
  return {'reference':'Num.'+ref,'tokens':ts,'hebrew_sha256':hb[ref]['sha256'],'swete_sha256':sha(gr[ref].encode())}
 p83=pin('evidence/numbers-authority-mediation-inheritance.json','7c9be12e6f2f86335e86278f0ae2a76422f1b188c8fc805a65c830296f9ffa82')
 p84=pin('evidence/numbers-purification-meribah-serpent.json','7db7b764aa56d1fbd0cabf4acfbf3b65b018dda14239e22d98b92e3ec95050aa')
 p85=pin('evidence/numbers-balaam-blessing-oracles.json','d162afb97ab8905180e0889aab0eb6af5f8b9bc9a6b155a9a05923aec3a31050')
 # Each component has exact bilingual anchors in CONTROLS; retain native displayed labels.
 components=[]
 for name,ref,h,g in [('Reuben','26.7',43730,43730),('Simeon','26.14',22200,22200),('Gad','26.18',40500,44500),('Judah','26.22',76500,76500),('Issachar','26.25',64300,64300),('Zebulun','26.27',60500,60500),('Manasseh','26.34',52700,52700),('Ephraim','26.37',32500,32500),('Benjamin','26.41',45600,35500),('Dan','26.43',64400,64600),('Asher','26.47',53400,43600),('Naphtali','26.50',45400,30300)]:
  components.append({'tribe':name,'hebrew':h,'swete':g,'hebrew_reference':ref,'swete_displayed_reference':MAP[ref],'hebrew_sha256':hb[ref]['sha256'],'swete_sha256':sha(gr[ref].encode())})
 h=sum(r['hebrew'] for r in components);g=sum(r['swete'] for r in components)
 assert h==601730 and g==570930
 assert 'χ᾽' in gr['26.43'] and 'χ᾽' in gr['26.47']
 assert norm('אלהי הרוחת לכל בשר') in norm(hb['27.16']['text'])
 r16=p83['constraints']['ruach']['current'];assert r16['reference']=='Num.16.22'
 return {'census':{'components':components,'hebrew_sum':h,'swete_sum':g,'stated_total_both':601730,'swete_shortfall':601730-g,'greek_chi_numeral':'χ᾽ = 600 as displayed; no correction imposed','prior_hebrew_military_total':603550,'hebrew_delta':h-603550,'levites_second':23000,'levites_first':22000,'levites_scope':'One month and upward; separate from military census.','named_exceptions':['Caleb','Joshua']},'allocation':{'number':True,'lot':True,'scope':'Relative increase/decrease and lot both named; exact formula absent.'},'korah':{'sons_explicitly_did_not_die':True,'prior_ledger_sha256':'7c9be12e6f2f86335e86278f0ae2a76422f1b188c8fc805a65c830296f9ffa82'},'peor':{'plague_total':24000,'prior_balaam_ledger_sha256':'d162afb97ab8905180e0889aab0eb6af5f8b9bc9a6b155a9a05923aec3a31050','scope':'Narrated named event and attributed divine assessment; no general license to act.','peace':bind('25.12','7965'),'atonement':bind('25.13','3722 a')},'inheritance':{'daughters':['Mahlah','Noah','Hoglah','Milcah','Tirzah'],'fallback_no_son':['daughter','brothers','fathers_brothers','nearest_kin'],'scope':'No son is the opening condition; no tie-break supplied.'},'ruach':{'prior':r16,'prior_balaam':p85['constraints']['ruach_7307']['current'],'current':[bind('27.16','7307'),bind('27.18','7307')],'scope':'Repeated God of spirits of all flesh formula; Joshua a man with ruach in him; no ontology inferred.'},'meribah':{'prior':p84['constraints']['rock'],'current':'Num.27.14','scope':'Named rebuke and succession; no broader entry entitlement.'}}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-25-27.tsv');native_gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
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
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Named census arithmetic, adjudication fallback and office projections; no inferred general license, exact land algorithm or exhaustive theology.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/PeorCensusSuccession.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-peor-census-succession-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('1Cor.10.8', 'εικοσι τρεις χιλιαδες'), ('1Cor.10.8', 'μια ημερα'), ('Rev.2.14', 'Βαλααμ'), ('Matt.9.36', 'προβατα μη εχοντα ποιμενα'), ('Mark.6.34', 'προβατα μη εχοντα ποιμενα'), ('Heb.4.8', 'Ιησους')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'086','base_checkpoint':'085','book':'Numbers','source_registry':'sources/numbers-peor-census-succession/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(native_gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':GREEK_EXPECTED,'mapping':MAP,'note':'Hebrew 25:19 and 26:1 share Swete 26:1; chapter 26 tribal blocks reorder; exact native row hashes retained. 107 Hebrew candidates map onto 106 Greek displayed rows.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.25.1–13', 'target': '1Cor.10.7–9', 'relation': 'Wilderness infidelity and count comparison; 1Cor.10:8 23,000 in one day versus 24,000 plague total in Numbers; no forced harmonization.'}, {'source': 'Num.25.1–3; Num.22–24', 'target': 'Rev.2.14', 'relation': 'Balaam and Balak named in reception; Peor narrative itself does not name Balaam; Num.31:16 remains later source.'}, {'source': 'Num.26.64–65', 'target': 'Heb.3.16–19; 4.8', 'relation': 'Wilderness consequence and Joshua; distinct rhetorical contexts.'}, {'source': 'Num.27.16–17', 'target': 'Matt.9.36; Mark.6.34; John.10.3–4,9,11', 'relation': 'Shepherd and going out/in motifs; no assertion of explicit quotation or identical office.'}],'constraints':{**constraints(hb,gr),'reception_count':{'reference':'1Cor.10.8','exact_tokens':nt['1Cor.10.8'],'stated_count':23000,'scope':'One day; Numbers 25:9 gives 24,000, without one-day qualifier; no identity or reconciliation forced.'}},'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 25–27','','Checkpoint 086; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
