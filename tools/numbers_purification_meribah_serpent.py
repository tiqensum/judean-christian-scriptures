"""Checkpoint 084: Numbers 19–21, purification, Meribah, serpent."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-purification-meribah-serpent'
OUT=ROOT/'evidence/numbers-purification-meribah-serpent.json'; DRAFT=ROOT/'translation/numbers-19-21-candidate.md'
PINS={'OSHB-Numbers-19-21.xml': '921bf7d528bfa63c242424645d32a731a43d15fd778c87fd63fd21cc247a0d0f', 'Swete-Numbers-19-21.tsv': 'b597d5aa5f0e7f3d6ed7410c8d460f88bb72dc455965e0490fba19b5fac9d124', 'Nestle1904-purification-meribah-serpent-reception.xml': '92322d9ef8980728f3056511211f67734963db17036f1d0ee87ba3bf9c33437f'}
EXPECTED=[f'{c}.{v}' for c,n in [(19,22),(20,29),(21,35)] for v in range(1,n+1)]
NT=['John.3.13', 'John.3.14', 'John.3.15', 'John.3.16', 'John.8.28', 'John.12.32', 'John.12.33', 'John.12.34', '1Cor.10.4', '1Cor.10.9', 'Heb.9.11', 'Heb.9.12', 'Heb.9.13', 'Heb.9.14', 'Heb.9.19', 'Heb.9.20', 'Heb.9.21', 'Heb.9.22']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-19-21.xml').getroot().findall('.//{*}verse'):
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
 return {'checkpoint': '084', 'sources': [{'path': 'sources/numbers-purification-meribah-serpent/OSHB-Numbers-19-21.xml', 'sha256': '921bf7d528bfa63c242424645d32a731a43d15fd778c87fd63fd21cc247a0d0f', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-purification-meribah-serpent/Swete-Numbers-19-21.tsv', 'sha256': 'b597d5aa5f0e7f3d6ed7410c8d460f88bb72dc455965e0490fba19b5fac9d124', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/19.htm, 20.htm, 21.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-purification-meribah-serpent/Nestle1904-purification-meribah-serpent-reception.xml', 'sha256': '92322d9ef8980728f3056511211f67734963db17036f1d0ee87ba3bf9c33437f', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/04-john.xml': '493035c724ab2df8c14aaf962d62161524c7460b', 'xml/07-1corinthians.xml': 'fc48dc627d5faaae96e552805887fd1652950271', 'xml/19-hebrews.xml': 'd2b8660eddee103fcb5db92f77a188986f8c68e6'}}]}
CONTROLS=[['19.2', 'פרה אדמה תמימה', 'δαμαλιν πυρραν αμωμον', 'Red heifer.'], ['19.2', 'אשר לא עלה עליה על', 'η ουκ επεβληθη επ αυτην ζυγος', 'No yoke.'], ['19.3', 'אל מחוץ למחנה', 'εξω της παρεμβολης εις τοπον καθαρον', 'Greek clean place.'], ['19.4', 'מדמה באצבעו', 'απο του αιματος αυτης', 'Hebrew finger.'], ['19.4', 'שבע פעמים', 'επτακις', 'Seven sprinklings.'], ['19.6', 'עץ ארז ואזוב ושני תולעת', 'ξυλον κεδρινον και υσσωπον και κοκκινον', 'Materials.'], ['19.7', 'וכבס בגדיו הכהן ורחץ בשרו במים', 'πλυνει τα ιματια αυτου ο ιερευς και λουσεται το σωμα αυτου υδατι', 'Priest wash.'], ['19.7', 'וטמא הכהן עד הערב', 'ακαθαρτος εσται ο ιερευς εως εσπερας', 'Priest duration.'], ['19.8', 'יכבס בגדיו במים', 'πλυνει τα ιματια αυτου', 'Burner wash.'], ['19.8', 'וטמא עד הערב', 'ακαθαρτος εσται εως εσπερας', 'Burner duration.'], ['19.9', 'איש טהור את אפר הפרה', 'ανθρωπος καθαρος την σποδον της δαμαλεως', 'Clean collector.'], ['19.9', 'במקום טהור', 'εις τοπον καθαρον', 'Clean place.'], ['19.9', 'למי נדה חטאת הוא', 'υδωρ ραντισμου αγνισμα εστιν', 'Purification water.'], ['19.10', 'וטמא עד הערב', 'ακαθαρτος εσται εως εσπερας', 'Collector duration.'], ['19.10', 'ולגר הגר בתוכם', 'και τοις προσκειμενοις προσηλυτοις', 'Sojourner.'], ['19.11', 'לכל נפש אדם', 'πασης ψυχης ανθρωπου', 'Human person.'], ['19.11', 'שבעת ימים', 'επτα ημερας', 'Seven days.'], ['19.12', 'ביום השלישי וביום השביעי', 'τη ημερα τη τριτη και τη ημερα τη εβδομη', 'Named days.'], ['19.12', 'לא יטהר', 'ου καθαρος εσται', 'Condition.'], ['19.13', 'בנפש האדם אשר ימות', 'απο ψυχης ανθρωπου εαν αποθανη', 'Dead human.'], ['19.13', 'ונכרתה הנפש ההוא מישראל', 'εκτριβησεται η ψυχη εκεινη εξ Ισραηλ', 'Accountable person.'], ['19.14', 'ימות באהל', 'αποθανη εν τη οικια', 'Tent/house.'], ['19.14', 'יטמא שבעת ימים', 'ακαθαρτα εσται επτα ημερας', 'Duration.'], ['19.15', 'כלי פתוח', 'παν σκευος ανεωγμενον', 'Open vessel.'], ['19.15', 'אין צמיד פתיל עליו', 'ουχι δεσμον καταδεδεται εν αυτω', 'No bound cover.'], ['19.16', 'בעצם אדם או בקבר', 'οστεου ανθρωπινου η μνηματος', 'Bone and grave.'], ['19.17', 'מים חיים אל כלי', 'υδωρ ζων εις σκευος', 'Living water.'], ['19.18', 'וטבל במים איש טהור', 'βαψει εις το υδωρ ανηρ καθαρος', 'Clean applier.'], ['19.18', 'ועל הנפשות אשר היו שם', 'επι τας ψυχας οσαι εαν ωσιν εκει', 'Persons there.'], ['19.19', 'ביום השלישי וביום השביעי', 'εν τη ημερα τη τριτη και εν τη ημερα τη εβδομη', 'Two days.'], ['19.19', 'וכבס בגדיו ורחץ במים', 'πλυνει τα ιματια αυτου και λουσεται υδατι', 'Wash/bathe.'], ['19.19', 'וטהר בערב', 'ακαθαρτος εσται εως εσπερας', 'Clean at / unclean until evening.'], ['19.20', 'ונכרתה הנפש ההוא מתוך הקהל', 'εξολεθρευθησεται η ψυχη εκεινη εκ μεσου της συναγωγης', 'Cut off.'], ['19.21', 'והנגע במי הנדה יטמא עד הערב', 'ο απτομενος του υδατος του ραντισμου ακαθαρτος εσται εως εσπερας', 'Water contact.'], ['19.22', 'והנפש הנגעת תטמא עד הערב', 'η ψυχη η απτομενη ακαθαρτος εσται εως εσπερας', 'Secondary contact.'], ['20.1', 'ותמת שם מרים', 'ετελευτησεν εκει Μαριαμ', 'Death of Miriam.'], ['20.2', 'ולא היה מים לעדה', 'ουκ ην υδωρ τη συναγωγη', 'No water.'], ['20.8', 'קח את המטה', 'Λαβε την ραβδον', 'Take staff.'], ['20.8', 'ודברתם אל הסלע לעיניהם', 'λαλησατε προς την πετραν εναντι αυτων', 'Speak.'], ['20.8', 'ונתן מימיו', 'δωσει τα υδατα αυτης', 'Water.'], ['20.9', 'כאשר צוהו', 'καθα συνεταξεν Κυριος', 'Taking staff.'], ['20.10', 'שמעו נא המרים', 'Ακουσατε μου οι απειθεις', 'Rebels.'], ['20.11', 'ויך את הסלע במטהו פעמים', 'επαταξεν την πετραν τη ραβδω δις', 'Strike twice.'], ['20.11', 'ויצאו מים רבים', 'εξηλθεν υδωρ πολυ', 'Water produced.'], ['20.12', 'לא האמנתם בי להקדישני', 'ουκ επιστευσατε αγιασαι με', 'Trust and sanctify.'], ['20.12', 'לא תביאו את הקהל הזה', 'ουκ εισαξετε υμεις την συναγωγην ταυτην', 'Entry denied.'], ['20.13', 'מי מריבה', 'υδωρ αντιλογιας', 'Contention.'], ['20.14', 'וישלח משה מלאכים', 'απεστειλεν Μωυσης αγγελους', 'Human messengers.'], ['20.16', 'וישלח מלאך', 'αποστειλας αγγελον', 'Sent messenger.'], ['20.17', 'דרך המלך נלך', 'οδω βασιλικη πορευσομεθα', 'King road.'], ['20.18', 'לא תעבר בי', 'Ου διελευση δι εμου', 'Refused.'], ['20.21', 'ויט ישראל מעליו', 'εξεκλινεν Ισραηλ απ αυτου', 'Turned away.'], ['20.24', 'יאסף אהרן אל עמיו', 'Προστεθητω Ααρων προς τον λαον αυτου', 'Gathered.'], ['20.24', 'מריתם את פי', 'παρωξυνατε με', 'Rebelled/provoked.'], ['20.26', 'והלבשתם את אלעזר בנו', 'ενδυσον Ελεαζαρ τον υιον αυτου', 'Vestments.'], ['20.28', 'וילבש אתם את אלעזר בנו', 'ενεδυσεν Ελεαζαρ τον υιον αυτου', 'Transfer.'], ['20.29', 'שלשים יום', 'τριακοντα ημερας', 'Thirty days.'], ['21.2', 'והחרמתי את עריהם', 'αναθεματιω αυτον και τας πολεις αυτου', 'Greek also people.'], ['21.4', 'ותקצר נפש העם בדרך', 'ωλιγοψυχησεν ο λαος εν τη οδω', 'Nephesh short.'], ['21.5', 'ונפשנו קצה', 'η δε ψυχη ημων προσωχθισεν', 'Aversion.'], ['21.6', 'הנחשים השרפים', 'τους οφεις τους θανατουντας', 'Burning vs deadly.'], ['21.7', 'חטאנו', 'Ημαρτομεν', 'Confession.'], ['21.7', 'ויתפלל משה בעד העם', 'ηυξατο Μωυσης προς Κυριον περι του λαου', 'Intercession.'], ['21.8', 'עשה לך שרף', 'Ποιησον σεαυτω οφιν', 'Burning one vs serpent.'], ['21.8', 'ושים אתו על נס', 'θες αυτον επι σημειου', 'Standard/sign.'], ['21.8', 'כל הנשוך וראה אתו וחי', 'πας ο δεδηγμενος ιδων αυτον ζησεται', 'Conditional sign.'], ['21.9', 'נחש נחשת', 'οφιν χαλκουν', 'Bronze serpent.'], ['21.9', 'והביט אל נחש הנחשת וחי', 'επεβλεψεν επι τον οφιν τον χαλκουν και εζη', 'Look and live.'], ['21.14', 'בספר מלחמת יהוה', 'εν βιβλιω Πολεμος του κυριου', 'Named book.'], ['21.16', 'אסף את העם ואתנה להם מים', 'Συναγαγε τον λαον και δωσω αυτοις υδωρ', 'Gather and give water.'], ['21.21', 'וישלח ישראל מלאכים', 'απεστειλεν Μωυσης πρεσβεις', 'Israel messengers vs Moses elders.'], ['21.22', 'בדרך המלך נלך', 'οδω βασιλικη πορευσομεθα', 'Same request motif.'], ['21.23', 'ולא נתן סיחן את ישראל עבר בגבלו', 'ουκ εδωκεν Σηων τω Ισραηλ παρελθειν δια των οριων αυτου', 'No permission.'], ['21.24', 'כי עז גבול בני עמון', 'οτι Ιαζηρ ορια υιων Αμμων εστιν', 'Border variation.'], ['21.30', 'ונירם אבד חשבון עד דיבון', 'το σπερμα αυτων απολειται Εσεβων εως Δαιβων', 'Poetic divergence.'], ['21.32', 'לרגל את יעזר', 'κατασκεψασθαι την Ιαζηρ', 'Scout Jazer.'], ['21.34', 'אל תירא אתו', 'Μη φοβηθης αυτον', 'Do not fear.']]

def prior_evidence():
 out={}
 for fn,expected,refs,ns in [
 ('exodus-manna-governance.json','55d4fa85ac5df227c831d9dd336d6256b2914fcbef7b3464281308ffe82db3a8',['Exod.17.5','Exod.17.6','Exod.17.7'],['horeb_strike_command','meribah_speak_command','different_commands','same_reported_action','horeb_action_matches','meribah_action_mismatch','both_produced_water','output_not_compliance','no_water_only_compliance'])]:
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
 prior=pin('evidence/numbers-authority-mediation-inheritance.json','7c9be12e6f2f86335e86278f0ae2a76422f1b188c8fc805a65c830296f9ffa82')
 lev=pin('evidence/leviticus-examination.json','5ac5b002b5050af794657fa3f532745edea12e59288019a98fdeb805aec5f17e')
 materials=[{'reference':r['reference'],'hebrew_sha256':r['hebrew']['sha256'],'swete_sha256':r['swete']['sha256']} for r in lev['decisions'] if r['reference'] in ('Lev.14.4','Lev.14.5','Lev.14.6','Lev.14.7')]
 assert len(materials)==4
 assert norm('באצבעו') in norm(hb['19.4']['text']) and norm('δακτυλ') not in norm(gr['19.4'])
 assert norm('τοπον καθαρον') in norm(gr['19.3']) and norm('מקום טהור') not in norm(hb['19.3']['text'])
 return {'purification':{'days':[3,7],'evening_boundary':True,'corpse_days':7,'secondary_until_evening':True,'prior_leviticus_ledger_sha256':'5ac5b002b5050af794657fa3f532745edea12e59288019a98fdeb805aec5f17e','prior_materials':materials,'niddah':[bind(x,'5079') for x in ('19.9','19.13','19.20','19.21')],'chatat':[bind(x,'2403 b') for x in ('19.9','19.17')]},'nephesh_5315':{'prior':prior['constraints']['nephesh_5315'],'current':[bind(x,'5315') for x in ('19.11','19.13','19.18','19.20','19.22','21.4','21.5')],'scope':'Dead human, accountable person, persons present, contact holder, and idioms of collective impatience and aversion; no uniform metaphysical referent.'},'malakh_4397':[bind(x,'4397') for x in ('20.14','20.16')],'serpent':{'seraph':[bind(x,'8314 a') for x in ('21.6','21.8')],'nachash':[bind(x,'5175') for x in ('21.6','21.9')],'bronze':bind('21.9','5178 a'),'condition':'Bitten and looks, lives within named narrated episode; John 3:14–15 compares lifting and belief/life, not identical antecedent.'},'rock':{'horeb':'strike commanded','meribah':'speak commanded; struck twice','water_both':True,'meribah_entry_denied':['Moses','Aaron'],'scope':'Narrated causal and authority distinctions, not a universal outcome-to-compliance rule.'},'passage':{'edom':'refused; Israel turned away','sihon':'refused; conflict and possession','scope':'Different named outcomes; no generalized policy.'}}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-19-21.tsv');native_gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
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
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped purification and narrated outcome projections, not exhaustive ritual gates or theology.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/PurificationMeribahSerpent.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-purification-meribah-serpent-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('John.3.14', 'Μωυσης υψωσεν τον οφιν'), ('John.3.15', 'πιστευων'), ('John.12.33', 'θανατω'), ('1Cor.10.4', 'πετρα'), ('1Cor.10.9', 'οφεων'), ('Heb.9.13', 'σποδος δαμαλεως'), ('Heb.9.14', 'συνειδησιν')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 for entry in formal:
  if entry['theorem']=='reception_condition_distinct':entry['reception_witnesses']={r:nt[r] for r in ('John.3.14','John.3.15')}
 return {'checkpoint':'084','base_checkpoint':'083','book':'Numbers','source_registry':'sources/numbers-purification-meribah-serpent/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':GREEK_EXPECTED,'mapping':MAP,'note':'All displayed labels align in 19–21, with distinct clause readings preserved.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.19.2–19', 'target': 'Heb.9.11–14; 9.19–22', 'relation': 'Ashes of a heifer explicitly recalled; purification of flesh vs conscience argument; later comparison does not collapse ritual categories.'}, {'source': 'Num.20.8–13; Exod.17.5–7', 'target': '1Cor.10.4', 'relation': 'Rock/water wilderness reception; do not equate separate command contexts.'}, {'source': 'Num.21.6–9', 'target': '1Cor.10.9', 'relation': 'Wilderness serpents; wording and context retained.'}, {'source': 'Num.21.8–9', 'target': 'John.3.13–16; 8.28; 12.32–34', 'relation': 'Explicit Moses serpent lifting analogy at John 3:14; belief/life and later lifting language, no identity of sign/antitype or automatic ontology.'}],'constraints':constraints(hb,gr),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 19–21','','Checkpoint 084; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
