"""Checkpoint 087: Numbers 28–30, appointed offerings, vows."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-appointed-offerings-vows'
OUT=ROOT/'evidence/numbers-appointed-offerings-vows.json'; DRAFT=ROOT/'translation/numbers-28-30-candidate.md'
PINS={'OSHB-Numbers-28-30.xml': 'f05ebf4287a86ff6f667c86e0c7a857e40e4e1b25b2c119c55abe341611321fb', 'Swete-Numbers-28-30.tsv': '936c1795705f5494a6a9ea544ec3a03227bb28460665b7c64aa36e53f5a2fcc8', 'Nestle1904-appointed-offerings-vows-reception.xml': '9571978175def7bc298d0d7528cf463020fc3612da2386e5b36bb824bb6a3ddf'}
EXPECTED=[f'{c}.{v}' for c,n in [(28,31),(29,39),(30,17)] for v in range(1,n+1)]
NT=['Matt.5.33', 'Matt.5.34', 'Matt.5.35', 'Matt.5.36', 'Matt.5.37', 'John.7.2', 'John.7.37', 'John.7.38', 'John.7.39', 'Acts.2.1', '1Cor.5.7', '1Cor.5.8', 'Heb.9.6', 'Heb.9.7', 'Heb.10.1', 'Heb.10.3', 'Heb.10.4', 'Heb.10.11', 'Heb.10.12', 'Heb.10.14', 'Jas.5.12']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-28-30.xml').getroot().findall('.//{*}verse'):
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



GREEK_EXPECTED=[f'{c}.{v}' for c,n in [(28,31),(29,40),(30,16)] for v in range(1,n+1)]
MAP={x:x for x in EXPECTED};MAP['30.1']='29.40'
for v in range(2,18): MAP[f'30.{v}']=f'30.{v-1}'
assert set(MAP.values())==set(GREEK_EXPECTED) and len(MAP)==len(set(MAP.values()))
def registry():
 return {'checkpoint': '087', 'sources': [{'path': 'sources/numbers-appointed-offerings-vows/OSHB-Numbers-28-30.xml', 'sha256': 'f05ebf4287a86ff6f667c86e0c7a857e40e4e1b25b2c119c55abe341611321fb', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-appointed-offerings-vows/Swete-Numbers-28-30.tsv', 'sha256': '936c1795705f5494a6a9ea544ec3a03227bb28460665b7c64aa36e53f5a2fcc8', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/28.htm, 29.htm, 30.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-appointed-offerings-vows/Nestle1904-appointed-offerings-vows-reception.xml', 'sha256': '9571978175def7bc298d0d7528cf463020fc3612da2386e5b36bb824bb6a3ddf', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/01-matthew.xml': '06088037280bbaa43359d063424e735e6c13787c', 'xml/04-john.xml': '493035c724ab2df8c14aaf962d62161524c7460b', 'xml/05-acts.xml': 'cabe645b749a59b747bafef3a68d8380ed4d3744', 'xml/07-1corinthians.xml': 'fc48dc627d5faaae96e552805887fd1652950271', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6', 'xml/20-james.xml': 'dcd9632e65dc40ba244f5b2fbf3c142af94d0082'}}]}
CONTROLS=[['28.2', 'קרבני לחמי לאשי', 'Τα δωρα μου δοματα μου καρπωματα μου', 'Offering food divergence.'], ['28.2', 'במועדו', 'εν ταις εορταις μου', 'Appointed time vs feasts.'], ['28.3', 'כבשים בני שנה תמימם שנים ליום עלה תמיד', 'αμνους ενιαυσιους αμωμους δυο την ημεραν εις ολοκαυτωσιν ενδελεχως', 'Daily pair.'], ['28.4', 'את הכבש אחד תעשה בבקר', 'τον αμνον τον ενα ποιησεις το πρωι', 'Morning.'], ['28.4', 'ואת הכבש השני תעשה בין הערבים', 'και τον αμνον τον δευτερον ποιησεις το προς εσπεραν', 'Evening.'], ['28.5', 'ועשירית האיפה סלת למנחה', 'το δεκατον του οιφι σεμιδαλιν εις θυσιαν', 'Grain tenth.'], ['28.5', 'רביעת ההין', 'εν τεταρτω του ειν', 'Oil quarter.'], ['28.6', 'העשיה בהר סיני', 'η γενομενη εν τω ορει Σεινα', 'Sinai continuity.'], ['28.7', 'רביעת ההין לכבש האחד', 'το τεταρτον του ειν τω αμνω τω ενι', 'Libation rate.'], ['28.7', 'הסך נסך שכר ליהוה', 'σπεισεις σπονδην σικερα Κυριω', 'Strong drink.'], ['28.8', 'כמנחת הבקר וכנסכו', 'κατα την θυσιαν αυτου και κατα την σπονδην αυτου', 'Evening parallels morning.'], ['28.9', 'שני כבשים בני שנה תמימם', 'δυο αμνους ενιαυσιους αμωμους', 'Sabbath pair.'], ['28.9', 'ושני עשרנים סלת', 'και δυο δεκατα σεμιδαλεως', 'Sabbath flour.'], ['28.10', 'על עלת התמיד', 'επι της ολοκαυτωσεως της δια παντος', 'Additional.'], ['28.11', 'פרים בני בקר שנים ואיל אחד כבשים בני שנה שבעה', 'μοσχους εκ βοων δυο και κριον ενα αμνους ενιαυσιους επτα', 'Monthly composition.'], ['28.12', 'שלשה עשרנים', 'τρια δεκατα', 'Bull rate.'], ['28.12', 'ושני עשרנים', 'και δυο δεκατα', 'Ram rate.'], ['28.13', 'ועשרן עשרון', 'δεκατον', 'Lamb rate.'], ['28.14', 'חצי ההין יהיה לפר', 'το ημισυ του ειν εσται τω μοσχω', 'Half hin.'], ['28.14', 'ושלישת ההין לאיל', 'και το τριτον του ειν εσται τω κριω', 'Third hin.'], ['28.14', 'ורביעת ההין לכבש יין', 'και το τεταρτον του ειν εσται τω αμνω τω ενι οινου', 'Quarter hin wine.'], ['28.15', 'ושעיר עזים אחד לחטאת', 'και χιμαρον εξ αιγων ενα περι αμαρτιας', 'Goat.'], ['28.15', 'על עלת התמיד', 'επι της ολοκαυτωσεως της δια παντος', 'Additional.'], ['28.16', 'בחדש הראשון בארבעה עשר יום לחדש פסח', 'εν τω μηνι τω πρωτω τεσσαρεσκαιδεκατη ημερα του μηνος πασχα', 'Passover date.'], ['28.17', 'ובחמשה עשר יום לחדש הזה חג שבעת ימים', 'τη πεντεκαιδεκατη ημερα του μηνος τουτου εορτη επτα ημερας', 'Feast day and duration.'], ['28.18', 'ביום הראשון מקרא קדש', 'η ημερα η πρωτη επικλητος αγια', 'Convocation.'], ['28.18', 'כל מלאכת עבדה לא תעשו', 'παν εργον λατρευτον ου ποιησετε', 'Work of service.'], ['28.19', 'פרים בני בקר שנים ואיל אחד ושבעה כבשים בני שנה', 'μοσχους εκ βοων δυο κριον ενα αμνους ενιαυσιους ζ', 'Feast quantities.'], ['28.20', 'שלשה עשרנים לפר ושני עשרנים לאיל', 'τρια δεκατα τω μοσχω τω ενι και δυο δεκατα τω κριω τω ενι', 'Rates.'], ['28.21', 'עשרון עשרון', 'δεκατον δεκατον', 'Each lamb.'], ['28.22', 'ושעיר חטאת אחד לכפר עליכם', 'και χιμαρον εξ αιγων ενα περι αμαρτιας εξιλασασθαι περι υμων', 'Atonement.'], ['28.23', 'מלבד עלת הבקר', 'πλην της ολοκαυτωσεως της δια παντος της πρωινης', 'Besides daily.'], ['28.24', 'ליום שבעת ימים', 'την ημεραν εις τας επτα ημερας', 'Seven per-day repetitions.'], ['28.25', 'וביום השביעי מקרא קדש', 'η ημερα η εβδομη κλητη αγια', 'Seventh day.'], ['28.26', 'וביום הבכורים בהקריבכם מנחה חדשה ליהוה', 'τη ημερα των νεων οταν προσφερητε θυσιαν νεαν Κυριω', 'New grain and firstfruits.'], ['28.27', 'פרים בני בקר שנים איל אחד שבעה כבשים בני שנה', 'μοσχους εκ βοων δυο κριον ενα επτα αμνους ενιαυσιους', 'Firstfruits composition.'], ['28.30', 'שעיר עזים אחד לכפר עליכם', 'και χιμαρον εξ αιγων ενα περι αμαρτιας εξιλασασθαι περι υμων', 'Greek sin phrase addition.'], ['28.31', 'מלבד עלת התמיד', 'πλην του ολοκαυτωματος του δια παντος', 'Additional.'], ['29.1', 'בחדש השביעי באחד לחדש', 'τω μηνι τω εβδομω μια του μηνος', 'Signal date.'], ['29.1', 'יום תרועה', 'ημερα σημασιας', 'Sound/signal.'], ['29.2', 'פר בן בקר אחד איל אחד כבשים בני שנה שבעה', 'μοσχον ενα εκ βοων κριον ενα αμνους ενιαυσιους ζ', 'Signal quantities.'], ['29.5', 'ושעיר עזים אחד חטאת לכפר עליכם', 'και χιμαρον εξ αιγων ενα περι αμαρτιας εξιλασασθαι περι υμων', 'Goat and atonement.'], ['29.6', 'מלבד עלת החדש', 'πλην των ολοκαυτωματων της νουμηνιας', 'Additional to month.'], ['29.6', 'ועלת התמיד', 'και τα ολοκαυτωματα δια παντος', 'Additional to continuous.'], ['29.7', 'ובעשור לחדש השביעי הזה', 'τη δεκατη του μηνος τουτου', 'Seventh omitted Greek.'], ['29.7', 'ועניתם את נפשתיכם', 'και κακωσετε τας ψυχας υμων', 'Afflict nephesh.'], ['29.7', 'כל מלאכה לא תעשו', 'και παν εργον ου ποιησετε', 'No work.'], ['29.8', 'פר בן בקר אחד איל אחד כבשים בני שנה שבעה', 'μοσχον ενα εκ βοων κριον ενα αμνους ενιαυσιους επτα', 'Atonement-day extra quantities.'], ['29.11', 'מלבד חטאת הכפרים', 'πλην το περι της αμαρτιας της εξιλασεως', 'Separate sin of atonements.'], ['29.12', 'ובחמשה עשר יום לחדש השביעי', 'τη πεντεκαιδεκατη ημερα του μηνος του εβδομου τουτου', 'Feast start.'], ['29.12', 'וחגתם חג ליהוה שבעת ימים', 'και εορτασατε αυτην εορτην Κυριου επτα ημερας', 'Seven days.'], ['29.13', 'פרים בני בקר שלשה עשר אילם שנים כבשים בני שנה ארבעה עשר', 'μοσχους εκ βοων τρεις και δεκα κριους δυο αμνους ενιαυσιους ιδ', 'Day 1 quantities.'], ['29.14', 'שלשה עשרנים לפר האחד לשלשה עשר פרים', 'τρια δεκατα τω μοσχω τω ενι τοις τρισκαιδεκα μοσχοις', 'Bull rate.'], ['29.14', 'שני עשרנים לאיל האחד לשני האילם', 'δυο δεκατα τω κριω τω ενι επι τους δυο κριους', 'Ram rate.'], ['29.15', 'ועשרון עשרון לכבש האחד לארבעה עשר כבשים', 'δεκατον δεκατον τω αμνω τω ενι επι τους ιδ αμνους', 'Lamb rate.'], ['29.16', 'ושעיר עזים אחד חטאת מלבד עלת התמיד', 'και χιμαρον εξ αιγων ενα περι αμαρτιας πλην της ολοκαυτωσεως της δια παντος', 'Day 1 goat and additive.'], ['29.17', 'פרים בני בקר שנים עשר אילם שנים כבשים בני שנה ארבעה עשר', 'μοσχους ιβ κριους β αμνους ενιαυσιους ιδ', 'Day 2 quantities.'], ['29.18', 'במספרם כמשפט', 'κατα αριθμον αυτων κατα την συνκρισιν αυτων', 'By number and ordinance.'], ['29.19', 'ושעיר עזים אחד חטאת מלבד עלת התמיד', 'και χιμαρον εξ αιγων ενα περι αμαρτιας πλην της ολοκαυτωσεως της δια παντος', 'Day 2 goat.'], ['29.20', 'פרים עשתי עשר אילם שנים כבשים בני שנה ארבעה עשר', 'μοσχους ια κριους δυο αμνους ενιαυσιους ιδ', 'Day 3 quantities.'], ['29.22', 'ושעיר חטאת אחד מלבד עלת התמיד', 'και χιμαρον εξ αιγων ενα περι αμαρτιας πλην της ολοκαυτωσεως της δια παντος', 'Day 3 goat.'], ['29.23', 'פרים עשרה אילם שנים כבשים בני שנה ארבעה עשר', 'μοσχους δεκα κριους δυο αμνους ενιαυσιους ιδ', 'Day 4 quantities.'], ['29.25', 'ושעיר עזים אחד חטאת מלבד עלת התמיד', 'και χιμαρον εξ αιγων ενα περι αμαρτιας πλην της ολοκαυτωσεως της δια παντος', 'Day 4 goat.'], ['29.26', 'פרים תשעה אילם שנים כבשים בני שנה ארבעה עשר', 'μοσχους εννεα κριους β αμνους ενιαυσιους ιδ', 'Day 5 quantities.'], ['29.28', 'ושעיר חטאת אחד מלבד עלת התמיד', 'και χιμαρον εξ αιγων ενα περι αμαρτιας πλην της ολοκαυτωσεως της δια παντος', 'Day 5 goat.'], ['29.29', 'פרים שמנה אילם שנים כבשים בני שנה ארבעה עשר', 'μοσχους οκτω κριους δυο αμνους ενιαυσιους δεκα τεσσαρες', 'Day 6 quantities.'], ['29.31', 'ושעיר חטאת אחד מלבד עלת התמיד', 'και χιμαρον εξ αιγων ενα περι αμαρτιας πλην της ολοκαυτωσεως της δια παντος', 'Day 6 goat.'], ['29.32', 'פרים שבעה אילם שנים כבשים בני שנה ארבעה עשר', 'μοσχους επτα κριους δυο αμνους ενιαυσιους ιδ', 'Day 7 quantities.'], ['29.34', 'ושעיר חטאת אחד מלבד עלת התמיד', 'και χιμαρον εξ αιγων ενα περι αμαρτιας πλην της ολοκαυτωσεως της δια παντος', 'Day 7 goat.'], ['29.35', 'ביום השמיני עצרת', 'τη ημερα τη ογδοη εξοδιον', 'Eighth assembly.'], ['29.36', 'פר אחד איל אחד כבשים בני שנה שבעה', 'μοσχον ενα κριον ενα αμνους ενιαυσιους επτα', 'Eighth quantities.'], ['29.38', 'ושעיר חטאת אחד מלבד עלת התמיד', 'και χιμαρον εξ αιγων ενα περι αμαρτιας πλην της ολοκαυτωσεως της δια παντος', 'Day 8 goat.'], ['29.39', 'במועדיכם לבד מנדריכם ונדבתיכם', 'εν ταις εορταις υμων πλην των ευχων υμων και τα εκουσια υμων', 'Appointed and voluntary distinct.'], ['29.39', 'לעלתיכם ולמנחתיכם ולנסכיכם ולשלמיכם', 'και τα ολοκαυτωματα υμων και τας θυσιας υμων και τας σπονδας υμων και τα σωτηρια υμων', 'Offering types.'], ['30.1', 'ויאמר משה אל בני ישראל', 'Και ελαλησεν Μωυσης τοις υιοις Ισραηλ', 'Hebrew 30:1 maps Greek 29:40.'], ['30.2', 'ראשי המטות', 'τους αρχοντας των φυλων', 'Tribe heads.'], ['30.3', 'ידר נדר ליהוה', 'ευξηται ευχην Κυριω', 'Vow.'], ['30.3', 'או השבע שבעה לאסר אסר על נפשו', 'η ομοση ορκον ορισμω η ορισηται περι της ψυχης αυτου', 'Oath and binding on nephesh.'], ['30.3', 'לא יחל דברו', 'ου βεβηλωσει το ρημα αυτου', 'Do not profane word.'], ['30.3', 'ככל היצא מפיו יעשה', 'παντα οσα εαν εξελθη εκ του στοματος αυτου ποιησει', 'Perform spoken obligation.'], ['30.4', 'בבית אביה בנעריה', 'εν τω οικω του πατρος αυτης εν τη νεοτητι αυτης', 'Scope daughter.'], ['30.5', 'והחריש לה אביה וקמו כל נדריה', 'και παρασιωπηση αυτης ο πατηρ και στησονται πασαι αι ευχαι αυτης', 'Silence.'], ['30.6', 'ביום שמעו', 'η αν ημερα ακουση', 'Hearing day.'], ['30.6', 'לא יקום ויהוה יסלח לה', 'ου στησονται και Κυριος καθαριει αυτην', 'Forgive vs cleanse.'], ['30.7', 'מבטא שפתיה', 'την διαστολην των χειλεων αυτης', 'Utterance.'], ['30.8', 'ביום שמעו והחריש לה', 'και παρασιωπηση αυτη η αν ημερα ακουση', 'Silence after hearing.'], ['30.9', 'ביום שמע אישה', 'ο ανηρ αυτης η εαν ημερα ακουση', 'Hearing day.'], ['30.9', 'ויהוה יסלח לה', 'και Κυριος καθαριει αυτην', 'Forgiveness vs cleansing.'], ['30.10', 'ונדר אלמנה וגרושה', 'και ευχη χηρας και εκβεβλημενης', 'Widow and divorced.'], ['30.10', 'כל אשר אסרה על נפשה יקום עליה', 'οσα αν ευξηται κατα της ψυχης αυτης μενουσιν αυτη', 'Stands.'], ['30.11', 'בית אישה נדרה', 'εν τω οικω του ανδρος αυτης η ευχη αυτης', 'Married house.'], ['30.12', 'והחרש לה לא הניא אתה', 'και παρασιωπηση αυτη και μη ανανευση αυτη', 'Silence and no restraint.'], ['30.13', 'אישה ביום שמעו', 'ο ανηρ αυτης η αν ημερα ακουση', 'Hearing day.'], ['30.13', 'ויהוה יסלח לה', 'και Κυριος καθαρισει αυτην', 'Forgiveness vs cleansing.'], ['30.14', 'לענת נפש', 'κακωσαι ψυχην', 'Afflict nephesh.'], ['30.14', 'אישה יקימנו ואישה יפרנו', 'ο ανηρ αυτης στησει αυτη και ο ανηρ αυτης περιελει', 'Establish/annul.'], ['30.15', 'מיום אל יום', 'ημεραν εξ ημερας', 'Day to day.'], ['30.15', 'ביום שמעו', 'τη ημερα ην ηκουσεν', 'Day heard.'], ['30.16', 'אחרי שמעו', 'μετα την ημεραν ην ηκουσεν', 'Later cancellation.'], ['30.16', 'ונשא את עונה', 'και λημψεται την αμαρτιαν αυτου', 'Her iniquity vs his sin.'], ['30.17', 'בין איש לאשתו בין אב לבתו בנעריה בית אביה', 'ανα μεσον ανδρος και γυναικος αυτου και ανα μεσον πατρος και θυγατρος εν νεοτητι εν οικω πατρος', 'Named relationships.']]

PRIOR={
'exodus-priesthood.json':('7f605eaaab685fdab29b394599a50ff8ceb91aedc9e4fa60e8e0ec64c6130e17',['Exod.29.38','Exod.29.39','Exod.29.40','Exod.29.41','Exod.29.42']),
'leviticus-appointed-times.json':('515b8692b4dda4a003098996cbe20d0501bffe34e8572142d96e60cb63362009',['Lev.23.5','Lev.23.6','Lev.23.7','Lev.23.8','Lev.23.15','Lev.23.16','Lev.23.21','Lev.23.24','Lev.23.27','Lev.23.28','Lev.23.34','Lev.23.35','Lev.23.36','Lev.23.37','Lev.23.38']),
'leviticus-atonement.json':('5a9528a15585be65de18076c5355b7706127a035bafbce451a98a26fa83b6bf2',['Lev.16.29','Lev.16.30','Lev.16.31','Lev.16.34']),
'numbers-witness-intercession-accountability.json':('2bb64db49387631da56bfa210ed31bdfe4b0f1090ac77782f7e83522faeaf9ce',['Num.15.4','Num.15.5','Num.15.6','Num.15.7','Num.15.8','Num.15.9','Num.15.10','Num.15.25','Num.15.26','Num.15.28']),
'numbers-sanctuary-restitution-nazirite.json':('46833945b3c4011fed75be5bf80b3e017336853207dd436feaa1a9387f3119b1',['Num.6.2','Num.6.13','Num.6.14','Num.6.21']),
'numbers-peor-census-succession.json':('3cbfecf62dec105449713e7e08c65297d9ac6f85c629d772cbb4be433f5226c2',['Num.25.12','Num.25.13'])}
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
  n=r['theorem']
  if n.startswith('daily'): ks=['exodus-priesthood.json','numbers-witness-intercession-accountability.json']
  elif n.startswith(('month','sabbath','unleavened','signal','passover','eighth','firstfruits','seventh')) or 'feast' in n:ks=['leviticus-appointed-times.json','numbers-witness-intercession-accountability.json']
  elif n.startswith('atonement'):ks=['leviticus-atonement.json','leviticus-appointed-times.json','numbers-peor-census-succession.json']
  else:ks=['numbers-sanctuary-restitution-nazirite.json','numbers-witness-intercession-accountability.json']
  out[n]=[p[k] for k in ks]
 return out
def constraints(hb,gr):
 def bind(ref,lemma):
  ts=[t for t in hb[ref]['tokens'] if lemma in t.get('lemma','').split('/')]
  assert ts,(ref,lemma)
  return {'reference':'Num.'+ref,'tokens':ts,'hebrew_sha256':hb[ref]['sha256'],'swete_sha256':sha(gr[ref].encode())}
 def ev(x):return {'reference':'Num.'+x,'swete_displayed_reference':MAP[x],'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())}
 def prior_tok(n,ref,lemma):
  b=(ROOT/'evidence'/n).read_bytes();assert sha(b)==PRIOR[n][0]
  r=next(x for x in json.loads(b)['decisions'] if x['reference']==ref)
  ts=[t for t in r['hebrew']['tokens'] if lemma in t.get('lemma','').split('/')]
  assert ts,(n,ref,lemma)
  return {'reference':ref,'tokens':ts,'hebrew_sha256':r['hebrew']['sha256'],'swete_sha256':r['swete']['sha256'],'ledger_sha256':PRIOR[n][0]}
 days=[]
 for i,(ref,goat,b) in enumerate(zip(['29.13','29.17','29.20','29.23','29.26','29.29','29.32','29.36'],['29.16','29.19','29.22','29.25','29.28','29.31','29.34','29.38'],[13,12,11,10,9,8,7,1]),1):
  days.append({'day':i,'bulls':b,'rams':2 if i<8 else 1,'lambs':14 if i<8 else 7,'goats':1,'quantity_witness':ev(ref),'goat_witness':ev(goat)})
 for x,spelling in [('28.19','ζ᾽'),('29.2','ζ᾽'),('29.13','ιδ᾽'),('29.17','ιβ᾽'),('29.20','ια᾽'),('29.26','β᾽'),('29.32','ιδ᾽')]:assert spelling in gr[x],(x,spelling)
 seven=[sum(d[k] for d in days[:7]) for k in ('bulls','rams','lambs','goats')]
 eight=[sum(d[k] for d in days) for k in ('bulls','rams','lambs','goats')]
 assert seven==[70,14,98,7] and eight==[71,15,105,8]
 grain=lambda a:3*a[0]+2*a[1]+a[2]
 wine=lambda a:6*a[0]+4*a[1]+3*a[2]
 assert grain(seven)==336 and grain(eight)==348 and wine(seven)==770 and wine(eight)==801
 return {'prior_witnesses':prior_records(),'offerings':{'daily':[0,0,2,0],'sabbath_extra':[0,0,2,0],'month_extra':[2,1,7,1],'unleavened_extra_per_day':[2,1,7,1],'firstfruits_extra':[2,1,7,1],'signal_extra':[1,1,7,1],'atonement_extra':[1,1,7,1],'animal_order':['bulls','rams','lambs','goats'],'days':days,'seven_total':seven,'eight_total':eight,'grain_tenths_seven':grain(seven),'grain_tenths_eight':grain(eight),'wine_twelfths_seven_if_rates_applied':wine(seven),'wine_twelfths_eight_if_rates_applied':wine(eight),'scope':'Explicit feast extras only; daily, Sabbath and monthly layers separately; wine values are conditional arithmetic using Num.15:5,7,10 and 28:14. Num.28:7 names shekhar not wine. No inferred full-year calendar or collision schedule.','rate_refs':[ev(x) for x in ['28.5','28.7','28.12','28.13','28.14','29.14','29.15']],'shekhar':bind('28.7','7941'),'moed':[bind('28.2','4150'),bind('29.39','4150')]},'calendar':{'passover':[1,14],'unleavened_start':[1,15],'unleavened_last_calculated':[1,21],'signal':[7,1],'atonement':[7,10],'feast_start':[7,15],'eighth_calculated':[7,22],'firstfruits':'Day of firstfruits; Num.28:26 does not supply a fixed month-day; Lev.23:15–16 count witness remains distinct.','teruah':bind('29.1','8643')},'nephesh':{'afflict_current':[bind('29.7','5315'),bind('30.14','5315')],'afflict_verb':[bind('29.7','6031 b'),bind('30.14','6031 b')],'binding':[bind(x,'5315') for x in ['30.3','30.5','30.6','30.7','30.8','30.9','30.10','30.11','30.12','30.13']],'prior_afflict':[prior_tok('leviticus-atonement.json','Lev.16.29','5315'),prior_tok('leviticus-appointed-times.json','Lev.23.27','5315')],'scope':'Lexical continuity with psyche; no immaterial ontology inferred and no fasting instructions added.'},'atonement':{'kipper':[bind(x,'3722 a') for x in ['28.22','28.30','29.5']],'prior_peor':prior_tok('numbers-peor-census-succession.json','Num.25.13','3722 a'),'separate_kippurim':bind('29.11','3725')},'vows':{'neder':bind('30.3','5088'),'oath':bind('30.3','7621'),'bond':bind('30.3','632'),'forgive':[bind(x,'5545') for x in ['30.6','30.9','30.13']],'prior_nazirite':prior_tok('numbers-sanctuary-restitution-nazirite.json','Num.6.2','5088'),'later_liability':{'hebrew':bind('30.16','5771'),'greek_native':'30.15','greek_phrase':'την αμαρτιαν αυτου','scope':'Hebrew her iniquity; Swete his sin; later annulment liability named; no retroactive status inferred.'},'timing':'Silence on hearing day establishes; restraint/annulment on hearing day prevents standing in named cases; husband later liability distinct. Daughter later outcome not specified. Widow and divorcee independent. No modern legal conclusion.'},'release_scope':'Witness projections only, not a comprehensive legal or theological system.'}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-28-30.tsv');native_gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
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
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Named quantity arithmetic, calendar dates, specified vow cases only; no inferred exhaustive calendar, ontology, or law.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/AppointedOfferingsVows.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-appointed-offerings-vows-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Matt.5.33', 'ουκ επιορκησεις'), ('Matt.5.34', 'μη ομοσαι ολως'), ('Jas.5.12', 'μη ομνυετε'), ('John.7.2', 'σκηνοπηγια'), ('Acts.2.1', 'πεντηκοστης'), ('1Cor.5.7', 'πασχα'), ('Heb.10.11', 'καθ ημεραν')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'087','base_checkpoint':'086','book':'Numbers','source_registry':'sources/numbers-appointed-offerings-vows/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(native_gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':GREEK_EXPECTED,'mapping':MAP,'note':'Hebrew 30:1 maps to Swete 29:40; Hebrew 30:2–17 maps to Swete 30:1–16. Both total 87 rows; native labels retained.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.28.16–25', 'target': '1Cor.5.7–8', 'relation': 'Passover and unleavened bread reception; later ethical and messianic analogy distinct from calendrical ordinance.'}, {'source': 'Num.28.26; Lev.23.15–16', 'target': 'Acts.2.1', 'relation': 'Weeks/firstfruits and Pentecost calendar comparison; no imposed fixed date.'}, {'source': 'Num.29.12–38; Lev.23.34–36', 'target': 'John.7.2,37–39', 'relation': 'Booths explicitly named; final great day and water/spirit imagery; no forced identification of which day.'}, {'source': 'Num.28.3–8; 29.11; Lev.16', 'target': 'Heb.9.6–7; 10.1,3–4,11–12,14', 'relation': 'Repeated service and annual atonement compared to stated contrast with Christ offering; separate ritual and reception claims.'}, {'source': 'Num.30.3–17', 'target': 'Matt.5.33–37; Jas.5.12', 'relation': 'Spoken obligation and oath restrictions; distinct historical audiences; no forced universal cancellation or automatic continuity.'}],'constraints':constraints(hb,gr),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 28–30','','Checkpoint 087; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
