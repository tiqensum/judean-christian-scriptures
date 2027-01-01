"""Checkpoint 073: Leviticus 13–15, examination and restoration."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/leviticus-examination'
OUT=ROOT/'evidence/leviticus-examination.json'; DRAFT=ROOT/'translation/leviticus-13-15-candidate.md'
PINS={'OSHB-Leviticus-13-15.xml': 'f5ffb07eda3340fe16e923de81e5f946138b28cc69cf9d359af0ada636b7b8e3', 'Swete-Leviticus-13-15.tsv': 'dd967a04b3692f765b25509c4fd5f74eaf6af7ca588b5b4c840fc51058b56cdd', 'Nestle1904-examination-reception.xml': 'c17a31ff642509a590c399fd4d46cee3472837babb588e671090943a40b21c26'}
EXPECTED=[f'{c}.{v}' for c,n in [(13,59),(14,57),(15,33)] for v in range(1,n+1)]
NT=['Matt.8.2', 'Matt.8.3', 'Matt.8.4', 'Mark.1.40', 'Mark.1.41', 'Mark.1.42', 'Mark.1.43', 'Mark.1.44', 'Mark.5.25', 'Mark.5.26', 'Mark.5.27', 'Mark.5.28', 'Mark.5.29', 'Mark.5.30', 'Mark.5.31', 'Mark.5.32', 'Mark.5.33', 'Mark.5.34', 'Luke.17.12', 'Luke.17.13', 'Luke.17.14', 'Luke.17.15', 'Luke.17.16', 'Luke.17.17', 'Luke.17.18', 'Luke.17.19']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Leviticus-13-15.xml').getroot().findall('.//{*}verse'):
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
 return {'checkpoint': '073', 'sources': [{'path': 'sources/leviticus-examination/OSHB-Leviticus-13-15.xml', 'sha256': 'f5ffb07eda3340fe16e923de81e5f946138b28cc69cf9d359af0ada636b7b8e3', 'provenance': 'OSHB openscriptures/morphhb wlc/Lev.xml Git blob 71dca6003694912dd283b5d4f7e98d0790a123f6; exact selected chapter elements; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'}, {'path': 'sources/leviticus-examination/Swete-Leviticus-13-15.tsv', 'sha256': 'dd967a04b3692f765b25509c4fd5f74eaf6af7ca588b5b4c840fc51058b56cdd', 'provenance': 'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/leviticus/13.htm, 14.htm, 15.htm; displayed labels; stripped headings and HTML; underlying public domain; digital transcription GPL v3.0; Eliran Wong.'}, {'path': 'sources/leviticus-examination/Nestle1904-examination-reception.xml', 'sha256': 'c17a31ff642509a590c399fd4d46cee3472837babb588e671090943a40b21c26', 'provenance': 'biblicalhumanities/Nestle1904 commit 713f28a3b7d4d66132f5aa809fa223fe79762e5d; exact ordered word elements; Nestle 1904 public domain.', 'parents': {'xml/01-matthew.xml': '06088037280bbaa43359d063424e735e6c13787c', 'xml/02-mark.xml': '89e8b868f1adac0cf9baaed1deac506a9d254e94', 'xml/03-luke.xml': 'e3691b4f82e4d64d5e02a8847de119862184010a'}}]}
CONTROLS=[('13.2', 'נגע צרעת', 'αφη λεπρας', 'Affliction category'), ('13.3', 'שער בנגע הפך לבן', 'η θριξ εν τη αφη μεταβαλη λευκη', 'White hair criterion'), ('13.4', 'שבעת ימים', 'επτα ημερας', 'Observation interval'), ('13.5', 'שבעת ימים שנית', 'επτα ημερας το δευτερον', 'Second interval'), ('13.6', 'כהה הנגע', 'αμαυρα η αφη', 'Faded affliction'), ('13.8', 'פשתה המספחת בעור', 'μετεπεσεν η σημασια εν τω δερματι', 'Relapse'), ('13.11', 'לא יסגרנו', 'και αφοριει αυτον', 'Negative versus positive confinement'), ('13.13', 'כלו הפך לבן', 'παν μετεβαλεν λευκον', 'All white'), ('13.14', 'בשר חי יטמא', 'χρως ζων μιανθησεται', 'Living flesh unclean'), ('13.17', 'וטהר הכהן', 'καθαριει ο ιερευς', 'Priestly classification'), ('13.23', 'צרבת השחין', 'ουλη του ελκους', 'Boil scar'), ('13.27', 'נגע צרעת הוא', 'εν τω ελκει εξηνθησεν', 'Greek boil phrase in burn context'), ('13.30', 'שער צהב דק', 'θριξ ξανθιζουσα λεπτη', 'Thin yellow hair'), ('13.31', 'שער שחר אין בו', 'θριξ ξανθιζουσα ουκ εστιν', 'Black versus yellow absence'), ('13.33', 'ואת הנתק לא יגלח', 'το δε θραυσμα ου ξυρηθησεται', 'Do not shave site'), ('13.36', 'לא יבקר הכהן לשער הצהב', 'ουκ επισκεψεται ο ιερευς περι της τριχος της ξανθης', 'Relapse no yellow check'), ('13.37', 'נרפא הנתק', 'υγιακεν το θραυσμα', 'Healing'), ('13.40', 'קרח הוא טהור הוא', 'φαλακρος εστιν καθαρος εστιν', 'Bald clean'), ('13.45', 'טמא טמא יקרא', 'ακαθαρτος κεκλησεται', 'Call versus be called'), ('13.46', 'מחוץ למחנה', 'εξω της παρεμβολης', 'Outside camp'), ('13.47', 'נגע צרעת', 'αφη λεπρας', 'Garment affliction'), ('13.51', 'צרעת ממארת', 'λεπρα εμμονος', 'Persistent affliction'), ('13.54', 'שבעת ימים שנית', 'επτα ημερας το δευτερον', 'Wash and observe'), ('13.55', 'לא הפך הנגע את עינו', 'μη μετεβαλεν την οψιν η αφη', 'Unchanged appearance'), ('13.56', 'וקרע אתו', 'απορρηξει αυτο', 'Tear out'), ('13.58', 'וכבס שנית וטהר', 'πλυθησεται το δευτερον καθαρον εσται', 'Second wash'), ('14.3', 'נרפא נגע הצרעת', 'ιαται η αφη της λεπρας', 'Healed before inspection rite'), ('14.7', 'שבע פעמים', 'επτακις', 'Seven sprinklings'), ('14.8', 'מחוץ לאהלו שבעת ימים', 'εξω του οικου αυτου επτα ημερας', 'Tent waiting'), ('14.9', 'ביום השביעי', 'τη ημερα τη εβδομη', 'Seventh day'), ('14.10', 'ביום השמיני', 'τη ημερα τη ογδοη', 'Eighth day'), ('14.14', 'דם האשם', 'αιματος του της πλημμελιας', 'Reparation blood'), ('14.18', 'וכפר עליו הכהן', 'εξιλασεται περι αυτου ο ιερευς', 'Atonement for him'), ('14.19', 'מטמאתו', 'απο της αμαρτιας αυτου', 'Uncleanness vs sin'), ('14.21', 'דל הוא ואין ידו משגת', 'πενηται η χειρ αυτου και μη ευρισκη', 'Means limitation'), ('14.31', 'וכפר הכהן על המטהר', 'εξιλασεται ο ιερευς περι του καθαριζομενου', 'Means-adjusted atonement'), ('14.35', 'כנגע נראה לי בבית', 'ωσπερ αφη εωραται μου εν τη οικια', 'Tentative report'), ('14.36', 'בטרם יבא הכהן', 'προ του εισελθοντα ιδειν τον ιερεα', 'Empty before examination'), ('14.39', 'פשה הנגע בקירת הבית', 'ου διεχυθη η αφη εν τοις τοιχοις της οικιας', 'Hebrew positive versus Swete negative spread'), ('14.40', 'וחלצו את האבנים', 'εξελουσιν τους λιθους', 'Stone removal'), ('14.43', 'ישוב הנגע', 'επελθη παλιν αφη', 'Recurrence'), ('14.45', 'ונתץ את הבית', 'καθελουσιν την οικιαν', 'Demolition'), ('14.48', 'כי נרפא הנגע', 'οτι ιαθη η αφη', 'House affliction healed'), ('14.53', 'וכפר על הבית', 'εξιλασεται περι της οικιας', 'Atonement for house'), ('15.5', 'וטמא עד הערב', 'ακαθαρτος εσται εως εσπερας', 'Until evening'), ('15.12', 'כלי חרש', 'σκευος οστρακινον', 'Earthen vessel'), ('15.13', 'שבעת ימים לטהרתו', 'επτα ημερας εις τον καθαρισμον', 'Count seven days'), ('15.14', 'ביום השמיני', 'τη ημερα τη ογδοη', 'Eighth day male'), ('15.18', 'וטמאו עד הערב', 'ακαθαρτοι εσονται εως εσπερας', 'Both until evening'), ('15.25', 'בלא עת נדתה', 'ουκ εν καιρω της αφεδρου αυτης', 'Beyond menstrual time'), ('15.27', 'הנוגע בם', 'ο απτομενος αυτης', 'Them versus her'), ('15.28', 'וספרה לה שבעת ימים', 'εξαριθμησεται αυτη επτα ημερας', 'Count seven days female'), ('15.29', 'ביום השמיני', 'τη ημερα τη ογδοη', 'Eighth day female'), ('15.31', 'בטמאם את משכני אשר בתוכם', 'εν τω μιαινειν αυτους την σκηνην μου την εν αυτοις', 'Sanctuary defilement')]
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();grows=rows(S/'Swete-Leviticus-13-15.tsv');gr={r['chapter']+'.'+r['verse']:r['text'] for r in grows}
 assert list(gr)==EXPECTED and len(grows)==len(gr)
 ds=rows(S/'decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[]
 for r in ds:
  x=r['reference'];assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Lev.'+x,'hebrew':hb[x],'swete':{'displayed_reference':x,'text':gr[x],'sha256':sha(gr[x].encode())},'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})
 controls=[]
 for x,h,g,note in CONTROLS:
  assert norm(h) in norm(hb[x]['text']) and norm(g) in norm(gr[x]),(x,h,g,hb[x]['text'],gr[x])
  controls.append({'reference':'Lev.'+x,'hebrew_anchor':h,'swete_anchor':g,'note':note,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())})
 def evidence(x):return {'reference':'Lev.'+x,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())}
 formal=[]
 for r in rows(S/'formal-map.tsv'):
  refs=r['references'].split()
  formal.append({'theorem':r['theorem'],'source_references':['Lev.'+x for x in refs],'witnesses':[evidence(x) for x in refs],'scope':'Scoped procedural abstraction, not medical advice, universal classifier or ontology. The model omits unspecified branches; negative-risk cases refer only to the modeled conjunction, not universal safety.'})
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/ExaminationRestoration.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for w in ET.parse(S/'Nestle1904-examination-reception.xml').getroot():
  ref,ordinal=w.attrib['osisId'].split('!');toks=nt.setdefault(ref,[]);assert int(ordinal)==len(toks)+1;toks.append({'text':w.text,**w.attrib})
 assert list(nt)==NT
 for ref,anchor in [('Matt.8.4','τω ιερει'),('Mark.1.44','τω ιερει'),('Mark.5.29','η πηγη του αιματος'),('Luke.17.14','τοις ιερευσιν')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),(ref,anchor)
 return {'checkpoint':'073','base_checkpoint':'072','book':'Leviticus','source_registry':'sources/leviticus-examination/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(gr),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for row in hb.values() for t in row['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt),'native_notes':sum(len(x['variant_notes']) for x in hb.values()),'native_variant_notes':sum(v['attributes'].get('type')=='variant' for x in hb.values() for v in x['variant_notes'])},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'mapping':{x:x for x in EXPECTED},'note':'Label alignment does not imply semantic equivalence; preserve edition differences at 13:11, 13:31, 14:39 and 15:27.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source': 'Lev.14.2–4,10–20', 'target': 'Matt.8.2–4; Mark.1.40–44', 'relation': 'Healing/cleansing and later priestly presentation and Moses-commanded offering distinguished.'}, {'source': 'Lev.14.2–3', 'target': 'Luke.17.12–19', 'relation': 'Jesus commands presentation to priests; cleansing occurs as they go; Samaritan return further distinguished.'}, {'source': 'Lev.15.25–30', 'target': 'Mark.5.25–34', 'relation': 'Discharge and healing narrative; no claim that every procedural requirement or ritual state is stated in Mark.'}],'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Leviticus 13–15','','Checkpoint 073; Hebrew-primary candidate. ‡ marks bounded-open. Compare edition-specific notes and source hashes in evidence ledger.',''];last=''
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
