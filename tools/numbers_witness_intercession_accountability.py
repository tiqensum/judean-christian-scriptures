"""Checkpoint 082: Numbers 13–15, witness, intercession, accountability."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-witness-intercession-accountability'
OUT=ROOT/'evidence/numbers-witness-intercession-accountability.json'; DRAFT=ROOT/'translation/numbers-13-15-candidate.md'
PINS={'OSHB-Numbers-13-15.xml': '758189cf87245c499b17370935e4aeb701919779b6ff2d2934205f0d1ae4f8ca', 'Swete-Numbers-13-15.tsv': 'e700421668c8a28a075f98d6bcc8654a458f893ad5eefbbe91c675acb3fedc19', 'Nestle1904-witness-intercession-accountability-reception.xml': '18d480fb46238fa25d05a1eccca3523b4f17a11d4d555663db890f4fd59df8da'}
EXPECTED=[f'{c}.{v}' for c,n in [(13,33),(14,45),(15,41)] for v in range(1,n+1)]
NT=['Matt.23.5', '1Cor.10.5', '1Cor.10.6', '1Cor.10.7', '1Cor.10.8', '1Cor.10.9', '1Cor.10.10', '1Cor.10.11', 'Heb.3.7', 'Heb.3.8', 'Heb.3.9', 'Heb.3.10', 'Heb.3.11', 'Heb.3.12', 'Heb.3.13', 'Heb.3.14', 'Heb.3.15', 'Heb.3.16', 'Heb.3.17', 'Heb.3.18', 'Heb.3.19', 'Heb.4.1', 'Heb.4.2', 'Heb.4.3', 'Heb.10.26', 'Heb.10.27', 'Heb.10.28', 'Heb.10.29', 'Heb.10.30', 'Heb.10.31']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-13-15.xml').getroot().findall('.//{*}verse'):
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
 return {'checkpoint': '082', 'sources': [{'path': 'sources/numbers-witness-intercession-accountability/OSHB-Numbers-13-15.xml', 'sha256': '758189cf87245c499b17370935e4aeb701919779b6ff2d2934205f0d1ae4f8ca', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-witness-intercession-accountability/Swete-Numbers-13-15.tsv', 'sha256': 'e700421668c8a28a075f98d6bcc8654a458f893ad5eefbbe91c675acb3fedc19', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/13.htm, 14.htm, 15.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-witness-intercession-accountability/Nestle1904-witness-intercession-accountability-reception.xml', 'sha256': '18d480fb46238fa25d05a1eccca3523b4f17a11d4d555663db890f4fd59df8da', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/01-matthew.xml': '06088037280bbaa43359d063424e735e6c13787c', 'xml/07-1corinthians.xml': 'fc48dc627d5faaae96e552805887fd1652950271', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6'}}]}
CONTROLS=[['13.2', 'איש אחד איש אחד למטה אבתיו', 'ανδρα ενα κατα φυλην', 'One per tribe'], ['13.3', 'על פי יהוה', 'δια φωνης Κυριου', 'Command'], ['13.6', 'כלב בן יפנה', 'Χαλεβ υιος Ιεφοννη', 'Caleb'], ['13.8', 'הושע בן נון', 'Αυση υιος Ναυη', 'Hoshea'], ['13.16', 'ויקרא משה להושע בן נון יהושע', 'επωνομασεν Μωυσης τον Αυση υιον Ναυη Ιησουν', 'Renamed'], ['13.18', 'החזק הוא הרפה המעט הוא אם רב', 'ει ισχυροτερος εστιν η ασθενης η ολιγοι εισιν η πολλοι', 'Strength and number'], ['13.19', 'הטובה הוא אם רעה', 'η καλη εστιν η πονηρα', 'Good/bad'], ['13.19', 'הבמחנים אם במבצרים', 'η εν τειχηρεσιν η εν ατειχισταις', 'Camp/fortified; Greek reversed'], ['13.20', 'היש בה עץ אם אין', 'η εστιν εν αυτη δενδρα η ου', 'Trees'], ['13.20', 'ולקחתם מפרי הארץ', 'λημψεσθε απο των καρπων της γης', 'Fruit evidence'], ['13.23', 'וישאהו במוט בשנים', 'ηραν αυτον επ αναφορευσιν', 'Two carriers explicit only Hebrew'], ['13.25', 'ארבעים יום', 'τεσσερακοντα ημερας', '40 days'], ['13.26', 'ויראום את פרי הארץ', 'εδειξαν τον καρπον της γης', 'Showed fruit'], ['13.27', 'זבת חלב ודבש', 'ρεουσαν γαλα και μελι', 'Milk/honey'], ['13.28', 'הערים בצרות גדלת מאד', 'πολεις οχυραι τετειχισμεναι και μεγαλαι σφοδρα', 'Fortified'], ['13.28', 'ילדי הענק ראינו שם', 'την γενεαν Εναχ εωρακαμεν εκει', 'Anak'], ['13.30', 'כי יכול נוכל לה', 'οτι δυνατοι δυνησομεθα προς αυτους', 'Feasible report'], ['13.31', 'לא נוכל לעלות אל העם', 'ου μη δυνωμεθα αναβηναι προς το εθνος', 'Opposite report'], ['13.32', 'דבת הארץ', 'εκστασιν επι της γης', 'Adverse report'], ['13.32', 'ארץ אכלת יושביה', 'γη κατεσθουσα τους κατοικουντας', 'Devours inhabitants'], ['13.33', 'הנפילים בני ענק מן הנפלים', 'τους γιγαντας', 'Anak clause absent in Swete'], ['13.33', 'ונהי בעינינו כחגבים', 'ημεν ενωπιον αυτων ωσει ακριδες', 'Self estimate vs before them'], ['13.33', 'וכן היינו בעיניהם', 'και ουτως ημεν ενωπιον αυτων', 'Attributed other estimate'], ['14.4', 'נתנה ראש ונשובה מצרימה', 'Δωμεν αρχηγον και αποστρεψωμεν εις Αιγυπτον', 'Return proposal'], ['14.6', 'ויהושע בן נון וכלב בן יפנה', 'Ιησους δε ο του Ναυη και Χαλεβ ο του Ιεφοννη', 'Two dissenters'], ['14.7', 'טובה הארץ מאד מאד', 'αγαθη εστιν σφοδρα σφοδρα', 'Very good'], ['14.8', 'אם חפץ בנו יהוה', 'ει αιρετιζει ημας Κυριος', 'Conditional delight'], ['14.9', 'סר צלם מעליהם', 'αφεστηκεν γαρ ο καιρος απ αυτων', 'Shadow vs time'], ['14.9', 'ויהוה אתנו', 'ο δε κυριος εν ημιν', 'With us'], ['14.11', 'לא יאמינו בי בכל האתות', 'ου πιστευουσιν μοι εν πασιν τοις σημειοις', 'Trust and signs'], ['14.12', 'אכנו בדבר', 'παταξω αυτους θανατω', 'Pestilence/death'], ['14.13', 'העלית בכחך', 'ηγαγες τη ισχυι σου', 'Power'], ['14.14', 'עין בעין', 'οφθαλμοις κατ οφθαλμους', 'Eye to eye'], ['14.15', 'כאיש אחד', 'ωσει ανθρωπον ενα', 'As one man'], ['14.16', 'מבלתי יכלת יהוה', 'Παρα το μη δυνασθαι Κυριον', 'Nations inference'], ['14.18', 'ארך אפים ורב חסד', 'μακροθυμος και πολυελεος', 'Prior declaration'], ['14.18', 'ונקה לא ינקה', 'καθαρισμω ου καθαριει', 'Not clear'], ['14.19', 'סלח נא לעון העם הזה', 'αφες την αμαρτιαν τω λαω τουτω', 'Pardon request'], ['14.20', 'סלחתי כדברך', 'Ιλεως αυτοις ειμι κατα το ρημα σου', 'Pardon/mercy'], ['14.22', 'זה עשר פעמים', 'τουτο δεκατον', 'Ten times'], ['14.23', 'כל מנאצי לא יראוה', 'παντες δε οι παροξυναντες με ουκ οψονται αυτην', 'Denial'], ['14.23', 'אם יראו את הארץ', 'οσοι ουκ οιδασιν αγαθον ουδε κακον', 'Greek addition about children'], ['14.24', 'רוח אחרת עמו', 'πνευμα ετερον εν αυτω', 'Different ruach'], ['14.24', 'וימלא אחרי', 'επηκολουθησεν μοι', 'Followed'], ['14.25', 'מחר פנו וסעו', 'αυριον επιστραφητε υμεις και απαρατε', 'Reorientation'], ['14.28', 'כאשר דברתם באזני', 'ον τροπον λελαληκατε εις τα ωτα μου', 'Speech correspondence'], ['14.29', 'מבן עשרים שנה ומעלה', 'απο εικοσαετους και επανω', 'Twenty'], ['14.29', 'אשר הלינתם עלי', 'οσοι εγογγυσαν επ εμοι', 'Complaint scope'], ['14.30', 'כי אם כלב בן יפנה ויהושע בן נון', 'αλλ η Χαλεβ υιος Ιεφοννη και Ιησους ο του Ναυη', 'Exceptions'], ['14.31', 'וטפכם אשר אמרתם לבז יהיה', 'τα παιδια α ειπατε εν διαρπαγη εσεσθαι', 'Children'], ['14.33', 'ארבעים שנה', 'τεσσερακοντα ετη', '40 years'], ['14.34', 'ארבעים יום יום לשנה יום לשנה', 'τεσσερακοντα ημερας ημεραν του ενιαυτου', 'Day/year specific'], ['14.34', 'וידעתם את תנואתי', 'γνωσεσθε τον θυμον της οργης μου', 'Opposition/anger'], ['14.36', 'להוציא דבה על הארץ', 'εξενεγκαι ρηματα πονηρα περι της γης', 'Adverse words'], ['14.38', 'ויהושע בן נון וכלב בן יפנה חיו', 'Ιησους υιος Ναυη και Χαλεβ υιος Ιεφοννη εζησαν', 'Two lived'], ['14.40', 'כי חטאנו', 'οτι ημαρτομεν', 'Admission'], ['14.41', 'עברים את פי יהוה', 'παραβαινετε το ρημα Κυριου', 'Violation'], ['14.42', 'אל תעלו', 'μη αναβαινετε', 'Do not ascend'], ['14.44', 'וארון ברית יהוה ומשה לא משו', 'η δε κιβωτος της διαθηκης Κυριου και Μωυσης ουκ εκινηθησαν', 'Ark/Moses remained'], ['15.2', 'כי תבאו אל ארץ מושבתיכם', 'Οταν εισελθητε εις την γην της κατοικησεως υμων', 'Future land'], ['15.4', 'סלת עשרון', 'σεμιδαλεως δεκατον του οιφι', 'Tenth ephah'], ['15.4', 'ברבעית ההין שמן', 'εν τεταρτω του ειν', 'Quarter hin'], ['15.5', 'ויין לנסך רביעית ההין', 'οινον εις σπονδην το τεταρτον του ειν', 'Quarter wine'], ['15.6', 'שני עשרנים', 'δυο δεκατα', 'Two tenths'], ['15.6', 'שלשית ההין', 'το τριτον του ειν', 'Third hin'], ['15.7', 'ויין לנסך שלשית ההין', 'οινον εις σπονδην το τριτον του ειν', 'Third wine'], ['15.9', 'שלשה עשרנים', 'τρια δεκατα', 'Three tenths'], ['15.9', 'חצי ההין', 'ημισυ του ειν', 'Half hin oil'], ['15.10', 'ויין תקריב לנסך חצי ההין', 'καρπωμα οσμην ευωδιας Κυριω', 'Wine clause omitted in Greek'], ['15.12', 'כמספר אשר תעשו', 'κατα τον αριθμον ων εαν ποιησετε', 'Per count'], ['15.15', 'חקה אחת לכם ולגר הגר', 'νομος εις εσται υμιν και τοις προσηλυτοις', 'One statute'], ['15.16', 'תורה אחת ומשפט אחד', 'νομος εις εσται και δικαιωμα εν εσται', 'One instruction/rule'], ['15.20', 'ראשית ערסתכם', 'απαρχην φυραματος υμων', 'First dough'], ['15.22', 'וכי תשגו', 'Οταν δε διαμαρτητε', 'Err'], ['15.24', 'מעיני העדה נעשתה לשגגה', 'εξ οφθαλμων της συναγωγης γενηθη ακουσιως', 'Collective inadvertence'], ['15.24', 'פר בן בקר אחד לעלה', 'μοσχον ενα εκ βοων αμωμον εις ολοκαυτωμα', 'Bull ascending'], ['15.24', 'ושעיר עזים אחד לחטת', 'χιμαρον εξ αιγων ενα περι αμαρτιας', 'Goat purification'], ['15.25', 'ונסלח להם כי שגגה הוא', 'αφεθησεται αυτοις οτι ακουσιον εστιν', 'Pardon/error'], ['15.27', 'נפש אחת תחטא בשגגה', 'ψυχη μια αμαρτη ακουσιως', 'Individual person'], ['15.27', 'עז בת שנתה', 'αιγα μιαν ενιαυσιαν', 'Yearling female goat'], ['15.28', 'לכפר עליו ונסלח לו', 'εξιλασασθαι περι αυτου', 'Greek no pardon clause'], ['15.29', 'תורה אחת', 'νομος εις', 'One error rule'], ['15.30', 'ביד רמה', 'εν χειρι υπερηφανιας', 'High hand'], ['15.30', 'ונכרתה הנפש ההוא מקרב עמה', 'εξολεθρευθησεται η ψυχη εκεινη εκ του λαου αυτης', 'Person cut off'], ['15.31', 'דבר יהוה בזה ואת מצותו הפר', 'τα ρηματα Κυριου εφαυλισεν και τας εντολας αυτου διεσκεδασεν', 'Contempt and breach'], ['15.34', 'כי לא פרש מה יעשה לו', 'ου γαρ συνεκριναν τι ποιησωσιν αυτον', 'Not specified'], ['15.35', 'כל העדה מחוץ למחנה', 'πασα η συναγωγη', 'Outside omitted here'], ['15.36', 'אל מחוץ למחנה', 'εξω της παρεμβολης', 'Both outside'], ['15.38', 'ציצת על כנפי בגדיהם', 'κρασπεδα επι τα πτερυγια των ιματιων αυτων', 'Fringes'], ['15.38', 'פתיל תכלת', 'κλωσμα υακινθινον', 'Blue thread'], ['15.39', 'וראיתם אתו וזכרתם את כל מצות יהוה ועשיתם אתם', 'οψεσθε αυτα και μνησθησεσθε πασων των εντολων Κυριου και ποιησετε αυτας', 'See remember do'], ['15.39', 'ולא תתרו אחרי לבבכם ואחרי עיניכם', 'ου διαστραφησεσθε οπισω των διανοιων υμων και των οφθαλμων', 'Explore after/turn aside'], ['15.40', 'למען תזכרו ועשיתם', 'οπως αν μνησθητε και ποιησητε', 'Purpose'], ['15.41', 'להיות לכם לאלהים', 'ειναι υμων θεος', 'Relationship']]

def prior_evidence():
 out={}
 for fn,expected,refs,ns in [
 ('numbers-census-camp-levites.json','a053cffb81be13822f477d8a265f281aa8247de49d607f898a24bb7165076a39',['Num.1.5','Num.1.6','Num.1.7','Num.1.8','Num.1.9','Num.1.10','Num.1.11','Num.1.12','Num.1.13','Num.1.14','Num.1.15','Num.1.16','Num.1.45','Num.1.47'],['spy_tribes_same_set','levi_not_listed','named_20_counted_complainer']),
 ('exodus-renewal.json','c901103a84e8abb17499eeb0e9ac4c3355cb99410bb37b98c9f191832c56e76a',['Exod.34.6','Exod.34.7'],['pardon_explicit','pardon_with_consequence','no_entailment_pardon_erases_entry_consequence']),
 ('leviticus-purification.json','8fbf15f4a97e0f57199f72b8dc06a25e96c40b0fdea2c1f89935fc5ea3ff702c',['Lev.4.13','Lev.4.14','Lev.4.27','Lev.4.28'],['collective_error_distinct','high_handed_distinct'])]:
  p=ROOT/'evidence'/fn;b=p.read_bytes();assert sha(b)==expected
  d=json.loads(b);rs=[]
  for ref in refs:
   r=next(x for x in d['decisions'] if x['reference']==ref)
   rs.append({'reference':ref,'hebrew_sha256':r['hebrew']['sha256'],'swete_sha256':r['swete']['sha256']})
  for n in ns:out[n]={'ledger':'evidence/'+fn,'ledger_sha256':expected,'witnesses':rs}
 return out
def constraints(hb,gr):
 def pin(path,expected):
  p=ROOT/path;b=p.read_bytes();assert sha(b)==expected,(path,sha(b));return p,b
 def tokens(ref,lemma):
  ts=[t for t in hb[ref]['tokens'] if lemma in t.get('lemma','').split('/')]
  assert ts,(ref,lemma);return ts
 def bind(ref,lemma):
  return {'reference':'Num.'+ref,'tokens':tokens(ref,lemma),'hebrew_sha256':hb[ref]['sha256'],'swete_sha256':sha(gr[ref].encode())}
 p,b=pin('evidence/genesis-06-ledger.json','53d26c2bad5b211111d5bda47870579354eab973522deb1d3bbdb57edf76400a')
 prior=next(x for x in json.loads(b)['records'] if x['verse']=='Gen.6.4')
 p2,b2=pin('sources/seed-spirit-faith/hebrew-selected.xml','8eb6a5cca9d803becc4ecbd9ebd75e3c879580b927e19e1354cbe098a8c2c4fd')
 v=next(x for x in ET.fromstring(b2).iter() if x.attrib.get('osisID')=='Gen.6.4')
 w=next(x for x in v if x.attrib.get('id')=='01Z3e');assert '5303' in w.attrib['lemma'].split('/') and w.attrib['id'] in prior['source_token_ids']
 p3,b3=pin('sources/flood/swete-genesis-06-09.tsv','fa051bc62e702a28904b58b09d293176db97f53636425b48b337bcbc6c2be4b7')
 gr6=next(r['text'] for r in rows(p3) if r['chapter']=='6' and r['verse']=='4')
 assert norm('γιγαντες') in norm(gr6) and norm('γιγαντας') in norm(gr['13.33'])
 assert norm('Εναχ') not in norm(gr['13.33']) and norm('בני ענק מן הנפלים') in norm(hb['13.33']['text'])
 p4,b4=pin('evidence/numbers-signals-spirit-prophecy.json','375ba49a59133e97ecea0c45c2fc6d500107d3e7f6cd65abbe2e318fd957a253')
 ru=json.loads(b4)['constraints']['lexical'];assert ru['lemma']=='7307'
 assert norm('πνευμα ετερον') in norm(gr['14.24'])
 assert norm('οινον') not in norm(gr['15.10']) and norm('σπονδ') not in norm(gr['15.10'])
 assert norm('αφεθ') not in norm(gr['15.28']) and norm('ונסלח לו') in norm(hb['15.28']['text'])
 assert norm('εξω της παρεμβολης') not in norm(gr['15.35']) and norm('εξω της παρεμβολης') in norm(gr['15.36'])
 return {'spy_count':12,'named_survivors':2,'other_representatives':10,'days':40,'years':40,'pardon_with_consequence':True,'offerings_units':{'flour_tenths':[1,2,3],'oil_twelfths':[3,4,6],'hebrew_wine_twelfths':[3,4,6],'swete_explicit_wine_twelfths':[3,4,None]},'nephilim':{'genesis_ledger':str((ROOT/'evidence/genesis-06-ledger.json').relative_to(ROOT)),'genesis_ledger_sha256':sha(b),'genesis_candidate_sha256':prior['candidate_sha256'],'genesis_hebrew_source_sha256':sha(b2),'genesis_token':{'text':w.text,**w.attrib},'genesis_swete_source_sha256':sha(b3),'genesis_swete_text':gr6,'genesis_swete_row_sha256':sha(gr6.encode()),'numbers':bind('13.33','5303'),'status':'Reported genealogy differs by witness; no ontology, continuity, or identification inferred.'},'ruach':{'prior_ledger':str(p4.relative_to(ROOT)),'prior_ledger_sha256':sha(b4),'prior_attestations':ru['numbers_attestations'],'current':bind('14.24','7307'),'scope':'Different ruach with Caleb and wholehearted following: co-text disposition; no metaphysical conclusion.'},'explore_8446':[bind(x,'8446') for x in ('13.2','13.16','13.17','13.25','14.6','14.34','15.39')],'nephesh_5315':[bind(x,'5315') for x in ('15.27','15.28','15.30','15.31')]}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-13-15.tsv');gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
 assert list(gr)==EXPECTED and len(grows)==len(gr)
 ds=rows(S/'decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[]
 for r in ds:
  x=r['reference'];assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Num.'+x,'hebrew':hb[x],'swete':{'displayed_reference':x,'text':gr[x],'sha256':sha(gr[x].encode())},'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})

 controls=[]
 for x,h,g,note in CONTROLS:
  assert norm(h) in norm(hb[x]['text']) and norm(g) in norm(gr[x]),(x,h,g,hb[x]['text'],gr[x])
  controls.append({'reference':'Num.'+x,'hebrew_anchor':h,'swete_anchor':g,'note':note,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())})
 def evidence(x):return {'reference':'Num.'+x,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())}
 formal=[];prior=prior_evidence()
 for r in rows(S/'formal-map.tsv'):
  refs=r['references'].split()
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped reports and incompatible inference, textual witness clauses, named consequence, quantities, accountability and reminder sequence; no exhaustive theology.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/WitnessIntercessionAccountability.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-witness-intercession-accountability-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Matt.23.5', 'κρασπεδα'), ('1Cor.10.5', 'ερημω'), ('Heb.3.19', 'απιστιαν'), ('Heb.4.2', 'πιστει'), ('Heb.10.26', 'εκουσιως')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'082','base_checkpoint':'081','book':'Numbers','source_registry':'sources/numbers-witness-intercession-accountability/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'mapping':{x:x for x in EXPECTED},'note':'All displayed rows retained; label agreement does not imply semantic equivalence. Preserve attributed reports, Nephilim witness difference, pardon and consequence, absent Greek clauses and scoped intent.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.13.30–14.38', 'target': 'Heb.3.7–19; 4.1–3', 'relation': 'Wilderness unbelief and entry/rest; Hebrews cites psalm and develops argument, not automatic identity.'}, {'source': 'Num.14.1–38', 'target': '1Cor.10.5–11', 'relation': 'Wilderness example; not all events correspond to Numbers 14.'}, {'source': 'Num.15.22–31', 'target': 'Heb.10.26–31', 'relation': 'Deliberate offense reception comparison; no automatic equivalence of legal regimes or every intentional action.'}, {'source': 'Num.15.38–40', 'target': 'Matt.23.5', 'relation': 'Tassels and public display; no rejection of the original memorial purpose.'}],'constraints':constraints(hb,gr),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 13–15','','Checkpoint 082; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
