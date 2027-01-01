"""Checkpoint 071: Leviticus 7–9, Hebrew-primary candidate and scoped controls."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; S=ROOT/'sources/leviticus-consecration'
OUT=ROOT/'evidence/leviticus-consecration.json'; DRAFT=ROOT/'translation/leviticus-07-09-candidate.md'
PINS={'OSHB-Leviticus-7-9.xml':'509f001d9213d078bde588dbb64cf0aba6462d22bb81a51936bbee55f3263f72','Swete-Leviticus-7-9.tsv':'4c46ca6c928894d688ea0143d595ae168db499778f9cb597ad162029c7161773'}
EXPECTED=[f'{c}.{v}' for c,n in [(7,38),(8,36),(9,24)] for v in range(1,n+1)]
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hebrew():
 out={}
 for v in ET.parse(S/'OSHB-Leviticus-7-9.xml').getroot().findall('.//{*}verse'):
  ref=v.attrib['osisID'].removeprefix('Lev.')
  tokens=[];pieces=[]
  for w in v:
   k=w.tag.rsplit('}',1)[-1]
   if k in ('w','seg'):
    t=''.join(w.itertext());tokens.append({'kind':k,'text':t,**w.attrib});pieces.append(t.replace('/','') if k=='w' else t)
  txt=' '.join(pieces).replace(' ־ ','־').replace(' ׃','׃')
  out[ref]={'native_reference':ref,'text':txt,'sha256':sha(txt.encode()),'tokens':tokens}
 assert list(out)==EXPECTED
 return out
def registry():
 return {'checkpoint':'071','sources':[{'path':'sources/leviticus-consecration/OSHB-Leviticus-7-9.xml','sha256':PINS['OSHB-Leviticus-7-9.xml'],'provenance':'OSHB openscriptures/morphhb wlc/Lev.xml Git blob 71dca6003694912dd283b5d4f7e98d0790a123f6, exact chapter elements extracted; Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'},{'path':'sources/leviticus-consecration/Swete-Leviticus-7-9.tsv','sha256':PINS['Swete-Leviticus-7-9.tsv'],'provenance':'Swete 1909 fourth edition via BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/leviticus/7.htm, 8.htm, 9.htm; displayed English-adjusted labels; editorial headings and HTML stripped; underlying public domain; digital transcription GPL v3.0 per source; attribute Eliran Wong.'},{'path':'sources/exodus-priesthood/Nestle1904-Heb7-tokens.tsv','sha256':sha((ROOT/'sources/exodus-priesthood/Nestle1904-Heb7-tokens.tsv').read_bytes()),'provenance':'Reused pinned checkpoint 065 Nestle 1904 word rows; exact source identity as existing registry; not independent corroboration.'}]}
CONTROLS=[
('7.6','במקום קדוש','ἐν τόπῳ ἁγίῳ','Holy place; priestly eating'),
('7.7','תורה אחת','νόμος εἷς','Common scoped instruction'),
('7.8','עור העלה','τὸ δέρμα','Skin entitlement'),
('7.10','איש כאחיו','ἑκάστῳ τὸ ἴσον','Equal portion'),
('7.13','לחם חמץ','ἄρτοις ζυμίταις','Leavened bread'),
('7.15','ביום קרבנו','ἐν ᾗ ἡμέρᾳ δωρεῖται','Same day'),
('7.16','וממחרת','τῇ αὔριον','Next day'),
('7.17','ביום השלישי','ἡμέρας τρίτης','Third day disposal'),
('7.18','לא יחשב לו','οὐ λογισθήσεται αὐτῷ','No reckoning to offerer'),
('7.18','והנפש האכלת','ἡ δὲ ψυχὴ','Eater as person'),
('7.19','כל טהור','πᾶς καθαρὸς','Clean eater'),
('7.20','ונכרתה הנפש','ἀπολεῖται ἡ ψυχὴ','Cut off; mode open'),
('7.24','לכל מלאכה','εἰς πᾶν ἔργον','Nonfood use'),
('7.26','וכל דם','πᾶν αἷμα','Blood restriction'),
('7.30','ידיו תביאינה','αἱ χεῖρες αὐτοῦ','Offerer hands'),
('7.31','לאהרן ולבניו','Ἀαρὼν καὶ ἔσται τοῖς υἱοῖς','Breast shared'),
('7.33','שוק הימין','βραχίων ὁ δεξιὸς','Limb assignment and lexical difference'),
('7.37','ולמלואים','τῆς τελειώσεως','Installation/Greek completion'),
('8.3','כל העדה','πᾶσαν τὴν συναγωγὴν','Public gathering'),
('8.6','וירחץ אתם במים','ἔλουσεν αὐτοὺς ὕδατι','Water washing'),
('8.8','האורים ואת התמים','δήλωσιν καὶ τὴν ἀλήθειαν','Names and Greek interpretation'),
('8.11','שבע פעמים','ἑπτάκις','Seven sprinklings'),
('8.12','ראש אהרן','κεφαλὴν Ἀαρών','Anointing Aaron'),
('8.15','ויחטא את המזבח','ἐκαθάρισεν τὸ θυσιαστήριον','Altar purification'),
('8.15','לכפר עליו','ἐξιλάσασθαι ἐπ᾽ αὐτοῦ','Atonement upon altar'),
('8.22','איל המלאים','κριὸν τελειώσεως','Ram of installation'),
('8.29','למשה היה למנה','Μωσῇ ἐν μερίδι','Moses portion'),
('8.33','שבעת ימים','ἑπτὰ ἡμέρας','Seven days'),
('8.33','ימלא את ידכם','τελειώσει τὰς χεῖρας','Fill hands'),
('8.34','לכפר עליכם','ἐξιλάσασθαι περὶ ὑμῶν','Atonement for priests'),
('8.35','ולא תמותו','ἵνα μὴ ἀποθάνητε','Warning'),
('8.36','ביד משה','τῷ Μωσῇ','Commission mediated'),
('9.1','ביום השמיני','τῇ ἡμέρᾳ τῇ ὀγδόῃ','Eighth day'),
('9.4','יהוה נראה אליכם','Κύριος ὀφθήσεται ἐν ὑμῖν','Appearance announcement'),
('9.6','כבוד יהוה','δόξα Κυρίου','Glory'),
('9.7','בעדך ובעד העם','περὶ σεαυτοῦ καὶ τοῦ οἴκου σου','First beneficiary differs'),
('9.7','וכפר בעדם','ἐξίλασαι περὶ αὐτῶν','Later people offering both'),
('9.8','אשר לו','τὸ περὶ τῆς ἁμαρτίας','Aaron own; Greek does not state possessive here'),
('9.15','קרבן העם','δῶρον τοῦ λαοῦ','People offering'),
('9.17','מלבד עלת הבקר','χωρὶς τοῦ ὁλοκαυτώματος τοῦ πρωινοῦ','Additional morning offering'),
('9.22','ויברכם','εὐλόγησεν αὐτούς','First blessing'),
('9.23','וירא כבוד יהוה אל כל העם','ὤφθη ἡ δόξα Κυρίου παντὶ τῷ λαῷ','Glory to all'),
('9.24','ותצא אש','ἐξῆλθεν πῦρ','Fire issues'),
('9.24','ויפלו על פניהם','ἔπεσαν ἐπὶ πρόσωπον','Prostration')
]
def generate():
 for n,h in PINS.items():assert sha((S/n).read_bytes())==h,n
 hb=hebrew();gr={r['chapter']+'.'+r['verse']:r['text'] for r in rows(S/'Swete-Leviticus-7-9.tsv')}
 assert list(gr)==EXPECTED
 ds=rows(S/'decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[]
 for r in ds:
  x=r['reference'];assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Lev.'+x,'hebrew':hb[x],'swete':{'displayed_reference':x,'text':gr[x],'sha256':sha(gr[x].encode())},'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})
 controls=[]
 for x,h,g,note in CONTROLS:
  assert norm(h) in norm(hb[x]['text']) and norm(g) in norm(gr[x]),(x,h,g,hb[x]['text'],gr[x])
  controls.append({'reference':'Lev.'+x,'hebrew_anchor':h,'swete_anchor':g,'note':note,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())})
 formal=[]
 for r in rows(S/'formal-map.tsv'):
  refs=r['references'].split()
  formal.append({'theorem':r['theorem'],'source_references':['Lev.'+x for x in refs],'witnesses':[{'reference':'Lev.'+x,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())} for x in refs],'scope':'Named procedural relations or explicit countermodels; do not infer universal ritual causality or ontology.'})
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/ConsecrationPresence.lean').read_text(),re.M)==[x['theorem'] for x in formal]
 nt={}
 for r in rows(ROOT/'sources/exodus-priesthood/Nestle1904-Heb7-tokens.tsv'):
  if r['reference'] in ('Heb 7:26','Heb 7:27','Heb 7:28'):
   nt.setdefault(r['reference'],[]).append(r)
 assert list(nt)==['Heb 7:26','Heb 7:27','Heb 7:28']
 for ref,anchor in [('Heb 7:27','πρότερον'),('Heb 7:28','τετελειωμένον')]:
  assert norm(anchor) in norm(' '.join(w['text'] for w in nt[ref])),ref
 return {'checkpoint':'071','base_checkpoint':'070','book':'Leviticus','source_registry':'sources/leviticus-consecration/registry.json','source_sha256':{**PINS,**{n:sha((S/n).read_bytes()) for n in ('decisions.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(ds),'bounded_open':sum(r['status']=='O' for r in ds),'hebrew_word_elements':sum(t['kind']=='w' for h in hb.values() for t in h['tokens']),'source_controls':len(controls),'formal_theorems':len(formal),'nt_reception_verses':len(nt)},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'mapping':{x:x for x in EXPECTED},'note':'Same displayed labels; clauses differ at 8:10–11. Swete displayed labels are English-adjusted.'},'source_controls':controls,'formal_mapping':formal,'reception_witnesses':nt,'reception_edges':[{'source':'Lev.9.7–15','target':'Heb 7:26–28','relation':'Aaron own offering and then people offering contrasted with later high priest claim; preserve first beneficiary difference and later once-for-all reception.'},{'source':'Lev.8.22,33','target':'Heb 7:28','relation':'Swete installation vocabulary teleiosis/teleioo and later Son perfected; shared lexical family does not identify fulfillment or imply timeless flawlessness.'}],'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Leviticus 7–9','','Checkpoint 071; Hebrew-primary candidate. ‡ marks bounded-open. Compare full edition-specific notes and source hashes in evidence ledger.',''];last=''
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
