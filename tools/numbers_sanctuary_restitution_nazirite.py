"""Checkpoint 079: Numbers 4–6, sanctuary service, restitution and Nazirite vow."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-sanctuary-restitution-nazirite'
OUT=ROOT/'evidence/numbers-sanctuary-restitution-nazirite.json'; DRAFT=ROOT/'translation/numbers-4-6-candidate.md'
PINS={'OSHB-Numbers-4-6.xml': 'cc9615f1f8fd71bed59daf660c5d0246d349eabdc048dc34bc0d68cd4d40d1e2', 'Swete-Numbers-4-6.tsv': 'c9b5d4e3584cbb97222cc0334ebf64e48de2ad16195ecce700ba36a1221beedb', 'Nestle1904-sanctuary-restitution-nazirite-reception.xml': '659c62c0e98b7641e011bb1a67b152225fe86d4b8a418b2fde2c20eae6621b84'}
EXPECTED=[f'{c}.{v}' for c,n in [(4,49),(5,31),(6,27)] for v in range(1,n+1)]
NT=['Luke.1.13', 'Luke.1.14', 'Luke.1.15', 'Luke.1.16', 'Luke.1.17', 'Acts.21.23', 'Acts.21.24', 'Acts.21.25', 'Acts.21.26', 'Heb.9.6', 'Heb.9.7', 'Heb.9.8', 'Heb.9.9', 'Heb.9.10', 'Gal.3.13', 'Gal.3.14', 'Jas.5.16']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-4-6.xml').getroot().findall('.//{*}verse'):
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
 return {'checkpoint': '079', 'sources': [{'path': 'sources/numbers-sanctuary-restitution-nazirite/OSHB-Numbers-4-6.xml', 'sha256': 'cc9615f1f8fd71bed59daf660c5d0246d349eabdc048dc34bc0d68cd4d40d1e2', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-sanctuary-restitution-nazirite/Swete-Numbers-4-6.tsv', 'sha256': 'c9b5d4e3584cbb97222cc0334ebf64e48de2ad16195ecce700ba36a1221beedb', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/4.htm, 5.htm, 6.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-sanctuary-restitution-nazirite/Nestle1904-sanctuary-restitution-nazirite-reception.xml', 'sha256': '659c62c0e98b7641e011bb1a67b152225fe86d4b8a418b2fde2c20eae6621b84', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/03-luke.xml': 'e3691b4f82e4d64d5e02a8847de119862184010a', 'xml/05-acts.xml': 'cabe645b749a59b747bafef3a68d8380ed4d3744', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6', 'xml/09-galatians.xml': '0450f4684782d4d7d41132644107643da7052a98', 'xml/20-james.xml': 'dcd9632e65dc40ba244f5b2fbf3c142af94d0082'}}]}
CONTROLS=[['4.2', 'בני קהת מתוך בני לוי', 'των υιων Κααθ εκ μεσου υιων Λευει', 'Kohath census'], ['4.3', 'מבן שלשים שנה ומעלה ועד בן חמשים שנה', 'απο εικοσι και πεντε ετων και επανω και εως πεντηκοντα ετων', 'Thirty / twenty-five, upper fifty'], ['4.4', 'קדש הקדשים', 'αγιον των αγιων', 'Most holy'], ['4.5', 'וכסו בה את ארן העדת', 'κατακαλυψουσιν εν αυτω την κιβωτον του μαρτυριου', 'Cover ark'], ['4.6', 'כסוי עור תחש', 'κατακαλυμμα δερμα υακινθινον', 'Taḥash / blue skin'], ['4.7', 'בגד תכלת', 'ιματιον ολοπορφυρον', 'Blue / purple'], ['4.7', 'ולחם התמיד עליו יהיה', 'οι αρτοι οι δια παντος επ αυτης εσονται', 'Continual bread'], ['4.9', 'מנרת המאור', 'την λυχνιαν την φωτιζουσαν', 'Lampstand'], ['4.11', 'מזבח הזהב', 'το θυσιαστηριον το χρυσουν', 'Gold altar'], ['4.13', 'ודשנו את המזבח', 'τον καλυπτηρα επιθησει επι το θυσιαστηριον', 'Ash removal / cover'], ['4.14', 'כל כלי המזבח', 'παντα τα σκευη του θυσιαστηριου', 'Altar vessels'], ['4.14', 'ושמו בדיו', 'και συνκαλυψουσιν τον λουτηρα και την βασιν αυτου', 'Greek additional laver clause'], ['4.15', 'וכלה אהרן ובניו לכסת את הקדש', 'συντελεσουσιν Ααρων και οι υιοι αυτου καλυπτοντες τα αγια', 'Completion of covering'], ['4.15', 'ואחרי כן יבאו בני קהת לשאת', 'και μετα ταυτα εισελευσονται υιοι Κααθ αιρειν', 'Afterward carrying'], ['4.15', 'ולא יגעו אל הקדש ומתו', 'ουχ αψονται των αγιων ινα μη αποθανωσιν', 'Holy touch restriction'], ['4.16', 'פקדת כל המשכן', 'η επισκοπη ολης της σκηνης', 'Whole dwelling oversight'], ['4.18', 'אל תכריתו', 'μη ολεθρευσητε', 'Preservation'], ['4.19', 'וחיו ולא ימתו', 'ζησονται και ου μη αποθανωσιν', 'Preservation aim'], ['4.19', 'איש איש על עבדתו ואל משאו', 'εκαστον κατα την αναφοραν αυτου', 'Individually assigned'], ['4.20', 'לראות כבלע את הקדש', 'ιδειν εξαπινα τα αγια', 'Covering / suddenly'], ['4.23', 'מבן שלשים שנה ומעלה עד בן חמשים שנה', 'απο πεντε και εικοσαετους και επανω εως πεντηκονταετους', 'Age'], ['4.24', 'לעבד ולמשא', 'λειτουργειν και αιρειν', 'Service/load'], ['4.25', 'יריעת המשכן', 'τας δερρεις της σκηνης', 'Curtains'], ['4.26', 'ואת מיתריהם', 'και τα περισσα', 'Cords versus remainder'], ['4.27', 'על פי אהרן ובניו', 'κατα στομα Ααρων και των υιων αυτου', 'Direction'], ['4.28', 'ביד איתמר', 'εν χειρι Ιθαμαρ', 'Gershon supervisor'], ['4.30', 'מבן שלשים שנה ומעלה ועד בן חמשים שנה', 'απο πεντε και εικοσαετους και επανω εως πεντηκονταετους', 'Age'], ['4.31', 'קרשי המשכן ובריחיו ועמודיו ואדניו', 'τας κεφαλιδας της σκηνης και τους μοχλους και τους στυλους αυτης και τας βασεις αυτης', 'Boards/capitals, structure'], ['4.32', 'ובשמת תפקדו', 'εξ ονοματων επισκεψασθε', 'By names'], ['4.33', 'ביד איתמר', 'εν χειρι Ιθαμαρ', 'Merari supervisor'], ['4.35', 'מבן שלשים שנה ומעלה ועד בן חמשים שנה', 'απο πεντε και εικοσαετους και επανω εως πεντηκονταετους', 'Age'], ['4.36', 'אלפים שבע מאות וחמשים', 'δισχιλιοι διακοσιοι πεντηκοντα', '2750 / 2250'], ['4.39', 'מבן שלשים שנה ומעלה ועד בן חמשים שנה', 'απο πεντε και εικοσαετους και επανω εως πεντηκονταετους', 'Age'], ['4.40', 'אלפים ושש מאות ושלשים', 'δισχιλιοι εξακοσιοι τριακοντα', '2630'], ['4.43', 'מבן שלשים שנה ומעלה ועד בן חמשים שנה', 'απο πεντε και εικοσαετους και επανω εως πεντηκονταετους', 'Age'], ['4.44', 'שלשת אלפים ומאתים', 'τρισχιλιοι και διακοσιοι', '3200'], ['4.47', 'מבן שלשים שנה ומעלה ועד בן חמשים שנה', 'απο πεντε και εικοσαετους και επανω εως πεντηκονταετους', 'Age'], ['4.48', 'שמנת אלפים וחמש מאות ושמנים', 'οκτακισχιλιοι πεντακοσιοι ογδοηκοντα', 'Stated 8580'], ['4.49', 'איש איש על עבדתו ועל משאו', 'ανδρα κατ ανδρα επι των εργων αυτων και επι ων αιρουσιν αυτοι', 'Individual responsibility'], ['5.2', 'כל צרוע וכל זב וכל טמא לנפש', 'παντα λεπρον και παντα γονορρυη και παντα ακαθαρτον επι ψυχη', 'Three categories'], ['5.3', 'מזכר עד נקבה', 'απο αρσενικου εως θηλυκου', 'Both sexes'], ['5.3', 'אשר אני שכן בתוכם', 'εν οις εγω καταγινομαι εν αυτοις', 'Dwelling'], ['5.6', 'איש או אשה', 'ανηρ η γυνη', 'Both sexes'], ['5.7', 'והתודו את חטאתם', 'εξαγορευσει την αμαρτιαν', 'Confession'], ['5.7', 'בראשו וחמישתו יסף עליו', 'το κεφαλαιον και το επιπεμπτον αυτου προσθησει επ αυτο', 'Principal plus fifth'], ['5.7', 'ונתן לאשר אשם לו', 'αποδωσει τινι επλημμελησεν αυτω', 'Wronged party'], ['5.8', 'אם אין לאיש גאל', 'εαν δε μη η τω ανθρωπω ο αγχιστευων', 'No kin'], ['5.8', 'ליהוה לכהן מלבד איל הכפרים', 'Κυριω τω ιερει εσται πλην του κριου του ιλασμου', 'Priest apart from ram'], ['5.9', 'וכל תרומה', 'και πασα απαρχη', 'Contribution / first portion'], ['5.14', 'רוח קנאה', 'πνευμα ζηλωσεως', 'Jealousy'], ['5.14', 'והוא נטמאה', 'αυτη δε μεμιανται', 'Defiled possibility'], ['5.14', 'והיא לא נטמאה', 'αυτη δε μη η μεμιαμμενη', 'Not defiled possibility'], ['5.15', 'עשירת האיפה קמח שערים', 'το δεκατον του οιφι αλευρον κριθινον', 'Barley flour'], ['5.15', 'לא יצק עליו שמן ולא יתן עליו לבנה', 'ουκ επιχεει επ αυτο ελαιον ουδε επιθησει επ αυτο λιβανον', 'No oil/frankincense'], ['5.17', 'מים קדשים', 'υδωρ καθαρον ζων', 'Holy / pure living water'], ['5.18', 'ופרע את ראש האשה', 'αποκαλυψει την κεφαλην της γυναικος', 'Loosen/uncover'], ['5.19', 'הנקי ממי המרים', 'αθωα ισθι απο του υδατος του ελεγμου', 'Clear condition'], ['5.21', 'ירכך נפלת ואת בטנך צבה', 'τον μηρον σου διαπεπτωκοτα και την κοιλιαν σου πεπρησμενην', 'Literal body terms'], ['5.22', 'אמן אמן', 'γενοιτο γενοιτο', 'Twice response'], ['5.24', 'והשקה את האשה', 'ποτιει την γυναικα', 'Water mention before offering'], ['5.25', 'והניף את המנחה', 'επιθησει την θυσιαν', 'Elevation / placement'], ['5.26', 'ואחר ישקה את האשה את המים', 'και μετα ταυτα ποτιει την γυναικα το υδωρ', 'After offering'], ['5.27', 'והיתה אם נטמאה', 'και εσται εαν η μεμιαμμενη', 'Conditional outcome'], ['5.28', 'ואם לא נטמאה האשה וטהרה הוא', 'εαν δε μη μιανθη η γυνη και καθαρα η', 'Alternative'], ['5.28', 'ונקתה ונזרעה זרע', 'αθωα εσται και εκσπερματιει σπερμα', 'Clear/seed'], ['5.31', 'ונקה האיש מעון', 'αθωος εσται ο ανθρωπος απο αμαρτιας', 'Closing clause'], ['6.2', 'איש או אשה', 'ανηρ η γυνη', 'Both sexes'], ['6.2', 'נדר נזיר להזיר ליהוה', 'ευχην αφαγνισασθαι αγνειαν Κυριω', 'Vow/separation'], ['6.3', 'מיין ושכר יזיר', 'απο οινου και σικερα', 'Wine/strong drink'], ['6.4', 'מחרצנים ועד זג', 'απο στεμφυλλων εως γιγαρτου', 'Grape parts'], ['6.5', 'תער לא יעבר על ראשו', 'ξυρον ουκ επελευσεται επι την κεφαλην αυτου', 'No razor'], ['6.6', 'על נפש מת לא יבא', 'επι παση ψυχη τετελευτηκυια ουκ εισελευσεται', 'Dead person'], ['6.7', 'לאביו ולאמו לאחיו ולאחתו', 'επι πατρι και επι μητρι και επ αδελφω και επ αδελφη', 'Close kin'], ['6.8', 'קדש הוא ליהוה', 'αγιος εσται Κυριω', 'Holy to YHWH'], ['6.9', 'ביום השביעי יגלחנו', 'τη ημερα τη εβδομη ξυρηθησεται', 'Seventh day'], ['6.10', 'וביום השמיני', 'τη ημερα τη ογδοη', 'Eighth day'], ['6.11', 'אחד לחטאת ואחד לעלה', 'μιαν περι αμαρτιας και μιαν εις ολοκαυτωμα', 'Purification and ascending'], ['6.11', 'מאשר חטא על הנפש', 'περι ων ημαρτεν περι της ψυχης', 'Sin concerning dead person'], ['6.12', 'כבש בן שנתו לאשם', 'αμνον ενιαυσιον εις πλημμελιαν', 'Reparation offering'], ['6.12', 'והימים הראשנים יפלו', 'αι ημεραι αι προτεραι αλογοι εσονται', 'Credit forfeited'], ['6.13', 'ביום מלאת ימי נזרו', 'η αν ημερα πληρωση ημερας ευχης αυτου', 'Days complete'], ['6.14', 'לעלה וכבשה אחת בת שנתה תמימה לחטאת ואיל אחד תמים לשלמים', 'εις ολοκαυτωσιν και αμναδα ενιαυσιαν αμωμον μιαν εις αμαρτιαν και κριον ενα αμωμον εις σωτηριον', 'Completion offering categories'], ['6.18', 'על האש אשר תחת זבח השלמים', 'επι το πυρ ο εστιν υπο την θυσιαν του σωτηριου', 'Completion shave and fire'], ['6.20', 'ואחר ישתה הנזיר יין', 'και μετα ταυτα πιεται ο ηυγμενος οινον', 'Wine after'], ['6.21', 'מלבד אשר תשיג ידו', 'χωρις ων αν ευρη η χειρ αυτου', 'Additional means'], ['6.23', 'כה תברכו את בני ישראל', 'ουτως ευλογησετε τους υιους Ισραηλ', 'Speakers'], ['6.24', 'יברכך יהוה וישמרך', 'ευλογησαι σε Κυριος και φυλαξαι', 'Bless/keep'], ['6.25', 'יאר יהוה פניו אליך ויחנך', 'επιφαναι Κυριος το προσωπον αυτου επι σε και ελεησαι σε', 'Face/favor'], ['6.26', 'ישא יהוה פניו אליך וישם לך שלום', 'επαραι Κυριος το προσωπον αυτου επι σε και δωη σοι ειρηνην', 'Face/peace'], ['6.27', 'ושמו את שמי', 'επιθησουσιν το ονομα μου', 'Place name'], ['6.27', 'ואני אברכם', 'και εγω Κυριος ευλογησω αυτους', 'Divine blessing']]

def arithmetic():
 h=[2750,2630,3200];g=[2250,2630,3200]
 assert sum(h)==8580 and sum(g)==8080
 return {'clan_order':['Kohath','Gershon','Merari'],'hebrew_components':h,'swete_components':g,'hebrew_sum':sum(h),'swete_sum':sum(g),'stated_total_each':8580,'swete_gap':8580-sum(g),'hebrew_age':[30,50],'swete_age':[25,50],'age_references':['4.3','4.23','4.30','4.35','4.39','4.43','4.47'],'component_references':['4.36','4.40','4.44'],'status':'UNRESOLVED_WITNESS_DIVERGENCE'}
def prior_evidence():
 out={}
 for theorem,source,ref,expected in [('census_not_transport_count','numbers-census-camp-levites.json','Num.3.39','a053cffb81be13822f477d8a265f281aa8247de49d607f898a24bb7165076a39'),('reparation_fifth_agrees','leviticus-appointed-times.json','Lev.22.14',None)]:
  path=ROOT/'evidence'/source;b=path.read_bytes()
  if expected:assert sha(b)==expected
  else:
   base=ROOT/'evidence/leviticus-coverage-077.json';assert sha(base.read_bytes())=='888ece019fb56f5c46a96f1d1a37c342cd77391708d913c16823e01c384cdb3f'
   p=json.loads(base.read_text());assert sha(b)==next(x['sha256'] for x in p['segments'] if x['file']=='evidence/'+source)
  row=next(x for x in json.loads(b)['decisions'] if x['reference']==ref)
  out[theorem]={'ledger':'evidence/'+source,'ledger_sha256':sha(b),'reference':ref,'hebrew_sha256':row['hebrew']['sha256'],'swete_sha256':row['swete']['sha256']}
 return out
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-4-6.tsv');gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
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
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped age/count arithmetic, role and custody gates, repayment, ancient jealousy alternatives, vow states and divine blessing; no diagnosis, validation of ordeal, exhaustive legal code, or automatic moral judgment.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/SanctuaryRestitutionNazirite.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-sanctuary-restitution-nazirite-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Luke.1.15','οινον και σικερα'),('Acts.21.23','ευχην'),('Heb.9.6','ιερεις'),('Gal.3.14','ευλογια'),('Jas.5.16','εξομολογεισθε')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'079','base_checkpoint':'078','book':'Numbers','source_registry':'sources/numbers-sanctuary-restitution-nazirite/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'mapping':{x:x for x in EXPECTED},'note':'All displayed rows retained; label agreement does not imply semantic equivalence. Preserve age/count divergences, altar/laver clauses, holy/pure living water, water-mention placement and scope of vow terms.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.4.5–20', 'target': 'Heb.9.6–10', 'relation': 'Sanctuary service and access comparison; no identity of transport and sanctuary service.'}, {'source': 'Num.5.6–8', 'target': 'Jas.5.16', 'relation': 'Confession motif; distinct instructions and recipients.'}, {'source': 'Num.6.2–8', 'target': 'Luke.1.13–17', 'relation': 'Abstinence language in announcement of John; Nazirite identity not asserted.'}, {'source': 'Num.6.13–21', 'target': 'Acts.21.23–26', 'relation': 'Vow, purification, shaving and offerings; details not automatically identified.'}, {'source': 'Num.6.23–27', 'target': 'Gal.3.13–14', 'relation': 'Blessing motif in separate Abrahamic argument; not direct priestly blessing quotation.'}],'service_arithmetic':arithmetic(),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 4–6','','Checkpoint 079; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
