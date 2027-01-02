"""Checkpoint 081: Numbers 10–12, signals, spirit, prophecy."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-signals-spirit-prophecy'
OUT=ROOT/'evidence/numbers-signals-spirit-prophecy.json'; DRAFT=ROOT/'translation/numbers-10-12-candidate.md'
PINS={'OSHB-Numbers-10-12.xml': '388a84b3980700d851d75459b49f4f989727a7223b6480b5565816afb8576b62', 'Swete-Numbers-10-12.tsv': 'e139cacf0e99c5094be252185df7610c5f7a9e8a05512bbf734c350cdf0246c6', 'Nestle1904-signals-spirit-prophecy-reception.xml': '4ba5df08d771b709267c1ec5eca1bd194c3b80d3eee3086ec7a02b830a6fb307'}
EXPECTED=[f'{c}.{v}' for c,n in [(10,36),(11,35),(12,16)] for v in range(1,n+1)]
NT=['Mark.9.38', 'Mark.9.39', 'Mark.9.40', 'Acts.2.16', 'Acts.2.17', 'Acts.2.18', 'Acts.2.19', 'Acts.2.20', 'Acts.2.21', '1Cor.10.10', '1Cor.14.8', 'Heb.3.1', 'Heb.3.2', 'Heb.3.3', 'Heb.3.4', 'Heb.3.5', 'Heb.3.6']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-10-12.xml').getroot().findall('.//{*}verse'):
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
 return {'checkpoint': '081', 'sources': [{'path': 'sources/numbers-signals-spirit-prophecy/OSHB-Numbers-10-12.xml', 'sha256': '388a84b3980700d851d75459b49f4f989727a7223b6480b5565816afb8576b62', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-signals-spirit-prophecy/Swete-Numbers-10-12.tsv', 'sha256': 'e139cacf0e99c5094be252185df7610c5f7a9e8a05512bbf734c350cdf0246c6', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/10.htm, 11.htm, 12.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-signals-spirit-prophecy/Nestle1904-signals-spirit-prophecy-reception.xml', 'sha256': '4ba5df08d771b709267c1ec5eca1bd194c3b80d3eee3086ec7a02b830a6fb307', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/02-mark.xml': '89e8b868f1adac0cf9baaed1deac506a9d254e94', 'xml/05-acts.xml': 'cabe645b749a59b747bafef3a68d8380ed4d3744', 'xml/07-1corinthians.xml': 'fc48dc627d5faaae96e552805887fd1652950271', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6'}}]}
CONTROLS=[['10.2', 'שתי חצוצרת כסף', 'δυο σαλπιγγας ελατας αργυρας', 'Two silver trumpets'], ['10.2', 'למקרא העדה ולמסע את המחנות', 'ανακαλειν την συναγωγην και εξαιρειν τας παρεμβολας', 'Call versus move'], ['10.3', 'כל העדה', 'πασα η συναγωγη', 'Whole congregation'], ['10.4', 'ואם באחת יתקעו', 'εαν δε εν μια σαλπισωσιν', 'One trumpet'], ['10.5', 'תרועה', 'σημασιαν', 'Alarm'], ['10.5', 'החנים קדמה', 'αι παρεμβαλουσαι ανατολας', 'East'], ['10.6', 'תרועה שנית', 'σημασιαν δευτεραν', 'Second alarm'], ['10.6', 'החנים תימנה', 'αι παρεμβαλλουσαι λιβα', 'South versus southwest'], ['10.6', 'תרועה יתקעו למסעיהם', 'σημασιαν τριτην', 'Third alarm Greek addition'], ['10.6', 'תרועה יתקעו למסעיהם', 'σημασιαν τεταρτην', 'Fourth alarm Greek addition'], ['10.7', 'תתקעו ולא תריעו', 'σαλπιειτε και ου σημασια', 'Plain not alarm'], ['10.8', 'בני אהרן הכהנים', 'οι υιοι Ααρων οι ιερεις', 'Aaronide officiants'], ['10.9', 'ונזכרתם לפני יהוה', 'αναμνησθησεσθε εναντι Κυριου', 'Remembered'], ['10.10', 'ובמועדיכם ובראשי חדשיכם', 'εν ταις εορταις υμων και εν ταις νουμηνιαις υμων', 'Appointed and new moons'], ['10.11', 'בעשרים בחדש נעלה הענן', 'εικαδι του μηνος ανεβη η νεφελη', 'Twentieth; lifted'], ['10.12', 'וישכן הענן במדבר פארן', 'εστη η νεφελη εν τη ερημω του Φαραν', 'Rested'], ['10.13', 'על פי יהוה ביד משה', 'δια φωνης Κυριου εν χειρι Μωυση', 'Command through Moses'], ['10.14', 'בני יהודה בראשנה', 'υιων Ιουδα πρωτοι', 'Judah first'], ['10.17', 'בני גרשון ובני מררי נשאי המשכן', 'οι υιοι Γεδσων και οι υιοι Μεραρει αιροντες την σκηνην', 'Dwelling carriers'], ['10.18', 'מחנה ראובן', 'παρεμβολης Ρουβην', 'Reuben'], ['10.20', 'אליסף בן דעואל', 'Ελεισαφ ο του Ραγουηλ', 'Deuel/Reuel'], ['10.21', 'נשאי המקדש', 'αιροντες τα αγια', 'Holy objects'], ['10.21', 'והקימו את המשכן עד באם', 'στησουσιν την σκηνην εως παραγενωνται', 'Erect by arrival'], ['10.22', 'מחנה בני אפרים', 'παρεμβολης Εφραιμ', 'Ephraim'], ['10.25', 'מאסף לכל המחנת', 'εσχατοι πασων των παρεμβολων', 'Rear'], ['10.29', 'חתן משה', 'τω γαμβρω Μωυση', 'Relative by marriage'], ['10.30', 'לא אלך', 'ου πορευσομαι', 'Refusal'], ['10.31', 'והיית לנו לעינים', 'εση εν ημιν πρεσβυτης', 'Eyes vs elder'], ['10.32', 'והטבנו לך', 'ευ σε ποιησομεν', 'Good'], ['10.33', 'דרך שלשת ימים', 'οδον τριων ημερων', 'Three days'], ['10.33', 'לתור להם מנוחה', 'κατασκεψασθαι αυτοις αναπαυσιν', 'Seek rest'], ['10.35', 'קומה יהוה', 'Εξεγερθητι Κυριε', 'Rise invocation'], ['10.36', 'שובה יהוה', 'Επιστρεφε Κυριε', 'Return invocation'], ['11.2', 'ויתפלל משה אל יהוה', 'ηυξατο Μωυσης προς Κυριον', 'Intercession'], ['11.4', 'התאוו תאוה', 'επεθυμησεν επιθυμιαν', 'Craved craving'], ['11.6', 'נפשנו יבשה', 'η ψυχη ημων καταξηρος', 'Dried nephesh'], ['11.7', 'כעין הבדלח', 'ειδος κρυσταλλου', 'Bdellium/crystal'], ['11.11', 'משא כל העם הזה עלי', 'την ορμην του λαου τουτου επ εμε', 'Burden/impetus'], ['11.14', 'לא אוכל אנכי לבדי לשאת', 'ου δυνησομαι εγω μονος φερειν', 'Cannot carry alone'], ['11.16', 'שבעים איש מזקני ישראל', 'εβδομηκοντα ανδρας απο των πρεσβυτερων Ισραηλ', 'Seventy'], ['11.16', 'זקני העם ושטריו', 'πρεσβυτεροι του λαου και γραμματεις', 'Elders and officers/scribes'], ['11.17', 'ואצלתי מן הרוח אשר עליך ושמתי עליהם', 'αφελω απο του πνευματος του επι σοι και επιθησω επ αυτους', 'Take from ruach, place upon'], ['11.17', 'ונשאו אתך במשא העם', 'συναντιλημψονται μετα σου την ορμην του λαου', 'Shared burden'], ['11.17', 'ולא תשא אתה לבדך', 'ουκ οισεις αυτους συ μονος', 'Not alone'], ['11.20', 'מאסתם את יהוה אשר בקרבכם', 'ηπειθησατε Κυριω ος εστιν εν υμιν', 'Rejected/disobeyed'], ['11.21', 'שש מאות אלף רגלי', 'Εξακοσιαι χιλιαδες πεζων', '600,000 footmen'], ['11.23', 'היד יהוה תקצר', 'χειρ Κυριου ουκ εξαρκεσει', 'Sufficiency'], ['11.24', 'שבעים איש מזקני העם', 'εβδομηκοντα ανδρας απο των πρεσβυτερων του λαου', 'Gathered seventy'], ['11.25', 'ויאצל מן הרוח אשר עליו', 'παρειλατο απο του πνευματος του επ αυτω', 'Took from ruach'], ['11.25', 'ויהי כנוח עליהם הרוח ויתנבאו', 'ως δε επανεπαυσατο το πνευμα επ αυτους και επροφητευσαν', 'Rested then prophesied'], ['11.25', 'ולא יספו', 'ουκετι προσεθεντο', 'Did not add further'], ['11.26', 'וישארו שני אנשים במחנה', 'κατελειφθησαν δυο ανδρες εν τη παρεμβολη', 'Two in camp'], ['11.26', 'ותנח עליהם הרוח', 'επανεπαυσατο επ αυτους πνευμα', 'Same resting verb'], ['11.26', 'והמה בכתבים', 'ουτοι ησαν των καταγεγραμμενων', 'Registered'], ['11.26', 'ולא יצאו האהלה', 'ουκ ηλθον προς την σκηνην', 'Did not go to tent'], ['11.26', 'ויתנבאו במחנה', 'επροφητευσαν εν τη παρεμβολη', 'Prophesied in camp'], ['11.28', 'אדני משה כלאם', 'Κυριε Μωυση κωλυσον αυτους', 'Restrict request'], ['11.29', 'המקנא אתה לי', 'Μη ζηλοις συ εμε', 'Jealous for me'], ['11.29', 'מי יתן כל עם יהוה נביאים', 'τις δωη παντα τον λαον Κυριου προφητας', 'Wish all prophets'], ['11.29', 'יתן יהוה את רוחו עליהם', 'δω Κυριος το πνευμα αυτου επ αυτους', 'YHWH giver'], ['11.31', 'ורוח נסע מאת יהוה', 'πνευμα εξηλθεν παρα Κυριου', 'Ruach from YHWH'], ['11.31', 'ויגז שלוים מן הים', 'εξεπερασεν ορτυγομητραν απο της θαλασσης', 'Quail from sea'], ['11.31', 'וכאמתים על פני הארץ', 'ωσει διπηχυ απο της γης', 'Two cubits'], ['11.32', 'עשרה חמרים', 'δεκα κορους', 'Ten homers'], ['11.33', 'טרם יכרת', 'πριν η εκλειπειν', 'Before consumed/cut off'], ['12.1', 'האשה הכשית', 'της γυναικος της Αιθιοπισσης', 'Cushite/Ethiopian'], ['12.2', 'הלא גם בנו דבר', 'ουχι και ημιν ελαλησεν', 'Claim shared speech'], ['12.3', 'ענו מאד', 'πραυς σφοδρα', 'Humble'], ['12.4', 'צאו שלשתכם', 'Εξελθατε υμεις οι τρεις', 'Three summoned'], ['12.5', 'בעמוד ענן', 'εν στυλω νεφελης', 'Pillar cloud'], ['12.6', 'במראה אליו אתודע', 'εν οραματι αυτω γνωσθησομαι', 'Vision'], ['12.6', 'בחלום אדבר בו', 'εν υπνω λαλησω αυτω', 'Dream'], ['12.7', 'בכל ביתי נאמן הוא', 'εν ολω τω οικω μου πιστος εστιν', 'Faithful house'], ['12.8', 'פה אל פה אדבר בו', 'στομα κατα στομα λαλησω αυτω', 'Mouth to mouth'], ['12.8', 'ולא בחידת', 'ου δι αινιγματων', 'Not riddles'], ['12.8', 'ותמנת יהוה יביט', 'την δοξαν Κυριου ειδεν', 'Form versus glory'], ['12.10', 'מצרעת כשלג', 'λεπρωσα ωσει χιων', 'Affliction like snow'], ['12.11', 'אשר נואלנו ואשר חטאנו', 'η γνοησαμεν καθοτι ημαρτομεν', 'Confession'], ['12.13', 'אל נא רפא נא לה', 'Ο θεος δεομαι σου ιασαι αυτην', 'Heal plea'], ['12.14', 'תסגר שבעת ימים מחוץ למחנה', 'αφορισθητω επτα ημερας εξω της παρεμβολης', 'Seven outside'], ['12.15', 'והעם לא נסע עד האסף מרים', 'ο λαος ουκ εξηρεν εως εκαθαρισθη Μαριαμ', 'Wait until return/purification']]

def prior_evidence():
 out={}
 for fn,expected,refs,ns in [
 ('numbers-census-camp-levites.json','a053cffb81be13822f477d8a265f281aa8247de49d607f898a24bb7165076a39',['Num.2.9','Num.2.16','Num.2.17','Num.2.24','Num.2.31'],['march_camp_order_preserved','camp_membership_preserved']),
 ('numbers-dedication-consecration-guidance.json','120ba8bf4fced3178beb0c746c8130d54e073bef9d4e5925cac02c006e499091',['Num.9.17','Num.9.18'],['cloud_departure_agrees','cloud_rest_agrees']),
 ('exodus-manna-governance.json','55d4fa85ac5df227c831d9dd336d6256b2914fcbef7b3464281308ffe82db3a8',['Exod.18.18','Exod.18.22'],['shared_burden_when_assigned','sole_burden_before_assignment'])]:
  p=ROOT/'evidence'/fn;b=p.read_bytes();assert sha(b)==expected
  d=json.loads(b);rs=[]
  for ref in refs:
   r=next(x for x in d['decisions'] if x['reference']==ref)
   rs.append({'reference':ref,'hebrew_sha256':r['hebrew']['sha256'],'swete_sha256':r['swete']['sha256']})
  for n in ns:out[n]={'ledger':'evidence/'+fn,'ledger_sha256':expected,'witnesses':rs}
 return out
def lexical_evidence(hb,gr):
 p=ROOT/'lexicon/genesis-lexical-probes.json';b=p.read_bytes()
 assert sha(b)=='2a9846d59fde0a3fc0e55c1a29372f8a89ab86a2de927af7be028233da76102b'
 d=json.loads(b);q=next(x for x in d['queries'] if x['id']=='ruach')
 assert q['match_count']==11
 linked=[]
 for c,v,expected,token in [(1,2,'13aeda1d3d1a5e406d432b1738238e7fe2376cbbe4451d1304a2f4c64e4007f5','0137c'),(8,1,'e21af354015648d3f8ef4cf9d8dc6d65566c6cbdf1339fd0cddff51aa97de8f3','012aw'),(41,38,'54d2ef11f8a867f92a9fa72a7986f1033694fd23f8366b506451e36293441b52','01paC')]:
  f=ROOT/'evidence'/f'genesis-{c:02d}-ledger.json';pinned=f.read_bytes();assert sha(pinned)==expected
  r=next(x for x in json.loads(pinned)['records'] if x['verse']==f'Gen.{c}.{v}')
  assert token in r['source_token_ids'] and any(h['token_id']==token for h in q['hits'])
  linked.append({'ledger':str(f.relative_to(ROOT)),'ledger_sha256':expected,'reference':r['verse'],'source_token_id':token,'candidate':r['candidate'],'candidate_sha256':r['candidate_sha256']})
 records=[]
 for ref,role in [('11.17','gift to elders'),('11.25','gift and prophetic effect'),('11.26','gift and prophecy in camp'),('11.29','wish for gift to all'),('11.31','wind carrying quail')]:
  tokens=[t for t in hb[ref]['tokens'] if '7307' in t.get('lemma','').split('/')]
  assert tokens and norm('πνευμ') in norm(gr[ref]),ref
  records.append({'reference':'Num.'+ref,'role':role,'hebrew_tokens':tokens,'hebrew_sha256':hb[ref]['sha256'],'swete_sha256':sha(gr[ref].encode())})
 return {'lemma':'7307','prior_lexicon':str(p.relative_to(ROOT)),'prior_sha256':sha(b),'genesis_hits':q['hits'],'genesis_linked_decisions':linked,'numbers_attestations':records,'constraint':'Same lexical key and Greek pneuma family; role from co-text, no physical conservation or identity claim. Genesis 1:2 remains bounded open.'}
def constraints(hb,gr):
 assert norm('σημασιαν τριτην') in norm(gr['10.6']) and norm('σημασιαν τεταρτην') in norm(gr['10.6'])
 assert 'שליש' not in norm(hb['10.6']['text']) and 'רביע' not in norm(hb['10.6']['text'])
 return {'trumpets':2,'hebrew_named_alarms':2,'swete_named_alarms':4,'count_readings':[{'registered':70,'tent':68,'camp':2},{'registered':72,'tent':70,'camp':2}],'count_status':'UNRESOLVED; not a resolved census','lexical':lexical_evidence(hb,gr),'miriam_outside_days':7}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-10-12.tsv');gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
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
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped named signal patterns, camp order, distinct event roles, count alternatives and prophetic mode; no exhaustive theology.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/SignalsSpiritProphecy.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-signals-spirit-prophecy-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Mark.9.39', 'κωλυετε'), ('Acts.2.17', 'πνευματος'), ('1Cor.14.8', 'σαλπιγξ'), ('Heb.3.5', 'πιστος')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'081','base_checkpoint':'080','book':'Numbers','source_registry':'sources/numbers-signals-spirit-prophecy/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'mapping':{x:x for x in EXPECTED},'note':'All displayed rows retained; label agreement does not imply semantic equivalence. Preserve differing trumpet clauses, unresolved count and prophetic duration, lexical co-text distinction, form/glory and readmission wording.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.10.2–7', 'target': '1Cor.14.8', 'relation': 'Distinct signal intelligibility; analogy only.'}, {'source': 'Num.11.26–29', 'target': 'Mark.9.38–40', 'relation': 'Request to restrain activity beyond group; comparison only.'}, {'source': 'Num.11.29', 'target': 'Acts.2.16–21', 'relation': 'Wish for wider prophecy and later Joel quotation; not a direct quotation of Numbers.'}, {'source': 'Num.11.1–3', 'target': '1Cor.10.10', 'relation': 'Wilderness murmuring comparison; historical referent not uniquely identified.'}, {'source': 'Num.12.7', 'target': 'Heb.3.1–6', 'relation': 'Faithfulness in the house; Moses servant and Messiah comparison in Hebrews.'}],'constraints':constraints(hb,gr),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 10–12','','Checkpoint 081; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
