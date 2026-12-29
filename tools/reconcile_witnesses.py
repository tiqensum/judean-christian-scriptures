#!/usr/bin/env python3
"""Cross-witness reconciliation, exact local edition rows, no new external extraction."""
import argparse, hashlib, json, pathlib, re, unicodedata
from xml.etree import ElementTree as ET
import jcs
ROOT=pathlib.Path('.')
SW='sources/reconciliation/Swete-Genesis-reconciliation.tsv'
H='sources/anthropology/hebrew-selected.xml'
P='sources/promises/hebrew-selected.xml'
HC='sources/genesis-closure/hebrew-context.json'
N='sources/genesis-closure/nestle1904-closure.tsv'
N2='sources/covenant-identity/nestle1904-covenant.tsv'
N3='sources/joseph-judah/nestle1904-joseph.tsv'
NA='sources/anthropology/greek-selected.txt'
N4='sources/formation-providence/nestle1904-formation.tsv'
NR='sources/genesis-closure/nestle1904-reception.tsv'
NP='sources/inheritance-succession/nestle1904-acts7.tsv'
N5='sources/greek/nestle1904-1cor15.tsv'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def norm(s):
 return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def heb_xml(file,ref):
 rows=[e for e in ET.parse(file).getroot().iter() if e.tag.endswith('}verse') and e.attrib.get('osisID')==ref]
 assert len(rows)==1,(file,ref)
 return ' '.join(''.join(w.itertext()).replace('/','') for w in rows[0].iter() if w.tag.endswith('}w'))
def exact(file,ref):
 if file.endswith('.xml'):return heb_xml(file,ref)
 if file.endswith('.json'):return ' '.join(t['display'] for t in jcs.read(file)[ref])
 lines=pathlib.Path(file).read_text(encoding='utf-8-sig').splitlines()
 if file.endswith('.txt'):
  got=[r.split(' ',1)[1] for r in lines if r.startswith(ref+' ')];assert len(got)==1,(file,ref);return got[0]
 rows=[l.split('\t') for l in lines[1:]]
 header=lines[0].split('\t')
 if header[:3]==['chapter','verse','text']:
  got=[r[2] for r in rows if '.'.join(r[:2])==ref]
 elif header[:4]==['book','chapter','verse','text']:
  got=[r[3] for r in rows if r[0]+' '+r[1]+':'+r[2]==ref]
 elif header[:2]==['reference','ordinal']:
  got=[r[2] for r in rows if r[0]==ref]
  assert [int(r[1]) for r in rows if r[0]==ref]==list(range(1,len(got)+1))
  return ' '.join(got) if got else (_ for _ in ()).throw(AssertionError((file,ref)))
 elif header[:2]==['reference','text']:
  got=[r[1] for r in rows if r[0]==ref]
 else:raise ValueError((file,header))
 assert len(got)==1,(file,ref,len(got));return got[0]
