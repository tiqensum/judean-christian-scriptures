"""Checkpoint 083: Numbers 16–18, authority, mediation, inheritance."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-authority-mediation-inheritance'
OUT=ROOT/'evidence/numbers-authority-mediation-inheritance.json'; DRAFT=ROOT/'translation/numbers-16-18-candidate.md'
PINS={'OSHB-Numbers-16-18.xml': 'f04eabbe21a97ae99d0f5dd083772ec425eacac39f63f252930ed68df931814c', 'Swete-Numbers-16-18.tsv': '2a55589e410b311257a269f9f283a2b20025112b05455de840fd7b312bc0735d', 'Nestle1904-authority-mediation-inheritance-reception.xml': '17a5777fef3fd94a2456ec53ee6c689cb5dde1053a916b5b8b2540edff290974'}
EXPECTED=[f'{c}.{v}' for c,n in [(16,35),(17,28),(18,32)] for v in range(1,n+1)]
NT=['1Cor.9.13', '1Cor.9.14', '2Tim.2.19', 'Heb.5.1', 'Heb.5.2', 'Heb.5.3', 'Heb.5.4', 'Heb.7.5', 'Heb.7.6', 'Heb.7.7', 'Heb.7.8', 'Heb.7.9', 'Heb.7.10', 'Heb.7.11', 'Heb.7.12', 'Heb.7.13', 'Heb.7.14', 'Heb.9.4', 'Jude.1.11']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-16-18.xml').getroot().findall('.//{*}verse'):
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

GREEK_EXPECTED=[f'{c}.{v}' for c,n in [(16,50),(17,13),(18,32)] for v in range(1,n+1)]
MAP={x:(f'16.{35+int(x.split(".")[1])}' if int(x.split(".")[1])<=15 else f'17.{int(x.split(".")[1])-15}') if x.startswith('17.') else x for x in EXPECTED}
assert list(MAP.values())==GREEK_EXPECTED
def registry():
 return {'checkpoint': '083', 'sources': [{'path': 'sources/numbers-authority-mediation-inheritance/OSHB-Numbers-16-18.xml', 'sha256': 'f04eabbe21a97ae99d0f5dd083772ec425eacac39f63f252930ed68df931814c', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-authority-mediation-inheritance/Swete-Numbers-16-18.tsv', 'sha256': '2a55589e410b311257a269f9f283a2b20025112b05455de840fd7b312bc0735d', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/16.htm, 17.htm, 18.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-authority-mediation-inheritance/Nestle1904-authority-mediation-inheritance-reception.xml', 'sha256': '17a5777fef3fd94a2456ec53ee6c689cb5dde1053a916b5b8b2540edff290974', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/07-1corinthians.xml': 'fc48dc627d5faaae96e552805887fd1652950271', 'xml/16-2timothy.xml': 'b0dc4a5b98901d2e014c736e9c2c395877de073c', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6', 'xml/26-jude.xml': 'a341919d9a0d240555843a0b11f1583984c9bbf3'}}]}
CONTROLS=[['16.1', 'ויקח קרח', 'ελαλησεν Κορε', 'Took versus spoke.'], ['16.2', 'חמשים ומאתים', 'πεντηκοντα και διακοσιοι', 'Named number.'], ['16.3', 'כלם קדשים ובתוכם יהוה', 'παντες αγιοι και εν αυτοις Κυριος', 'Attributed holiness claim.'], ['16.5', 'וידע יהוה את אשר לו', 'εγνω ο θεος τους οντας αυτου', 'Knows his own.'], ['16.5', 'ואת אשר יבחר בו יקריב אליו', 'ους εξελεξατο εαυτω προσηγαγετο προς εαυτον', 'Choice and approach.'], ['16.7', 'אשר יבחר יהוה הוא הקדוש', 'ον εκλεγεται Κυριος ουτος αγιος', 'Divine choice.'], ['16.9', 'הבדיל אלהי ישראל אתכם', 'διεστειλεν ο θεος Ισραηλ υμας', 'Separated.'], ['16.9', 'לעבד את עבדת משכן יהוה', 'λειτουργειν τας λειτουργιας της σκηνης Κυριου', 'Service.'], ['16.10', 'ובקשתם גם כהנה', 'και ζητειτε και ιερατευειν', 'Additional request.'], ['16.12', 'לא נעלה', 'ουκ αναβαινομεν', 'Refusal.'], ['16.13', 'מארץ זבת חלב ודבש', 'εις γην ρεουσαν γαλα και μελι', 'From vs into.'], ['16.14', 'נחלת שדה וכרם', 'κληρον αγρου και αμπελωνας', 'Inheritance.'], ['16.15', 'לא חמור אחד מהם נשאתי', 'ουκ επιθυμημα ουδενος αυτων ειληφα', 'Donkey vs desirable thing.'], ['16.16', 'היו לפני יהוה', 'γινεσθε ετοιμοι εναντι Κυριου', 'Greek adds consecrate congregation.'], ['16.17', 'חמשים ומאתים מחתת', 'πεντηκοντα και διακοσια πυρεια', 'Censers.'], ['16.19', 'וירא כבוד יהוה', 'ωφθη η δοξα Κυριου', 'Glory.'], ['16.22', 'אלהי הרוחת לכל בשר', 'θεος των πνευματων και πασης σαρκος', 'Of spirits of/for vs and all flesh.'], ['16.22', 'האיש אחד יחטא', 'ανθρωπος εις ημαρτεν', "One person's sin."], ['16.22', 'ועל כל העדה תקצף', 'επι πασαν την συναγωγην οργη Κυριου', 'Collective question.'], ['16.24', 'משכן קרח דתן ואבירם', 'της συναγωγης Κορε', 'Different named referent.'], ['16.27', 'משכן קרח דתן ואבירם', 'της σκηνης Κορε', 'Different named referent.'], ['16.28', 'כי לא מלבי', 'οτι ουκ απ εμαυτου', 'Not from myself.'], ['16.29', 'כמות כל האדם', 'κατα θανατον παντων ανθρωπων', 'Ordinary death.'], ['16.30', 'בריאה יברא יהוה', 'εν φασματι δειξει Κυριος', 'Creation vs manifestation.'], ['16.30', 'וירדו חיים שאלה', 'καταβησονται ζωντες εις αδου', 'Sheol/Hades.'], ['16.32', 'ואת כל הרכוש', 'και τα κτηνη αυτων', 'Possessions/livestock.'], ['16.35', 'מקריבי הקטרת', 'τους προσφεροντας το θυμιαμα', 'Incense.'], ['17.2', 'כי קדשו', 'οτι ηγιασαν τα πυρεια', 'Consecration of censers.'], ['17.2', 'ואת האש זרה הלאה', 'το πυρ το αλλοτριον τουτο σπειρον εκει', 'Scatter; Greek alien fire.'], ['17.3', 'כי הקריבם לפני יהוה ויקדשו', 'οτι προσηνεχθησαν εναντι Κυριου και ηγιασθησαν', 'Offered and sanctified.'], ['17.3', 'ויהיו לאות לבני ישראל', 'εγενοντο εις σημειον τοις υιοις Ισραηλ', 'Sign.'], ['17.4', 'מחתות הנחשת', 'τα πυρεια τα χαλκα', 'Bronze censers.'], ['17.5', 'זכרון לבני ישראל', 'μνημοσυνον τοις υιοις Ισραηλ', 'Memorial.'], ['17.5', 'איש זר אשר לא מזרע אהרן הוא', 'μηθεις αλλογενης ος ουκ εστιν εκ του σπερματος Ααρων', 'Not Aaron seed.'], ['17.6', 'אתם המתם את עם יהוה', 'Υμεις απεκτανκατε τον λαον Κυριου', 'Attributed accusation.'], ['17.11', 'אש מעל המזבח', 'πυρ απο του θυσιαστηριου', 'Altar fire.'], ['17.11', 'וכפר עליהם', 'εξιλασεται περι αυτων', 'Atonement.'], ['17.12', 'ויכפר על העם', 'εξιλασατο περι του λαου', 'Atonement reported.'], ['17.13', 'בין המתים ובין החיים', 'ανα μεσον των τεθνηκοτων και των ζωντων', 'Between dead and living.'], ['17.13', 'ותעצר המגפה', 'εκοπασεν η θραυσις', 'Plague ceased.'], ['17.14', 'מלבד המתים על דבר קרח', 'χωρις των τεθνηκοτων ενεκεν Κορε', 'Counts explicitly separate.'], ['17.17', 'שנים עשר מטות', 'δωδεκα ραβδους', 'Twelve staffs.'], ['17.18', 'שם אהרן תכתב על מטה לוי', 'το ονομα Ααρων επιγραψον επι της ραβδου Λευει', 'Aaron name on Levi.'], ['17.19', 'אשר אועד לכם שמה', 'γνωσθησομαι σοι εκει', 'Meet vs be known.'], ['17.20', 'אשר אבחר בו מטהו יפרח', 'ον εαν εκλεξωμαι αυτον η ραβδος αυτου εκβλαστησει', 'Chosen staff sprouts.'], ['17.21', 'ומטה אהרן בתוך מטותם', 'η ραβδος Ααρων ανα μεσον των ραβδων αυτων', 'Aaron among staffs.'], ['17.23', 'ויבא משה', 'εισηλθεν Μωυσης και Ααρων', 'Greek adds Aaron.'], ['17.23', 'ויגמל שקדים', 'εβλαστησεν καρυα', 'Almonds vs nuts.'], ['17.24', 'ויראו ויקחו איש מטהו', 'ειδον και ελαβεν εκαστος την ραβδον αυτου', 'Observation and return.'], ['17.25', 'למשמרת לאות לבני מרי', 'εις διατηρησιν σημειον τοις υιοις των ανηκοων', 'Custody memorial.'], ['17.28', 'כל הקרב הקרב', 'πας ο απτομενος', 'Approach vs touch.'], ['18.1', 'תשאו את עון המקדש', 'λημψεσθε τας απαρχας των αγιων', 'Iniquity vs firstfruits.'], ['18.1', 'עון כהנתכם', 'τας αμαρτιας της ιερατιας υμων', 'Priesthood liability.'], ['18.2', 'וילוו עליך וישרתוך', 'προστεθητωσαν σοι και λειτουργειτωσαν σοι', 'Joined service.'], ['18.3', 'כלי הקדש ואל המזבח לא יקרבו', 'τα σκευη τα αγια και προς το θυσιαστηριον ου προσελευσονται', 'Restricted approach.'], ['18.3', 'גם הם גם אתם', 'και ουτοι και υμεις', 'Both.'], ['18.6', 'מתנה נתנים ליהוה', 'δομα δεδομενον Κυριω', 'Gift.'], ['18.7', 'כהנתכם לכל דבר המזבח', 'την ιερατιαν υμων κατα παντα τροπον του θυσιαστηριου', 'Priesthood scope.'], ['18.7', 'ולמבית לפרכת', 'το ενδοθεν του καταπετασματος', 'Within veil.'], ['18.8', 'למשחה', 'εις γερας', 'Portion/privilege.'], ['18.9', 'קדש קדשים', 'των ηγιασμενων αγιων', 'Most holy.'], ['18.10', 'כל זכר יאכל אתו', 'παν αρσενικον φαγεται αυτα', 'Male.'], ['18.10', 'בקדש הקדשים', 'εν τω αγιω των αγιων', 'Place.'], ['18.11', 'ולבניך ולבנתיך', 'τοις υιοις σου και ταις θυγατρασιν σου', 'Sons and daughters.'], ['18.11', 'כל טהור בביתך', 'πας καθαρος εν τω οικω σου', 'Clean household.'], ['18.15', 'פדה תפדה את בכור האדם', 'λυτροις λυτρωθησεται τα πρωτοτοκα των ανθρωπων', 'Human redemption.'], ['18.15', 'הבהמה הטמאה תפדה', 'των κτηνων των ακαθαρτων λυτρωση', 'Unclean animal.'], ['18.16', 'מבן חדש', 'απο μηνιαιου', 'Month old.'], ['18.16', 'חמשת שקלים', 'πεντε σικλων', 'Five shekels.'], ['18.16', 'עשרים גרה', 'εικοσι οβολοι', 'Twenty gerahs/obols.'], ['18.17', 'בכור שור או בכור כשב או בכור עז לא תפדה', 'πρωτοτοκα μοσχων και πρωτοτοκα προβατων και πρωτοτοκα αιγων ου λυτρωση', 'Nonredemption.'], ['18.19', 'ברית מלח עולם', 'διαθηκη αλος αιωνιου', 'Salt covenant.'], ['18.20', 'בארצם לא תנחל', 'εν τη γη αυτων ου κληρονομησεις', 'No land.'], ['18.20', 'אני חלקך ונחלתך', 'εγω μερις σου και κληρονομια σου', 'YHWH portion.'], ['18.21', 'כל מעשר בישראל לנחלה', 'παν επιδεκατον εν Ισραηλ εν κληρω', 'Tenth inheritance.'], ['18.21', 'חלף עבדתם', 'αντι των λειτουργιων αυτων', 'For service.'], ['18.23', 'והם ישאו עונם', 'αυτοι λημψονται τα αμαρτηματα αυτων', 'Their iniquity.'], ['18.24', 'נתתי ללוים לנחלה', 'δεδωκα τοις Λευειταις εν κληρω', 'Levitical inheritance.'], ['18.26', 'מעשר מן המעשר', 'επιδεκατον απο του επιδεκατου', 'Tithe of tithe.'], ['18.28', 'לאהרן הכהן', 'Ααρων τω ιερει', 'To Aaron.'], ['18.30', 'בהרימכם את חלבו ממנו', 'οταν αφαιρητε την απαρχην απ αυτου', 'Lift best.'], ['18.31', 'בכל מקום אתם וביתכם', 'εν παντι τοπω υμεις και οι οικοι υμων', 'Place and household.'], ['18.31', 'כי שכר הוא לכם', 'οτι μισθος ουτος υμιν εστιν', 'Compensation.'], ['18.32', 'לא תחללו', 'ου βεβηλωσετε', 'Do not profane.']]

def prior_evidence():
 out={}
 for fn,expected,refs,ns in [
 ('numbers-census-camp-levites.json','a053cffb81be13822f477d8a265f281aa8247de49d607f898a24bb7165076a39',['Num.3.6','Num.3.7','Num.3.8','Num.3.9','Num.3.10'],['assembly_claim_not_assignment','levite_separated_not_priest','aaron_assignment','outsider_assignment_absent','levite_not_vessel_approach','levite_not_altar_service','priest_altar_service','no_action_only_authorization'])]:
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
 prior=pin('evidence/numbers-witness-intercession-accountability.json','2bb64db49387631da56bfa210ed31bdfe4b0f1090ac77782f7e83522faeaf9ce')
 assert norm('Δαθαν') not in norm(gr['16.24']) and norm('Δαθαν') not in norm(gr['16.27'].split('κύκλῳ')[0])
 assert norm('απαρχας των αγιων') in norm(gr['18.1']) and norm('עון המקדש') in norm(hb['18.1']['text'])
 assert norm('πνευματων και πασης σαρκος') in norm(gr['16.22'])
 return {'ruach':{'prior_ledger':'evidence/numbers-witness-intercession-accountability.json','prior_sha256':'2bb64db49387631da56bfa210ed31bdfe4b0f1090ac77782f7e83522faeaf9ce','caleb_context':prior['constraints']['ruach']['current'],'current':bind('16.22','7307'),'scope':'Plural spirits in relation to all flesh, not an ontology of autonomous persons.'},'nephesh_5315':bind('17.3','5315'),'kaphar_3722':[bind('17.11','3722 a'),bind('17.12','3722 a')],'staffs':{'named_count':12,'aaron_among':True,'other_individual_results_reported':False,'scope':'No 13th staff inferred; no exact team roster reconstructed.'},'inheritance':{'aaron':'YHWH portion','levites':'tithe in exchange for service','land_share_denied_both':True,'scaled_units':{'whole':100,'levite_receipt':10,'priest_share':1,'levite_remainder':9}},'redemption':{'human':True,'unclean_animal':True,'cattle_sheep_goat':False,'month_threshold':1,'shekels':5,'gerahs_per_shekel':20},'numbering':'Hebrew 17:1–15 = Swete 16:36–50; Hebrew 17:16–28 = Swete 17:1–13; chapter 18 aligned.'}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-16-18.tsv');native_gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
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
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Named narrative projections and office/portion restrictions; Korah as named Levite representative; Hebrew liability projection, not Greek semantic equivalence; no exhaustive theology.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/AuthorityMediationInheritance.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-authority-mediation-inheritance-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Heb.5.4', 'Ααρων'), ('Heb.9.4', 'ραβδος'), ('Jude.1.11', 'Κορε'), ('2Tim.2.19', 'εγνω Κυριος τους οντας αυτου'), ('1Cor.9.13', 'θυσιαστηριω')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'083','base_checkpoint':'082','book':'Numbers','source_registry':'sources/numbers-authority-mediation-inheritance/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':GREEK_EXPECTED,'mapping':MAP,'note':'Hebrew 17:1–15 maps to Swete 16:36–50; Hebrew 17:16–28 maps to Swete 17:1–13. Preserve clause shifts, witness differences and scope.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.16.5–7', 'target': '2Tim.2.19', 'relation': 'Knows his own; phrase comparison, no identical legal context.'}, {'source': 'Num.16.1–35', 'target': 'Jude.1.11', 'relation': 'Korah explicitly named.'}, {'source': 'Num.17.17–25', 'target': 'Heb.9.4', 'relation': 'Aaron staff explicitly recalled; no location harmonization forced.'}, {'source': 'Num.17.5; 18.1–7', 'target': 'Heb.5.1–4; 7.11–14', 'relation': 'Appointment and priestly descent; distinct later priesthood argument.'}, {'source': 'Num.18.20–31', 'target': 'Heb.7.5–10; 1Cor.9.13–14', 'relation': 'Tithes and support for service; reception analogies, not universal tax law.'}],'constraints':constraints(hb,gr),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 16–18','','Checkpoint 083; Hebrew-primary candidate. ‡ marks bounded-open. Hebrew 17:1–15 = Swete 16:36–50; Hebrew 17:16–28 = Swete 17:1–13. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
