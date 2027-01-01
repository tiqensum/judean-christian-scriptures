"""Checkpoint 069 Leviticus opening offering families, source-bound candidate and model."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT/'sources/leviticus-offerings'
OUT=ROOT/'evidence/leviticus-offerings.json';DRAFT=ROOT/'translation/leviticus-01-03-candidate.md'
REG=SOURCE/'registry.json'
PINS={'OSHB-Leviticus-1-3.xml':'d2233602e7645b74d024fa81c7e207fae3f29a83eb530d87faedd096d2e83e34','Swete-Leviticus-1-3.tsv':'2f8953d3c798de55dc5dc5556665c65bf343ecc49582150b2663004e1fbdf0e9','Nestle1904-Eph5-2-Rom12-1.xml':'c3ead66a11ff85e7eac8cd6f2e02bf0777410e85f9b84643fb739fcfb37521c2'}
EXPECTED=[f'{c}.{v}' for c,n in [(1,17),(2,16),(3,17)] for v in range(1,n+1)]
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(n):
 with (SOURCE/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def load_hebrew():
 h={}
 for v in ET.parse(SOURCE/'OSHB-Leviticus-1-3.xml').getroot().findall('.//{*}verse'):
  ref=v.attrib['osisID'].removeprefix('Lev.')
  tokens=[];pieces=[]
  for w in v:
   k=w.tag.rsplit('}',1)[-1]
   if k in ('w','seg'):
    t=''.join(w.itertext());tokens.append({'kind':k,'text':t,**w.attrib});pieces.append(t.replace('/','') if k=='w' else t)
  txt=' '.join(pieces).replace(' ־ ','־').replace(' ׃','׃')
  h[ref]={'native_reference':ref,'text':txt,'sha256':sha(txt.encode()),'tokens':tokens}
 assert list(h)==EXPECTED
 return h
CONTROLS="""1.1|tent_speech|מאהל מועד|ἐκ τῆς σκηνῆς τοῦ μαρτυρίου
1.2|bringing_near|יקריב מכם קרבן|προσαγάγῃ δῶρα
1.3|unblemished_male|זכר תמים|ἄρσεν ἄμωμον
1.3|acceptance|לרצנו|δεκτὸν αὐτῷ
1.4|hand|וסמך ידו על ראש העלה|ἐπιθήσει τὴν χεῖρα
1.4|atonement|ונרצה לו לכפר עליו|δεκτὸν αὐτῷ ἐξιλάσασθαι περὶ αὐτοῦ
1.5|blood_around|וזרקו את הדם על המזבח סביב|προσχεοῦσιν τὸ αἷμα
1.6|skin_cut|והפשיט את העלה|ἐκδείραντες τὸ ὁλοκαύτωμα
1.7|fire_wood|וערכו עצים על האש|ἐπιστοιβάσουσιν ξύλα
1.8|suet|ואת הפדר|τὸ στέαρ
1.9|wash|וקרבו וכרעיו ירחץ במים|τοὺς πόδας πλυνοῦσιν ὕδατι
1.9|all|והקטיר הכהן את הכל|τὰ πάντα
1.9|aroma|ריח ניחוח ליהוה|ὀσμὴ εὐωδίας
1.10|flock_male|לעלה זכר תמים|ἄρσεν ἄμωμον
1.11|north|ירך המזבח צפנה|πρὸς βορρᾶν
1.13|all_prepared|והקריב הכהן את הכל|προσοίσει ὁ ἱερεὺς τὰ πάντα
1.14|birds|מן התרים או מן בני היונה|τῶν τρυγόνων ἢ ἀπὸ τῶν περιστερῶν
1.15|wall_base_variant|על קיר המזבח|πρὸς τὴν βάσιν
1.16|crop_feathers_variant|מראתו בנצתה|πρόλοβον σὺν τοῖς πτεροῖς
1.17|not_divided|לא יבדיל|οὐ διελεῖ
2.1|person|ונפש כי תקריב|ψυχὴ προσφέρῃ
2.1|grain|קרבן מנחה|δῶρον θυσίαν
2.1|oil_incense|שמן ונתן עליה לבנה|ἔλαιον
2.2|memorial|אזכרתה המזבחה|μνημόσυνον αὐτῆς
2.3|remainder|והנותרת מן המנחה לאהרן ולבניו|τὸ λοιπὸν ἀπὸ τῆς θυσίας
2.3|most_holy|קדש קדשים|ἅγιον τῶν ἁγίων
2.4|oven|מאפה תנור|πεπεμμένην ἐκ λιβάνου
2.5|griddle|על המחבת|ἀπὸ τηγάνου
2.6|pieces|פתות אתה פתים|διαθρύψεις αὐτὰ κλάσματα
2.7|pan|מנחת מרחשת|ἀπὸ ἐσχάρας
2.9|memorial_portion|מן המנחה את אזכרתה|τὸ μνημόσυνον
2.10|remaining|והנותרת מן המנחה|τὸ δὲ καταλειφθὲν
2.11|unleavened|לא תעשה חמץ|οὐ ποιήσετε ζυμωτόν
2.11|leaven_honey|כל שאר וכל דבש|πᾶσαν γὰρ ζύμην καὶ πᾶν μέλι
2.12|first_produce|קרבן ראשית|δῶρον ἀπαρχῆς
2.12|not_altar_aroma|ואל המזבח לא יעלו לריח ניחח|οὐκ ἀναβιβασθήσεται
2.13|salt_covenant|מלח ברית אלהיך|ἅλα διαθήκης Κυρίου
2.13|all_offerings_salt|על כל קרבנך תקריב מלח|ἐπὶ παντὸς δώρου
2.14|new_grain|אביב קלוי באש|νέα πεφρυγμένα
2.16|memorial_firstfruits|אזכרתה מגרשה ומשמנה|μνημόσυνον
3.1|well_being|זבח שלמים|θυσίαν σωτηρίου
3.1|both_sexes|אם זכר אם נקבה תמים|ἄρσεν ἐάν τε θῆλυ
3.2|hand_hands_variant|וסמך ידו|ἐπιθήσει τὰς χεῖρας
3.2|blood_around|הדם על המזבח סביב|τὸ αἷμα ἐπὶ τὸ θυσιαστήριον
3.3|fat|החלב המכסה את הקרב|τὸ στέαρ τὸ κατακαλύπτον
3.4|kidneys|שתי הכלית|δύο νεφρούς
3.4|liver|היתרת על הכבד|λοβὸν
3.5|upon_ascending|על העלה|ἐπὶ τὰ ὁλοκαυτώματα
3.6|flock_both|זכר או נקבה תמים|ἄρσεν ἢ θῆλυ
3.7|lamb|אם כשב|ἐὰν ἄρνα
3.9|fat_tail|האליה תמימה|ὀσφὺν ἄμωμον
3.11|food_variant|לחם אשה ליהוה|ὀσμὴ εὐωδίας
3.12|goat|ואם עז|ἀπὸ τῶν αἰγῶν
3.13|goat_blood|דמו על המזבח סביב|τὸ αἷμα ἐπὶ τὸ θυσιαστήριον κύκλῳ
3.15|goat_kidneys|שתי הכלית|ἀμφοτέρους τοὺς νεφρούς
3.16|all_fat|כל חלב ליהוה|πᾶν τὸ στέαρ τῷ κυρίῳ
3.17|enduring_scope|חקת עולם לדרתיכם בכל מושבתיכם|νόμιμον εἰς τὸν αἰῶνα
3.17|no_fat_blood|כל חלב וכל דם לא תאכלו|πᾶν στέαρ καὶ πᾶν αἷμα"""
FORMAL="""ascending_herd|Lev.1.3
ascending_flock|Lev.1.10
ascending_bird|Lev.1.14
grain_not_animal|Lev.2.1
grain_eligible|Lev.2.1
well_being_herd|Lev.3.1
well_being_flock|Lev.3.6
well_being_bird_not_listed|Lev.3.1 Lev.3.6 Lev.3.12
grain_not_ascending|Lev.1.3 Lev.1.10 Lev.1.14
male_ascending_eligible|Lev.1.3
female_ascending_rejected|Lev.1.3 Lev.1.10
female_well_being_eligible|Lev.3.1
male_well_being_eligible|Lev.3.6
blemished_not_eligible|Lev.1.3 Lev.1.10 Lev.3.1 Lev.3.6
eligibility_requires_unblemished|Lev.1.3 Lev.1.10 Lev.3.1 Lev.3.6
not_all_kinds_same_material|Lev.1.14 Lev.2.1
herd_blood_around|Lev.1.5
flock_blood_around|Lev.1.11
bird_blood_wall|Lev.1.15
grain_blood_not_specified|Lev.2.1 Lev.2.2 Lev.2.9 Lev.2.16
bird_route_distinct|Lev.1.5 Lev.1.15
salted_unleavened_without_honey|Lev.2.11 Lev.2.13
grain_without_salt_rejected|Lev.2.13
grain_leaven_rejected|Lev.2.11
grain_honey_rejected|Lev.2.11
altar_eligibility_requires_salt|Lev.2.13
first_produce_brought|Lev.2.12
first_produce_not_altar_aroma|Lev.2.12
bringing_not_sufficient_for_altar_aroma|Lev.2.11 Lev.2.12
ascending_all_prepared|Lev.1.9 Lev.1.13
grain_memorial_portion|Lev.2.2 Lev.2.9
well_being_specified_fat|Lev.3.3 Lev.3.4 Lev.3.9 Lev.3.10 Lev.3.14 Lev.3.15
all_and_memorial_distinct|Lev.1.9 Lev.2.2 Lev.2.3
memorial_and_fat_distinct|Lev.2.2 Lev.3.3
grain_remainder_for_aaron_sons|Lev.2.3 Lev.2.10
lamb_tail_named|Lev.3.7 Lev.3.9
goat_tail_not_named|Lev.3.12 Lev.3.14 Lev.3.15
herd_tail_not_named|Lev.3.1 Lev.3.3 Lev.3.4
blood_not_fat_allocation|Lev.3.3 Lev.3.4 Lev.3.17
calling_compatible_with_entry_denial|Exod.40.35 Lev.1.1
named_atonement_ascending|Lev.1.4
grain_pleasing_aroma_without_named_blood|Lev.2.2
aroma_not_sufficient_for_explicit_atonement|Lev.1.4 Lev.2.2"""
def registry():
 return {'checkpoint':'069','sources':[{'path':str((SOURCE/n).relative_to(ROOT)),'sha256':h,'provenance':p,'license':lic} for (n,h),(p,lic) in zip(PINS.items(),[('https://github.com/openscriptures/morphhb/blob/master/wlc/Lev.xml; parent Git blob 71dca6003694912dd283b5d4f7e98d0790a123f6; exact chapter elements under selection wrapper','Hebrew text public domain; OSHB markup CC BY 4.0; attribution Daniel Owens and David Troidl.'),('https://biblehub.com/sepd/leviticus/1.htm ; /2.htm ; /3.htm; Swete 1909 fourth edition, 1925 reprint; Eliran Wong NES-Swete-1930, BibleHub adjusted versification; only verse body extracted','Swete underlying public-domain edition; online digital transcription attributed to Eliran Wong, GPL v3.0 per source notice; keep third-party terms.'),('biblicalhumanities/Nestle1904 xml/10-ephesians.xml Git blob f825a3df4080ec3f3126efb186dc5ce0d61d9173 and xml/06-romans.xml Git blob dc214b6fa689ffeda7376775fa15d7394aab76b5; exact word elements','Nestle 1904 underlying public domain; preserve upstream attribution.')])],'digital_quality':'First1KGreek and Sollupulo/Swete-1909-LXX retain a truncated 1:4. BibleHub/Wong has a complete 1:4 and 2:1; use its consistent 50-verse displayed sequence; do not classify transcription loss as an ancient variant. Greek 2:4 ek libanou still open pending printed edition collation.'}
def generate(base=ROOT):
 for n,h in PINS.items():assert sha((SOURCE/n).read_bytes())==h,n
 hb=load_hebrew();gr={r['chapter']+'.'+r['verse']:r['text'] for r in rows('Swete-Leviticus-1-3.tsv')};assert list(gr)==EXPECTED
 ds=rows('decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[]
 for r in ds:
  x=r['reference'];assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Lev.'+x,'hebrew':hb[x],'swete':{'native_reference':x,'text':gr[x],'sha256':sha(gr[x].encode())},'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})
 controls=[]
 for l in CONTROLS.splitlines():
  x,name,h,g=l.split('|')
  assert norm(h) in norm(hb[x]['text']) and norm(g) in norm(gr[x]),(name,h,g,hb[x]['text'],gr[x])
  controls.append({'reference':'Lev.'+x,'claim':name,'hebrew_anchor':h,'swete_anchor':g,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[x].encode())})
 nt={}
 for w in ET.parse(SOURCE/'Nestle1904-Eph5-2-Rom12-1.xml').getroot():
  a,i=w.attrib['osisId'].split('!');p=nt.setdefault(a,[]);assert int(i)==len(p)+1;p.append(w.text)
 assert list(nt)==['Eph.5.2','Rom.12.1']
 assert norm('ὀσμὴν εὐωδίας') in norm(' '.join(nt['Eph.5.2'])) and norm('θυσίαν ζῶσαν') in norm(' '.join(nt['Rom.12.1']))
 # Exact prior witness reused from prior checkpoints; no new independent text.
 prev=base/'sources/exodus-sanctuary/Nestle1904-Heb9-10-tokens.tsv';assert sha(prev.read_bytes())=='dd7f05eb62e1732482227c3702188d2aa874a2af2699d6700f7d2133d3ce9577'
 with prev.open(newline='') as f:
  for row in csv.DictReader(f,delimiter='\t'):
   if row['reference'] in ('Heb 9:12','Heb 10:1'):nt.setdefault(row['reference'],[]).append(row['text'])
 assert set(nt)=={'Eph.5.2','Rom.12.1','Heb 9:12','Heb 10:1'}
 ex=json.loads((base/'evidence/exodus-completion.json').read_text());ex35=next(r for r in ex['decisions'] if r['reference']=='Exod.40.35')
 mapping=[]
 for l in FORMAL.splitlines():
  name,rs=l.split('|');refs=rs.split()
  witnesses=[{'reference':r,'hebrew_sha256':ex35['hebrew']['sha256'] if r=='Exod.40.35' else hb[r.removeprefix('Lev.')]['sha256'],'swete_sha256':ex35['swete']['sha256'] if r=='Exod.40.35' else sha(gr[r.removeprefix('Lev.')].encode())} for r in refs]
  mapping.append({'theorem':name,'source_references':refs,'witnesses':witnesses,'scope':'Named procedural model or counterexample; not exhaustive requirements outside the stated case.'})
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/ExodusReconciliationOfferingKinds.lean').read_text(),re.M)==[x['theorem'] for x in mapping]
 return {'checkpoint':'069','book':'Leviticus','base_checkpoint':'068','source_registry':'sources/leviticus-offerings/registry.json','source_sha256':{**PINS,'decisions.tsv':sha((SOURCE/'decisions.tsv').read_bytes())},'metrics':{'draft_verses':50,'hebrew_rows':50,'greek_rows':50,'paired_rows':50,'bounded_open':sum(r['status']=='O' for r in decisions),'hebrew_word_elements':sum(t['kind']=='w' for h in hb.values() for t in h['tokens']),'source_controls':len(controls),'formal_theorems':len(mapping),'nt_reception_verses':len(nt)},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':EXPECTED,'note':'Displayed labels correspond; Swete digital edition versification expressly adjusted, not independent ancient labels.'},'source_controls':controls,'formal_mapping':mapping,'reception_witnesses':nt,'reception_edges':[{'source':'Lev.1.9','target':'Eph.5.2','relation':'offering/sacrifice and pleasing aroma, later application to Messiah; not a claim that all offering kinds require blood.'},{'source':'Lev.1.9','target':'Rom.12.1','relation':'living sacrifice; distinct later application.'},{'source':'Lev.1.4','target':'Heb 9:12','relation':'atonement and later redemptive entry; distinct scope.'},{'source':'Lev.1.3','target':'Heb 10:1','relation':'later law/shadow and repeated sacrifices; not inserted into Torah.'}],'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Leviticus 1–3','','Checkpoint 069; Hebrew-primary candidate. ‡ marks bounded-open.',''];last=''
 for r in d['decisions']:
  _,c,v=r['reference'].split('.')
  if last!=c:out.extend(['## Leviticus '+c,'']);last=c
  out.extend(['**'+v+('‡' if r['status']=='O' else '')+'** '+r['candidate'],''])
 return '\n'.join(out)
def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,default=ROOT);p.add_argument('--check',action='store_true');a=p.parse_args();d=generate(a.baseline)
 for f,t in [(OUT,dump(d)),(DRAFT,render(d)),(REG,dump(registry()))]:
  if a.check:assert f.read_text()==t,f
  else:f.write_text(t)
 print(d['metrics'])
if __name__=='__main__':main()