# ref, exact diagnostic source substring (accents ignored only for matching;
# original source text retained in output). Hebrew words may contain cantillation.
GROUPS={
 'life_and_resurrection':[
 (SW,'2.7','ψυχὴν ζῶσαν'),(SW,'1.24','ψυχὴν'),(SW,'35.18','ἀφιέναι'),
 (H,'1Kgs.17.21','נפש הילד'),(H,'1Kgs.17.22','ויחי'),(H,'Eccl.9.5','והמתים אינם יודעים מאומה'),
 (H,'Eccl.9.10','בשאול'),(H,'Eccl.12.7','והרוח תשוב אל האלהים'),
 (H,'Ezek.18.4','הנפש החטאת היא תמות'),(H,'Ezek.37.5','רוח וחייתם'),(H,'Ezek.37.11','כל בית ישראל'),
 (N5,'1Cor 15:45','ψυχὴν ζῶσαν'),(N2,'1Cor 15:42','ἀνάστασις τῶν νεκρῶν'),
 (N2,'1Cor 15:44','σῶμα ψυχικόν'),(NA,'01.10.28','ψυχὴν καὶ σῶμα ἀπολέσαι'),
 (NA,'03.16.22','ἀπέθανεν'),(NA,'03.16.23','ἐν τῷ Ἅιδῃ'),(NA,'03.16.31','ἐκ νεκρῶν ἀναστῇ'),
 ],
 'ruach':[
 (SW,'1.2','πνεῦμα θεοῦ'),(SW,'6.3','τὸ πνεῦμά μου'),(SW,'6.17','πνεῦμα ζωῆς'),
 (SW,'7.22','πνοὴν ζωῆς'),(SW,'8.1','πνεῦμα'),(H,'Ps.104.29','רוחם יגועון'),
 (H,'Ps.104.30','תשלח רוחך יבראון'),(H,'Ezek.37.14','רוחי בכם וחייתם'),(H,'Eccl.12.7','הרוח תשוב'),
 ],
 'death_warning':[(SW,'2.17','θανάτῳ ἀποθανεῖσθε'),(SW,'20.7','ἀποθανῇ σὺ'),(N4,'Rom 5:12','διὰ τῆς ἁμαρτίας ὁ θάνατος')],
 'seed_and_land':[(SW,'3.15','σπέρματός'),(SW,'13.15','σπέρματί'),(SW,'22.17','σπέρμα'),
 (NP,'Acts 7:5','οὐδὲ βῆμα ποδός'),(N,'Gal 3:16','ὅς ἐστιν Χριστός'),(N,'Gal 3:29','σπέρμα ἐστέ'),
 (N,'Heb 11:13','μὴ κομισάμενοι τὰς ἐπαγγελίας'),(N,'Heb 11:39','οὐκ ἐκομίσαντο'),(N,'Heb 11:40','χωρὶς ἡμῶν'),
 (P,'Josh.21.43','כל הארץ'),(P,'Josh.21.45','הכל בא'),(HC,'Josh.24.32','לנחלה')],
 'judah_and_david':[(SW,'49.10','τὰ ἀποκείμενα αὐτῷ'),(P,'2Sam.7.12','זרעך אחריך'),(P,'2Sam.7.13','כסא ממלכתו'),
 (P,'2Sam.7.16','כסאך'),(HC,'1Chr.5.1','בכרתו'),(HC,'1Chr.5.2','יהודה גבר'),
 (N3,'Acts 2:29','ἐτελεύτησεν καὶ ἐτάφη'),(N3,'Acts 2:30','καρποῦ τῆς ὀσφύος'),(NR,'Rev 5:5','ἡ Ῥίζα Δαυείδ')],
 'exodus_attention':[(SW,'50.24','ἐπισκοπῇ'),(HC,'Exod.13.19','פקד יפקד'),(HC,'Josh.24.32','עצמות יוסף')],
 'edition_conflicts':[(SW,'4.8','Διέλθωμεν εἰς τὸ πεδίον'),(SW,'46.27','ἑβδομήκοντα πέντε'),(SW,'47.31','ῥάβδου'),
 (NP,'Acts 7:14','ἑβδομήκοντα πέντε'),(NP,'Acts 7:16','Ἀβραὰμ'),(HC,'Josh.24.32','קנה יעקב')],
}
# Distinct assessments, with genuine adverse evidence retained.
ASSESS={
 'life_and_resurrection':{
 'supports':'Gen 2:7, animal uses, 35:18, death and revival vocabulary; 1 Kgs 17:21–22 explicitly has nephesh returning AND child living; Ezek 18:4 says sinning nephesh dies; Eccl 9 and 12 link death, dust, ruach and divine giver. 1 Cor 15:42–45 explicitly contrasts resurrection body and first/last Adam.',
 'adverse':'Matt 10:28 distinguishes human killing of soma from inability to kill psyche; God can destroy both. Luke 16:22–31 depicts the dead speaking and being tormented, with resurrection referenced at end. Eccl 12:7 explicitly says ruach returns to God. Do not erase any of these.',
 'resolution':'Contextually prefer living being/life/person in Genesis; distinguish physical death, resuscitation, resurrection and final divine judgment; an intrinsically immortal conscious entity is not entailed by these Genesis terms. Matt 10:28 and Luke 16 remain independent tests, not dismissed by a gloss. Universal intermediate-state ontology not closed.'},
 'ruach':{
 'supports':'Swete renders 1:2 and 8:1 with pneuma; Hebrew explicitly distinguishes hovering and caused passing. 7:22 Swete pnoe zoes compresses the Hebrew compound. Psalm 104:29–30 pairs creatures’ ruach taken with dying/return to dust and God’s ruach sent with creation.',
 'adverse':'Divine possessives and endowment differ from ordinary wind. Eccl 12:7 uses return to God; Ezek 37:14 has God’s ruach in the people. Ezek 37:11 identifies bones in vision as whole house of Israel; this is not a license to replace every ruach with weather.',
 'resolution':'Constrain source-local meanings: wind 8:1, life breath flood context, disposition in living people, divine association/endowment elsewhere. Gen 1:2 wind/spirit/breath and relational syntax remain open; same Greek term is evidence of semantic overlap, not disambiguation.'},
 'death_warning':{
 'supports':'Hebrew mot tamut emphatic construction and Greek thanato apothaneisthe in Gen 2:17. Gen 20:7 has comparable Hebrew emphatic conditional warning, but Swete renders it without the repeated death noun; 3:19 and 5:5 locate return to dust and eventual actual death; Rom 5:12 relates sin and death.',
 'adverse':'The wording “in the day” cannot be silently removed; temporal interval and nature of consequence need independent syntax/narrative test. A later doctrinal reading cannot supply a missing mechanism.',
 'resolution':'Retain “in the day ... surely die” with alternative “when”; do not infer immediate biological death or spiritual death from emphatic verb morphology alone.'},
 'seed_and_land':{
 'supports':'Gen 13:15 and 17:8 include Abraham personally plus offspring. Acts 7:5 expressly denies inheritance of even a footstep while affirming promise. Heb 11:13,39–40 expressly links death, incomplete receipt and coordinated perfection. Gal 3:16 identifies Christ; Gal 3:29 names those of Christ as Abraham’s seed/heirs.',
 'adverse':'Josh 21:43–45 explicitly reports Israel receiving the promised land and YHWH’s good word all coming to pass; do not deny the historical grant. Abraham bought burial land (Gen 23), and Joshua 24:32 names Joseph’s inherited burial field.',
 'resolution':'Distinguish individual/collective reception, grant vs purchase vs possession, bounded historical fulfillment vs personal promise receipt. Gal 3:16 is explicit reception but Gen 13:16 and 22:17 attest collective usage; Gal 3:29 itself uses collective singular seed. This supports testing resurrection/inheritance synthesis without asserting all fulfillment is postponed or all accomplished.'},
 'judah_and_david':{
 'supports':'Gen 49:8–10 and 1 Chr 5:1–2 distinguish Judah’s ruler line from Joseph’s birthright. 2 Sam 7:12–16 adds offspring, kingdom/throne and enduring house; Acts 2:29–30 distinguishes David’s death and burial from sworn offspring on throne. Rev 5:5 explicitly names Lion of Judah and Root of David.',
 'adverse':'Swete uses ruler/leader and “things reserved for him” plus expectation of nations, not a direct identification of the written Shiloh form. Later trajectory does not determine the exact Hebrew clause.',
 'resolution':'Direct textual linkage to Davidic kingship and later Christ reception is stronger than any unique philological reconstruction of Shiloh. Keep Shiloh/rightful recipient/tribute/location readings in variant queue; do not force English harmonization.'},
 'exodus_attention':{
 'supports':'Joseph says God will surely attend to you and requests his bones taken up; Exod 13:19 repeats emphatic paqad and oath; Josh 24:32 narrates burial at Shechem.',
 'adverse':'The burial plot is Jacob’s purchase, not Abraham’s Machpelah acquisition; narrative fulfillment of bone transport is not proof that Joseph has received final personal inheritance.',
 'resolution':'Distinct future promise, oath and later reported performance; preserve continuity in word choice and chronology.'},
 'edition_conflicts':{
 'supports':'Swete Gen 4:8 includes invitation to field absent in WLC main text; Swete 46:27 gives 75 persons and a differently expanded family total, matching Acts 7:14; Swete 47:31 has staff vs Hebrew bed.',
 'adverse':'Acts 7:16 attributes a Shechem tomb purchase to Abraham; Genesis 23 and 50:13 place Abraham’s purchase at Machpelah from Ephron; Genesis 33:19 and Joshua 24:32 name Jacob’s Shechem field purchase from sons of Hamor. Historical/quotation/variant explanations remain hypotheses.',
 'resolution':'Keep WLC and Swete distinct, not silently repair either. No forced alternative text or invented missing historical transaction. Separate variant and historical-reference reviewers needed.'},
}
def generate():
 sw_meta=jcs.read('sources/reconciliation/swete-selection.json')
 assert sha(SW)==sw_meta['projection_sha256']
 groups=[]
 for gid,entries in GROUPS.items():
  witnesses=[]
  for file,ref,phrase in entries:
   text=exact(file,ref)
   assert norm(phrase) in norm(text), (gid,file,ref,phrase,text)
   witnesses.append({'path':file,'source_sha256':sha(file),'reference':ref,'exact_text':text,'diagnostic_substring':phrase})
  groups.append({'id':gid,**ASSESS[gid],'witnesses':witnesses,'status':'bounded_reconciliation_no_release'})
 return {'basis':'OSHB WLC pinned Hebrew, Swete printed Old Greek, Nestle 1904 Greek; digital projections from prior source archives. Same edition copies are not independent manuscripts. No tradition imported as axiom.','groups':groups,'approval':'BLOCKED'}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');o=a.parse_args()
 d=generate();dest='evidence/genesis-reconciliation-witnesses.json'
 if o.write:jcs.write(dest,d)
 else:assert jcs.read(dest)==d
 print('PASS',len(d['groups']),sum(len(g['witnesses']) for g in d['groups']))
