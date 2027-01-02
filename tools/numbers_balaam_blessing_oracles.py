"""Checkpoint 085: Numbers 22–24, Balaam, blessing, oracles."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/numbers-balaam-blessing-oracles'
OUT=ROOT/'evidence/numbers-balaam-blessing-oracles.json'; DRAFT=ROOT/'translation/numbers-22-24-candidate.md'
PINS={'OSHB-Numbers-22-24.xml': 'fe81ce4efcc8baa3b343a631fb4dc598bd75feeab864c0e5550c08cf3c7a1fb8', 'Swete-Numbers-22-24.tsv': 'b7f4948385df7aa618b6d7d92ae1825c1af09ea071bd205d703b6e5887b099c2', 'Nestle1904-balaam-blessing-oracles-reception.xml': 'd051dae06b3a2ff51bbeb6f489947d24ed7200c87c99ac0ac90c3d80a483824f'}
EXPECTED=[f'{c}.{v}' for c,n in [(22,41),(23,30),(24,25)] for v in range(1,n+1)]
NT=['Matt.2.1', 'Matt.2.2', 'Matt.2.9', 'Matt.2.10', 'Matt.2.11', '2Pet.1.19', '2Pet.2.15', '2Pet.2.16', 'Jude.1.11', 'Rev.2.14', 'Rev.2.26', 'Rev.2.27', 'Rev.2.28', 'Rev.5.5', 'Rev.22.16']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Numbers-22-24.xml').getroot().findall('.//{*}verse'):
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
 return {'checkpoint': '085', 'sources': [{'path': 'sources/numbers-balaam-blessing-oracles/OSHB-Numbers-22-24.xml', 'sha256': 'fe81ce4efcc8baa3b343a631fb4dc598bd75feeab864c0e5550c08cf3c7a1fb8', 'provenance': 'OSHB openscriptures/morphhb commit db6c5c9b46b8f39346f10915ddb1a70dcd429901 wlc/Num.xml Git blob 15339e5a99c7900cf37810f8d6d7f18c59ad0aa0; selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/numbers-balaam-blessing-oracles/Swete-Numbers-22-24.tsv', 'sha256': 'b7f4948385df7aa618b6d7d92ae1825c1af09ea071bd205d703b6e5887b099c2', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/numbers/22.htm, 23.htm, 24.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/numbers-balaam-blessing-oracles/Nestle1904-balaam-blessing-oracles-reception.xml', 'sha256': 'd051dae06b3a2ff51bbeb6f489947d24ed7200c87c99ac0ac90c3d80a483824f', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/01-matthew.xml': '06088037280bbaa43359d063424e735e6c13787c', 'xml/22-2peter.xml': 'b3c70ad93a724f4431234d9f6fbb00a34de97c28', 'xml/26-jude.xml': 'a341919d9a0d240555843a0b11f1583984c9bbf3', 'xml/27-revelation.xml': '0158878c8b1a32b5241139af685f4dd1eac8130b'}}]}
CONTROLS=[['22.5', 'וישלח מלאכים', 'απεστειλεν πρεσβεις', 'Messengers versus elders.'], ['22.6', 'את אשר תברך מברך', 'ους εαν ευλογησης συ ευλογηνται', 'Balak belief.'], ['22.7', 'וקסמים בידם', 'τα μαντεια εν ταις χερσιν αυτων', 'Divinations.'], ['22.8', 'כאשר ידבר יהוה אלי', 'α εαν λαληση Κυριος προς με', 'Word.'], ['22.12', 'לא תלך עמהם', 'Ου πορευση μετ αυτων', 'Do not go.'], ['22.12', 'לא תאר את העם כי ברוך הוא', 'ουδε καταραση τον λαον εστιν γαρ ευλογημενος', 'Do not curse.'], ['22.13', 'מאן יהוה', 'ουκ αφιησιν με ο θεος', 'Refused.'], ['22.14', 'מאן בלעם הלך עמנו', 'Ου θελει Βαλααμ πορευθηναι μεθ ημων', 'Reported as Balaam refusal.'], ['22.15', 'שרים רבים ונכבדים', 'αρχοντας πλειους και εντιμοτερους', 'More honored.'], ['22.17', 'כבד אכבדך מאד', 'εντιμως γαρ τιμησω σε', 'Honor.'], ['22.18', 'מלא ביתו כסף וזהב', 'πληρη τον οικον αυτου αργυριου και χρυσιου', 'Reward.'], ['22.18', 'לא אוכל לעבר את פי יהוה', 'ου δυνησομαι παραβηναι το ρημα Κυριου', 'Word constraint.'], ['22.20', 'אם לקרא לך באו האנשים', 'Ει καλεσαι σε παρεισιν οι ανθρωποι', 'Conditional travel.'], ['22.20', 'קום לך אתם', 'αναστας ακολουθησον αυτοις', 'Go.'], ['22.20', 'את הדבר אשר אדבר אליך אתו תעשה', 'το ρημα ο αν λαλησω προς σε τουτο ποιησεις', 'Do word.'], ['22.21', 'וילך עם שרי מואב', 'επορευθη μετα των αρχοντων Μωαβ', 'Departure.'], ['22.22', 'ויחר אף אלהים כי הולך הוא', 'ωργισθη θυμω ο θεος οτι επορευθη αυτος', 'Anger.'], ['22.22', 'מלאך יהוה בדרך לשטן לו', 'ο αγγελος του θεου ενδιαβαλειν αυτον', 'Adversarial function.'], ['22.23', 'ותרא האתון את מלאך יהוה', 'ιδουσα η ονος τον αγγελον του θεου', 'Donkey sees.'], ['22.23', 'ותט האתון מן הדרך', 'εξεκλινεν η ονος εκ της οδου αυτης', 'Turn aside.'], ['22.25', 'ותרא האתון את מלאך יהוה', 'ιδουσα η ονος τον αγγελον του θεου', 'Second sight.'], ['22.27', 'ותרא האתון את מלאך יהוה', 'ιδουσα η ονος τον αγγελον του θεου', 'Third sight.'], ['22.28', 'ויפתח יהוה את פי האתון', 'ηνοιξεν ο θεος το στομα της ονου', 'Opened mouth.'], ['22.28', 'זה שלש רגלים', 'τουτο τριτον', 'Three times.'], ['22.30', 'ההסכן הסכנתי לעשות לך כה', 'υπερορασει υπεριδουσα εποιησα σοι ουτως', 'Prior habit.'], ['22.31', 'ויגל יהוה את עיני בלעם', 'απεκαλυψεν δε ο θεος τους οφθαλμους Βαλααμ', 'Eyes uncovered.'], ['22.31', 'וירא את מלאך יהוה', 'ορα τον αγγελον Κυριου', 'Balaam sees.'], ['22.32', 'יצאתי לשטן', 'εξηλθον εις διαβολην σου', 'Opposition.'], ['22.33', 'ותראני האתון', 'ιδουσα με η ονος', 'Donkey saw.'], ['22.34', 'חטאתי כי לא ידעתי', 'Ημαρτηκα ου γαρ ηπισταμην', 'Confessed ignorance.'], ['22.35', 'לך עם האנשים', 'Συνπορευθητι μετα των ανθρωπων', 'Travel instruction.'], ['22.35', 'את הדבר אשר אדבר אליך אתו תדבר', 'το ρημα ο εαν ειπω προς σε τουτο φυλαξη λαλησαι', 'Speech constraint.'], ['22.38', 'הדבר אשר ישים אלהים בפי', 'το ρημα ο εαν βαλη ο θεος εις το στομα μου', 'Placed word.'], ['22.41', 'קצה העם', 'μερος τι του λαου', 'Partial view.'], ['23.1', 'שבעה מזבחת', 'επτα βωμους', 'Seven altars.'], ['23.1', 'שבעה פרים ושבעה אילים', 'επτα μοσχους και επτα κριους', 'Seven each.'], ['23.3', 'אולי יקרה יהוה לקראתי', 'ει μοι φανειται ο θεος εν συναντησει', 'Possible encounter.'], ['23.5', 'וישם יהוה דבר בפי בלעם', 'ενεβαλεν ο θεος ρημα εις στομα Βαλααμ', 'Word placed.'], ['23.6', 'וכל שרי מואב', 'παντες οι αρχοντες Μωαβ', 'Greek additionally spirit of God.'], ['23.7', 'לכה ארה לי יעקב', 'Δευρο αρασαι μοι τον Ιακωβ', 'Patron request.'], ['23.8', 'מה אקב לא קבה אל', 'τι αρασωμαι ον μη καταραται Κυριος', 'Not cursed.'], ['23.9', 'עם לבדד ישכן', 'λαος μονος κατοικησει', 'Dwells alone.'], ['23.10', 'תמת נפשי מות ישרים', 'αποθανοι η ψυχη μου εν ψυχαις δικαιων', 'Nephesh death.'], ['23.10', 'ותהי אחריתי כמהו', 'γενοιτο το σπερμα μου ως το σπερμα τουτων', 'Latter end vs seed.'], ['23.11', 'והנה ברכת ברך', 'και ιδου ευλογηκας ευλογιαν', 'Blessing.'], ['23.12', 'את אשר ישים יהוה בפי', 'οσα εαν εμβαλη ο θεος εις το στομα μου', 'Placed word.'], ['23.13', 'אפס קצהו תראה וכלו לא תראה', 'μερος τι αυτου οψη παντας δε ου μη ιδης', 'Partial view.'], ['23.14', 'ויבן שבעה מזבחת', 'ωκοδομησεν εκει επτα βωμους', 'Seven altars.'], ['23.16', 'וישם דבר בפיו', 'ενεβαλεν ρημα εις το στομα αυτου', 'Placed word.'], ['23.19', 'לא איש אל ויכזב', 'ουχ ως ανθρωπος ο θεος διαρτηθηναι', 'Not man.'], ['23.19', 'ובן אדם ויתנחם', 'ουδε ως υιος ανθρωπου απειληθηναι', 'Relent vs threat.'], ['23.19', 'ההוא אמר ולא יעשה', 'αυτος ειπας ουχι ποιησει', 'Speech/action.'], ['23.20', 'וברך ולא אשיבנה', 'ευλογησω και ου μη αποστρεψω', 'Nonreversal.'], ['23.21', 'לא הביט און ביעקב', 'ουκ εσται μοχθος εν Ιακωβ', 'Trouble.'], ['23.21', 'יהוה אלהיו עמו', 'Κυριος ο θεος αυτου μετ αυτου', 'With him.'], ['23.22', 'כתועפת ראם לו', 'ως δοξα μονοκερωτος αυτω', 'Wild ox/unicorn.'], ['23.23', 'לא נחש ביעקב ולא קסם בישראל', 'ου γαρ εστιν οιωνισμος εν Ιακωβ ουδε μαντεια εν Ισραηλ', 'Omens/divination.'], ['23.25', 'גם קב לא תקבנו גם ברך לא תברכנו', 'Ουτε καταραις καταραση μοι αυτον ουτε ευλογων μη ευλογησης αυτον', 'Changed request.'], ['23.26', 'כל אשר ידבר יהוה אתו אעשה', 'Το ρημα ο εαν λαληση ο θεος τουτο ποιησω', 'Constraint.'], ['23.27', 'אולי יישר בעיני האלהים', 'ει αρεσει τω θεω', 'Patron hypothesis.'], ['23.29', 'שבעה מזבחת', 'επτα βωμους', 'Third round.'], ['23.29', 'שבעה פרים ושבעה אילים', 'επτα μοσχους και επτα κριους', 'Named counts.'], ['24.1', 'טוב בעיני יהוה לברך את ישראל', 'καλον εστιν εναντι Κυριου ευλογειν τον Ισραηλ', 'Blessing good.'], ['24.1', 'ולא הלך כפעם בפעם לקראת נחשים', 'ουκ επορευθη κατα το ειωθος εις συναντησιν τοις οιωνοις', 'Abandons custom.'], ['24.2', 'ישראל שכן לשבטיו', 'τον Ισραηλ εστρατοπεδευκοτα κατα φυλας', 'Tribal camp.'], ['24.2', 'ותהי עליו רוח אלהים', 'εγενετο πνευμα θεου εν αυτω', 'Upon/in.'], ['24.3', 'הגבר שתם העין', 'ο ανθρωπος ο αληθινως ορων', 'Eye phrase.'], ['24.4', 'מחזה שדי יחזה', 'ορασιν θεου ειδεν', 'Vision.'], ['24.4', 'נפל וגלוי עינים', 'εν υπνω αποκεκαλυμμενοι οι οφθαλμοι αυτου', 'Fallen vs sleep.'], ['24.7', 'וירם מאגג מלכו', 'υψωθησεται η Γωγ βασιλεια', 'Agag vs Gog.'], ['24.7', 'וזרעו במים רבים', 'εξελευσεται ανθρωπος εκ του σπερματος αυτου', 'Seed clause differs.'], ['24.9', 'כרע שכב כארי וכלביא מי יקימנו', 'κατακλιθεις ανεπαυσατο ως λεων και ως σκυμνος τις αναστησει αυτον', 'Lion.'], ['24.9', 'מברכיך ברוך וארריך ארור', 'οι ευλογουντες σε ευλογηνται και οι καταρωμενοι σε κεκατηρανται', 'Blessing pattern.'], ['24.10', 'ברכת ברך זה שלש פעמים', 'ευλογων ευλογησας τριτον τουτο', 'Three blessings.'], ['24.11', 'מנעך יהוה מכבוד', 'εστερεσεν σε Κυριος της δοξης', 'Honor withheld.'], ['24.12', 'מלאכיך אשר שלחת אלי', 'τοις αγγελοις σου ους απεστειλας προς με', 'Human messengers.'], ['24.13', 'לעשות טובה או רעה מלבי', 'ποιησαι αυτο πονηρον η καλον παρ εμαυτου', 'From own heart.'], ['24.14', 'באחרית הימים', 'επ εσχατου των ημερων', 'Latter days.'], ['24.16', 'וידע דעת עליון', 'επισταμενος επιστημην παρα Υψιστου', 'Knowledge.'], ['24.17', 'דרך כוכב מיעקב', 'ανατελει αστρον εξ Ιακωβ', 'Star.'], ['24.17', 'וקם שבט מישראל', 'αναστησεται ανθρωπος εξ Ισραηλ', 'Sceptre/man.'], ['24.18', 'והיה ירשה שעיר', 'εσται κληρονομια Ησαυ', 'Seir vs Esau.'], ['24.20', 'ראשית גוים עמלק', 'Αρχη εθνων Αμαληκ', 'First.'], ['24.22', 'אשור תשבך', 'Ασσυριοι σε αιχμαλωτευσουσιν', 'Captivity.'], ['24.23', 'וישא משלו', 'αναλαβων την παραβολην αυτου', 'Greek Og addition.'], ['24.24', 'וענו אשור וענו עבר', 'κακωσουσιν Ασσουρ και κακωσουσιν Εβραιους', 'Asshur/Eber.']]

def prior_evidence():
 out={}
 for fn,expected,refs,ns in [
 ('numbers-purification-meribah-serpent.json','7db7b764aa56d1fbd0cabf4acfbf3b65b018dda14239e22d98b92e3ec95050aa',['Num.20.8','Num.20.11','Num.20.12'],['permission_and_reported_anger','contrary_word_not_licensed','matching_word_licensed'])]:
  p=ROOT/'evidence'/fn;b=p.read_bytes();assert sha(b)==expected
  d=json.loads(b);rs=[]
  for ref in refs:
   r=next(x for x in d['decisions'] if x['reference']==ref)
   rs.append({'reference':ref,'hebrew_sha256':r['hebrew']['sha256'],'swete_sha256':r['swete']['sha256']})
  for n in ns:out[n]={'ledger':'evidence/'+fn,'ledger_sha256':expected,'witnesses':rs,'relation':'Comparison of named instruction and action; not identity of events.'}
 return out
def constraints(hb,gr):
 def pin(path,expected):
  b=(ROOT/path).read_bytes();assert sha(b)==expected,(path,sha(b));return json.loads(b)
 def bind(ref,lemma):
  ts=[t for t in hb[ref]['tokens'] if lemma in t.get('lemma','').split('/')]
  assert ts,(ref,lemma)
  return {'reference':'Num.'+ref,'tokens':ts,'hebrew_sha256':hb[ref]['sha256'],'swete_sha256':sha(gr[ref].encode())}
 src=ROOT/'sources/oshb/Gen.xml';assert sha(src.read_bytes())=='0526e5c9a5fb4d907847645f954ed3d1268fa69decbd872056cedd2668d86449'
 tree=ET.parse(src).getroot()
 def genesis(c,v,expected,lemmas):
  path=f'evidence/genesis-{c:02d}-ledger.json';d=pin(path,expected);ref=f'Gen.{c}.{v}'
  rec=next(x for x in d['records'] if x['verse']==ref);el=next(x for x in tree.iter() if x.get('osisID')==ref)
  toks=[{'text':w.text,**w.attrib} for w in el.findall('{*}w') if set(w.get('lemma','').split('/'))&set(lemmas)]
  assert toks and all(t['id'] in rec['source_token_ids'] for t in toks)
  return {'reference':ref,'ledger':path,'ledger_sha256':expected,'candidate_sha256':rec['candidate_sha256'],'tokens':toks}
 prev=pin('evidence/numbers-purification-meribah-serpent.json','7db7b764aa56d1fbd0cabf4acfbf3b65b018dda14239e22d98b92e3ec95050aa')
 ru=pin('evidence/numbers-authority-mediation-inheritance.json','7c9be12e6f2f86335e86278f0ae2a76422f1b188c8fc805a65c830296f9ffa82')
 assert norm('πνευμα θεου') in norm(gr['23.6']) and norm('רוח') not in norm(hb['23.6']['text'])
 assert norm('Γωγ') in norm(gr['24.7']) and norm('אגג') in norm(hb['24.7']['text'])
 assert norm('ανθρωπος εξ Ισραηλ') in norm(gr['24.17']) and norm('שבט מישראל') in norm(hb['24.17']['text'])
 return {'travel':{'first':'prohibited; no curse','second':'conditional travel; do word','after_departure':'anger reported','messenger':'go; speak only word','scope':'No motive added to reconcile 22:20 and 22:22.'},'malakh_4397':{'prior':prev['constraints']['malakh_4397'],'current':[bind(x,'4397') for x in ('22.5','22.22','22.32','24.12')]},'satan_7854':{'current':[bind(x,'7854') for x in ('22.22','22.32')],'scope':'Messenger of YHWH as adversary to Balaam; Greek verb and noun of opposition; no proper-name identification.'},'nephesh_5315':{'prior':prev['constraints']['nephesh_5315']['current'],'current':bind('23.10','5315'),'scope':'Let my nephesh die; contrast Greek souls of righteous; no broad ontology.'},'ruach_7307':{'prior':ru['constraints']['ruach']['current'],'current':bind('24.2','7307'),'first_oracle_swete_adds_spirit':True,'scope':'Upon him vs in him; no universal mode of inspiration.'},'omens':{'divination':[bind(x,'7081') for x in ('22.7','23.23')],'omen':[bind(x,'5173') for x in ('23.23','24.1')],'prior_serpent':prev['constraints']['serpent']['nachash'],'scope':'5173 omen is distinct annotation from 5175 serpent; no collapse based on consonants.'},'relenting':{'genesis':genesis(6,6,'53d26c2bad5b211111d5bda47870579354eab973522deb1d3bbdb57edf76400a',['5162']),'numbers':bind('23.19','5162'),'scope':'Same root, different morphology and speech context; commitment to blessing is not a denial of Gen 6:6.'},'blessing_covenant':{'genesis_12':genesis(12,3,'91efe7434d5a62554cb83a3ad73a5e2c8cc5decf14ad05e3180b576d9e7ea809',['1288','779','7043']),'genesis_27':genesis(27,29,'d13efcba9555875a647a52a3bf63c0c706b9bae0f226de870fd12cc2cbe7d5fe',['1288','779']),'numbers':[bind('24.9','1288'),bind('24.9','779')],'scope':'Distinct blessing formulas; Gen 12:3 qll/arr, Gen 27:29 arr/arr and brk/brk in opposite sequence to Num 24:9.'},'royal_oracle':{'genesis_49':genesis(49,10,'8ff34b13581b3f2472bf682add664ae70662acac29c2e7ac94a94f261f5a4f7a',['7626']),'genesis_49_lion':genesis(49,9,'8ff34b13581b3f2472bf682add664ae70662acac29c2e7ac94a94f261f5a4f7a',['3766','7257','738 b','3833 c','6965 b']),'numbers_lion':[bind('24.9',x) for x in ('3766','7901','738 a','3833 c','6965 b')],'tribal_shevet':bind('24.2','7626'),'numbers_sceptre':bind('24.17','7626'),'star':bind('24.17','3556'),'agag':bind('24.7','90'),'swete_comparison':'Gog at 24.7; human at 24.17','scope':'Shared royal motif; no settled prophetic referent or chronology.'},'oracle_rounds':{'named_count':3,'altars_per_round':7,'bulls_prepared_per_round':7,'rams_prepared_per_round':7,'reported_blessings':3}}
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Numbers-22-24.tsv');native_gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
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
  a={'theorem':r['theorem'],'source_references':['Num.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped narrative and witness-report projections; no inferred motives or exhaustive theological permissions.'}
  if r['theorem'] in prior:a['prior_evidence']=prior[r['theorem']]
  formal.append(a)
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/BalaamBlessingOracles.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-balaam-blessing-oracles-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Matt.2.2', 'αστερα'), ('2Pet.2.15', 'Βαλααμ'), ('2Pet.2.16', 'υποζυγιον'), ('Jude.1.11', 'Βαλααμ'), ('Rev.2.14', 'Βαλααμ'), ('Rev.22.16', 'αστηρ')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'085','base_checkpoint':'084','book':'Numbers','source_registry':'sources/numbers-balaam-blessing-oracles/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':GREEK_EXPECTED,'mapping':MAP,'note':'All displayed labels align in 22–24, distinct clauses retained.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Num.22.15–35', 'target': '2Pet.2.15–16; Jude.1.11', 'relation': 'Balaam explicitly named, reward/way and donkey rebuke in reception; later evaluation kept distinct from narrated speech.'}, {'source': 'Num.22–24', 'target': 'Rev.2.14', 'relation': 'Balaam and Balak explicitly named; counsel claim is a later witness; do not reconstruct unstated actions in these chapters.'}, {'source': 'Num.24.17', 'target': 'Matt.2.1–2, 9–11; 2Pet.1.19; Rev.2.26–28; Rev.22.16', 'relation': 'Star/royal motif comparison, no explicit citation of Numbers established.'}, {'source': 'Num.24.9; Gen.49.9', 'target': 'Rev.5.5', 'relation': 'Lion/Judah motif comparison, not automatic identity of all oracles.'}],'constraints':constraints(hb,gr),'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Numbers 22–24','','Checkpoint 085; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
