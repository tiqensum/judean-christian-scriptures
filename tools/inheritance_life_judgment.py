#!/usr/bin/env python3
"""Integrated priority reconciliation. Exact pinned witnesses, explicit premises,
alternative interpretations, finite dependency enumeration; no release approval."""
import argparse, collections, csv, hashlib, itertools, json, pathlib, re, unicodedata
from xml.etree import ElementTree as ET
import jcs
ROOT=jcs.ROOT
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
# Each group distinguishes direct content, a preferred bounded conclusion,
# a live adverse interpretation, and what would change the conclusion.
GROUPS=[
("adam_and_mortality",
 "Gen.2.7 Gen.2.17 Gen.3.19 Gen.3.22 Gen.3.24 Gen.5.5 Gen.35.18 Ps.104.29 Ps.104.30 Ezek.18.4 Eccl.12.7 06.05.12 06.06.23 07.15.22 07.15.45 07.15.53",
 "Adam becomes a living being; eventual dust return and blocked tree access; nephesh can die; God gives/takes ruach; Paul relates sin/death and Adam/Christ, and says mortal puts on immortality.",
 "Intrinsic bodily deathlessness is not the human starting state described by these texts. Life received through Christ and completed incorruptible life are distinct.",
 "An independently surviving conscious psyche/ruach could coexist with bodily mortality; that alternative cannot be eliminated merely by the Genesis nephesh construction or by Paul’s reference to mortal body.",
 "Any claim of intrinsic, permanent personal immortality needs a separate positive source premise. Keep spiritual death, physical death and divine judgment separate; test relationship rather than using a doctrinal synonym."),
("ordinary_death_and_adverse_witnesses",
 "Ps.6.6 Ps.115.17 Ps.146.4 Eccl.9.5 Eccl.9.6 Eccl.9.10 Eccl.12.7 Job.14.12 Job.14.14 1Sam.28.12 1Sam.28.15 1Sam.28.19 03.16.22 03.16.23 03.16.31 27.06.09 27.06.10 01.10.28",
 "Hebrew poetry/wisdom depicts silence, cessation of plans, dead knowing nothing and no work in Sheol; Samuel is named as speaking in narrative; Luke 16 depicts dead speaking; Revelation depicts slain psychai crying; Matt 10:28 contrasts killing body with inability to kill psyche but God can destroy both.",
 "Ordinary death-as-inactivity has strong direct Hebrew support. It is a working explanatory preference, not an approved universal statement about every dead person in every genre.",
 "1 Sam 28 is not merely an unnamed vision: narrative identifies Samuel, and he speaks. Luke 16 and Rev 6 could be representative imagery or real intermediate-state portrayals. Matt 10:28 leaves something beyond human killing; do not change psyche to body or deny distinction.",
 "To conclude universal unconsciousness, justify scope of Hebrew claims and independently resolve narrative/vision speech (exception vs representation vs universal consciousness); to conclude universal conscious survival, explain inactivity texts and destruction of psyche."),
("today_and_presence",
 "03.23.42 03.23.43 03.23.46 04.20.17 11.01.21 11.01.23 08.05.01 08.05.04 08.05.08 08.05.10 03.20.35 03.20.36 03.20.37 03.20.38 21.03.18 21.03.19 21.03.20",
 "Luke 23:43 promises presence in paradise and contains 'today'; Phil 1:23 joins departing and being with Christ; 2 Cor 5 desires further clothing rather than nakedness, describes absent/present and judgment; Luke 20 argues resurrection and living to God; 1 Pet 3 links proclamation to spirits and Noah.",
 "Prefer the ordinary syntactic attachment of today to promised presence as a provisional translation candidate, not a doctrinal verdict. Retain the speech-day attachment as bounded open. Paul describes desired presence but does not separately specify elapsed objective time in Phil 1:23.",
 "An alternative attachment to the speech act has Hebrew/Greek declaration-today precedent. The exact inverted amen-soi-lego formula occurs only here in prior candidate set, so formula frequency is not decisive. Presence texts and spirits proclamation cannot be dismissed because of a preferred mortality theory.",
 "Resolve syntactic attachment independently of intermediate-state model; establish if paradise is the same referent/time as final inheritance or an interim state. Distinguish Luke 20’s resurrection argument from a general consciousness assertion; test 1 Pet 3 proclamation timing separately."),
("resuscitation_and_incorruptible_raising",
 "1Kgs.17.21 1Kgs.17.22 03.08.54 03.08.55 04.11.11 04.11.14 04.11.25 04.11.26 03.20.35 03.20.36 07.15.42 07.15.44 07.15.52 07.15.53",
 "Child’s nephesh returns and he lives; girl’s pneuma returns and she rises and eats in context; Lazarus is called asleep and dead; Jesus speaks of resurrection/life; age/resurrection recipients in Luke 20 cannot die; Paul calls raised body incorruptible and mortal clothed in immortality.",
 "Restored life and final deathlessness are distinct predicates. Do not make every raising or revival a receipt of immortality; Paul’s resurrection-of-incorruption account still requires its own precise scope.",
 "John 11:26 says living/believing never dies, and Luke 20:36 says resurrected age recipients cannot die. Reading all resurrections as merely mortal revival conflicts with these qualified claims.",
 "Demonstrate recipient, event and body-state identity before transferring the deathless predicate to another raising. Text need not narrate subsequent death to establish absence of an explicit grant of incorruption in a resuscitation report."),
("abraham_personal_and_collective_receipt",
 "Gen.12.7 Gen.13.15 Gen.15.7 Gen.15.8 Gen.17.8 Gen.23.4 Gen.23.20 Gen.25.8 Gen.28.13 Josh.21.43 Josh.21.45 05.07.05 19.11.08 19.11.09 19.11.13 19.11.17 19.11.19 19.11.39 19.11.40 06.04.13 06.04.17 06.04.19 06.04.21",
 "Genesis names Abraham and descendants, sojourn, purchased burial plot and death. Joshua affirms Israel received all the sworn land and the good word came to pass. Stephen denies an inheritance even a footstep to Abraham while affirming a promise to him/seed. Hebrews names coheirs, death without promise receipt, common perfection, and God able to raise. Romans 4 connects promise, faith, and divine life-giving ability.",
 "Historical national inheritance and personal full receipt cannot be identified merely by sharing the land term. A future personal embodied receipt after death conditionally requires resurrection. Four independent bridges are tested in both proof systems.",
 "Joshua’s fulfillment is real and not nullified. Hebrews 11 also speaks of a better heavenly homeland/city, not simply a postponed duplicate of the ancient border grant. Acts 7:5 should not erase purchased burial property; different modes of acquisition.",
 "Reopen if personally addressed promise is shown to be exhausted representatively or earlier, if promised receipt is not embodied, or if fulfillment is limited to a different subject. Separate land/work of seed, personal continuity and ultimate object from entitlement."),
("christ_and_heirship",
 "Gen.21.12 Gen.21.13 Gen.22.17 Gen.22.18 06.04.16 06.04.17 09.03.16 09.03.26 09.03.28 09.03.29 04.05.24 04.05.28 04.05.29 07.15.23 07.15.51 07.15.52",
 "Ishmael is biological seed while named line through Isaac; nations blessed in seed. Galatians names Christ as seed and those belonging to him as seed/heirs; faith/sonship and unity contextual. John 5 present eternal life precedes separate coming hour and resurrection; Paul names Christ’s own at coming and living changed.",
 "Legal/relational heirship and present eternal-life status are distinct from physical delivery or bodily incorruption. The personal/collective recipient relation does not follow from noun singularity alone.",
 "Present-tense 'has eternal life' and 'has passed from death to life' are genuine ascriptions, not merely future tense. Conversely resurrection and transformation are explicit future actions. Preserve both, not choosing a paraphrase which erases one.",
 "Test whether any passage makes heirship or present life an unconditional final verdict; do not assume that inheritance is earned from works or that a future inheritance excludes present covenant status."),
("davidic_successor_and_david",
 "Gen.49.10 2Sam.7.12 2Sam.7.13 2Sam.7.14 2Sam.7.16 1Kgs.8.20 1Kgs.8.56 03.01.32 03.01.33 05.02.29 05.02.30 05.02.31 05.02.32 05.02.34 05.13.34 05.13.36 05.13.37 27.05.05",
 "Judah ruler theme, descendant established after David lies with fathers, throne/house endurance; Solomon claims historical accession and promised rest; Luke names Davidic throne and Christ’s unending reign; Acts differentiates David dead/buried/not ascended and Jesus raised without decay; Rev 5 names Judah lion/David root.",
 "Davidic dynastic continuation, Christ’s resurrection/rule, and David’s own bodily participation are distinct. The promise to a descendant is not identical to personal grant of Canaan to Abraham. David’s personal future participation would require separate heir/receipt premise.",
 "Solomon's accession and Israel’s rest are historical fulfillment, not textual defects. Acts 2 denies David ascended, but does not directly settle every theory of his intermediate consciousness. Later identification does not settle Shiloh wording.",
 "Do not derive David’s individual resurrection solely from dynastic promise. Test separate inclusion in a resurrection/heir population and distinguish already-realized accession from future throne fulfillment."),
("judgment_scope",
 "Dan.12.2 04.05.24 04.05.28 04.05.29 05.24.15 08.05.10 03.20.35 03.20.36 07.15.22 07.15.23 27.20.04 27.20.05 27.20.06 27.20.12 27.20.13 27.20.15",
 "Daniel many sleepers awake to two outcomes; John all in tombs emerge to life/judgment; Acts names just and unjust; 2 Cor all of us must appear before Christ’s tribunal; Luke identifies counted-worthy age recipients; 1 Cor names those of Christ at coming; Rev depicts first resurrection, rest and later judgment.",
 "Raising is not one verdict. Population domains differ in wording; John’s universal quantifier governs all in tombs. To extend scope to all dead or restrict to those knowledgeable/accountable requires explicit domain argument.",
 "A responsible-only model cannot silently omit John’s 'all in tombs'; a universal resurrection model must explain 'many', 'those of Christ' and 'rest of dead' without flattening events. Neither scope is proved just by the presence of two outcomes.",
 "Prove domain coverage or restriction from source, and whether events in these passages are identical or distinct. Keep criterion of responsibility and universal-scope hypothesis independently testable."),
("raising_judgment_transformation_order",
 "07.15.20 07.15.23 07.15.24 07.15.25 07.15.26 07.15.42 07.15.44 07.15.51 07.15.52 07.15.53 08.05.10 13.04.15 13.04.16 13.04.17 04.05.29 27.20.04 27.20.05 27.20.06 27.20.12 27.20.14",
 "Christ firstfruits, then his own at coming, then end; death last enemy abolished; believers’ dead are raised incorruptible and living changed; dead in Christ rise first in 1 Thess relative to gathering, and judgment before Christ as independent ascription.",
 "Literal shared-event reading of 1 Cor 15:52 is incompatible with a claim that those same dead are raised mortal at that very event. An initial rising and a resurrection-completion phase may be modeled distinctly, but their identification/nonidentity is an interpretive bridge. No universal chronological interval between raising, verdict and change is supplied.",
 "A staged resurrection-judgment-before-immortality theory must explicitly account for 'raised incorruptible', not reduce it to 'then later made incorruptible'. Conversely two judgment outcomes and tribunal language cannot be erased to accommodate immediate transformation of every raised person.",
 "Test distinct event granularity, recipient scope and if 'judgment' means adverse sentence or judicial appearance. Retain ordering Christ→his own→end from 1 Cor 15; Revelation sequence and exact global synchronization stay hypotheses."),
("final_judgment_duration_and_subject",
 "Isa.66.24 Isa.25.8 Dan.12.2 01.25.46 02.09.48 14.01.09 27.14.10 27.14.11 27.19.03 27.20.10 27.20.12 27.20.14 27.20.15 27.21.04 27.21.08",
 "Isaiah depicts corpses, unquenched fire/undying worm and death swallowed; Daniel enduring contempt; Matthew enduring punishment/life; 2 Thess enduring destruction; Rev 14 torment and no rest for worshipers, Rev 20:10 torment day/night for named trio, Rev 20:14–15 death/Hades and unlisted thrown into fire called second death, Rev 21:8 second death.",
 "Enduring adverse result and endless conscious punitive process are separate hypotheses. Preserve same adjective in Matt 25:46 and actual process ascriptions in Rev 14 and 20; retain second-death language. Neither all human endless torment nor universal extinction is established from duration adjective alone.",
 "Rev 14:11's no-rest wording attaches to worshipers, not merely smoke; Rev 20:10 explicitly says ongoing torment. A result-only model must account for those predicates and literary referents. Eternal-torment model must account for enduring destruction, death and corpse imagery.",
 "Establish subjects, genre, extent, duration and identity of fire/judgment contexts before universalizing. Keep final life and adverse outcome distinct; do not use an untested universal reading to fix translations."),
("inheritance_place_and_completion",
 "Gen.13.15 Gen.17.8 Gen.23.4 06.04.13 19.11.09 19.11.10 19.11.13 19.11.16 01.05.05 01.19.28 27.21.01 27.21.02 27.21.03 27.21.04 27.22.05",
 "Canaan and sojourn, promised land and city; Romans says heir of world; Hebrews better heavenly homeland/city; Matthew meek inherit earth and followers associated with throne/regeneration; Revelation new city descends from heaven and God dwells with humans, death no more.",
 "Distinguish heavenly origin or character, destination, land grant, renewed world and completed divine presence. Inheritance as final embodied participation coheres with these links but exact geography and event correlations remain scoped.",
 "Hebrews 11:16 explicitly says heavenly; do not redefine it as earthly without argument. Revelation city comes down from heaven, not equivalent to an assertion every recipient permanently dwells away from earth.",
 "Test cross-witness equivalence of city/homeland/restored earth and exact spatial/temporal scope; preserve both earth and heavenly terminology."),
("faith_works_and_verdict",
 "06.02.06 06.02.07 06.02.08 06.04.13 06.04.16 06.06.23 09.03.26 09.03.29 04.05.24 04.05.29 08.05.10 27.20.12 27.20.15",
 "Promise by faith/righteousness and grace; gift eternal life contrasts wages death; John links hearing/believing and future life/judgment to conduct; Romans describes render according to deeds and seeking incorruptibility; 2 Cor tribunal and Rev books according to deeds/book of life.",
 "Entitlement basis, response, evidence of conduct, adjudication and realized life are different relations. Do not replace according-to-works verdict with merit-earned entitlement, nor erase works as evidentiary/judgment criterion.",
 "Faith/grace formulations and explicit deed criteria both hold textual weight. A guaranteed-final-approval or performance-only model needs additional premises; John 5:24 no judgment and 5:29 resurrection of judgment require semantic/scope work.",
 "Separate adverse verdict from judicial appearing, test faith/perseverance and response under each framework without importing an unconditional assurance or merit axiom.")
]
# Explicit discriminating substrings (accentless comparison only; original source text preserved).
PROBES={
 "Gen.2.7":"לנפש חיה","Gen.3.19":"ואל עפר תשוב","Gen.13.15":"לך אתננה ולזרעך","Gen.17.8":"ונתתי לך ולזרעך",
 "Josh.21.43":"וירשוה וישבו בה","Josh.21.45":"הכל בא","2Sam.7.12":"והקימתי את זרעך אחריך",
 "Eccl.9.5":"והמתים אינם יודעים מאומה","Eccl.12.7":"והרוח תשוב אל האלהים","Dan.12.2":"ורבים מישני אדמת עפר יקיצו",
 "Ezek.18.4":"הנפש החטאת היא תמות","Isa.66.24":"בפגרי האנשים","1Sam.28.15":"ויאמר שמואל",
 "05.07.05":"οὐδὲ βῆμα ποδός","19.11.13":"μὴ κομισάμενοι τὰς ἐπαγγελίας","19.11.39":"οὐκ ἐκομίσαντο τὴν ἐπαγγελίαν","19.11.40":"μὴ χωρὶς ἡμῶν τελειωθῶσιν",
 "19.11.16":"κρείττονος ὀρέγονται","06.04.17":"ζωοποιοῦντος τοὺς νεκροὺς","06.04.21":"δυνατός ἐστιν καὶ ποιῆσαι",
 "04.05.24":"ἔχει ζωὴν αἰώνιον","04.05.28":"πάντες οἱ ἐν τοῖς μνημείοις","04.05.29":"ἀνάστασιν κρίσεως",
 "07.15.23":"ἔπειτα οἱ τοῦ Χριστοῦ","07.15.26":"ἔσχατος ἐχθρὸς","07.15.42":"ἐγείρεται ἐν ἀφθαρσίᾳ",
 "07.15.52":"οἱ νεκροὶ ἐγερθήσονται ἄφθαρτοι","07.15.53":"ἐνδύσασθαι ἀθανασίαν","08.05.10":"πάντας ἡμᾶς",
 "05.24.15":"δικαίων τε καὶ ἀδίκων","03.20.36":"οὐδὲ γὰρ ἀποθανεῖν ἔτι δύνανται","03.20.38":"πάντες γὰρ αὐτῷ ζῶσιν",
 "09.03.16":"ὅς ἐστιν Χριστός","09.03.29":"κατ’ ἐπαγγελίαν κληρονόμοι","05.02.34":"οὐ γὰρ Δαυεὶδ ἀνέβη",
 "03.23.43":"Ἀμήν σοι λέγω, σήμερον","11.01.23":"ἀναλῦσαι καὶ σὺν Χριστῷ εἶναι",
 "01.10.28":"ψυχὴν καὶ σῶμα ἀπολέσαι","27.14.11":"οὐκ ἔχουσιν ἀνάπαυσιν","27.20.10":"βασανισθήσονται ἡμέρας καὶ νυκτὸς",
 "27.20.14":"ὁ θάνατος ὁ δεύτερός","01.25.46":"κόλασιν αἰώνιον","14.01.09":"ὄλεθρον αἰώνιον","27.21.02":"καταβαίνουσαν ἐκ τοῦ οὐρανοῦ",
}
def load_witnesses():
 out={};corpus=jcs.corpus();gpath=jcs.verify_source()['local_path'];gsha=sha(gpath)
 for ref,v in corpus.items():
  out[ref]={'reference':ref,'source_path':gpath,'source_sha256':gsha,'edition':'WLC/OSHB','text':' '.join(t['display'] for t in v['tokens']),'token_ids':[t['id'] for t in v['tokens']]}
 for name in ('anthropology','promises'):
  reg=jcs.read(f'sources/{name}/registry.json')
  for path,digest in reg['local_sha256'].items():assert sha(path)==digest,(path,digest)
  path=f'sources/{name}/hebrew-selected.xml';digest=sha(path)
  for v in ET.parse(ROOT/path).findall('.//o:verse',jcs.NS):
   ref=v.attrib['osisID'];ts=v.findall('o:w',jcs.NS)
   row={'reference':ref,'source_path':path,'source_sha256':digest,'edition':'WLC/OSHB selected','text':' '.join((w.text or '').replace('/','') for w in ts),'token_ids':[w.get('id') for w in ts]}
   if ref in out:assert row['text']==out[ref]['text'],ref
   else:out[ref]=row
  path=f'sources/{name}/greek-selected.txt';digest=sha(path)
  for line in (ROOT/path).read_text(encoding='utf-8').splitlines():
   ref,text=line.split(' ',1);assert re.fullmatch(r'\d\d\.\d\d\.\d\d',ref)
   row={'reference':ref,'source_path':path,'source_sha256':digest,'edition':'Nestle 1904 verse format','text':text,'text_sha256':jcs.digest(text)}
   if ref in out:assert row['text']==out[ref]['text'],ref
   else:out[ref]=row
 return out
def finite():
 # Independent transparent boolean implementation, cross-checked with proof modules.
 names=('personal_due','future_fulfillment','embodied_receipt','revival_for_life')
 ts=('personal_receipt','bodily_alive_at_receipt','raised_after_death','collective_receipt','interval_conscious')
 rows=[];trials=list(itertools.product((False,True),repeat=5))
 for b in itertools.product((False,True),repeat=4):
  d,f,e,r=b
  def allowed(t):
   p,a,q,c,i=t
   return (not(d and f) or p) and (not e or not p or a) and (not r or not a or q)
  vs=[t for t in trials if allowed(t)];assert vs
  raised=all(t[2] for t in vs);assert raised==all(b)
  counter=next((dict(zip(ts,t)) for t in vs if not t[2]),None)
  assert (counter is None)==raised
  rows.append({'bridges':dict(zip(names,b)),'viable':len(vs),'forces_raising':raised,'no_raising_countermodel':counter})
 full=rows[-1];assert full['viable']==4
 assert set(rows[-1]['bridges'].values())=={True}
 return {'anchor':'Stipulated subject dead before future receipt; no earlier complete personal receipt. These 512 trials test only the four named dependency conditions.','bridge_sets':16,'trial_states':32,'evaluation_count':512,'forcing_sets':sum(r['forces_raising'] for r in rows),'all_consistent':True,'rows':rows,'full_bridge_countermodels':{'conscious_interval_false':dict(zip(ts,(True,True,True,True,False))),'conscious_interval_true':dict(zip(ts,(True,True,True,True,True)))},'interpretation':'The model forces resurrection exactly with all four bridges. It does not force intermediate consciousness or unconsciousness; collective receipt varies freely.'}
def today_probe():
 data=jcs.read('evidence/anthropology-study-receipt.json')['today_probe']
 assert data['gospel_lexical_candidates']==77 and data['amen_and_say_and_today']==['02.14.30','03.23.43']
 with (ROOT/'sources/anthropology/gospels-amen-say.tsv').open(encoding='utf-8') as f:rows=list(csv.DictReader(f,delimiter='\t'))
 both=[r for r in rows if 'σημερον' in norm(r['text'])];assert [r['ref'] for r in both]==data['amen_and_say_and_today']
 with (ROOT/'sources/anthropology/swete-deut-today.tsv').open(encoding='utf-8') as f:deut=list(csv.DictReader(f,delimiter='\t'))
 assert len(deut)==4
 return {'prior_probe':data,'gospel_rows':both,'deuteronomy_rows':deut,'gospel_source_sha256':sha('sources/anthropology/gospels-amen-say.tsv'),'deuteronomy_source_sha256':sha('sources/anthropology/swete-deut-today.tsv'),'preference':'Today modifies promised presence, provisionally: immediate clause and predictive Mark 14:30 control. Exact recipient-first construction unique and declaration-today controls exist; keep alternate. The edition punctuation is editorial and must not serve as original text.'}
def generate():
 witnesses=load_witnesses();used=set();groups=[]
 for name,refs,observation,preferred,adverse,reopen in GROUPS:
  refs=refs.split();assert len(refs)==len(set(refs)),name
  rows=[]
  for ref in refs:
   row=dict(witnesses[ref]);used.add(ref)
   if ref in PROBES:
    phrase=PROBES[ref];assert norm(phrase) in norm(row['text']),(ref,phrase,row['text'])
    row['diagnostic_substring']=phrase
   rows.append(row)
  groups.append({'id':name,'witnesses':rows,'direct_observation':observation,'preferred_bounded_resolution':preferred,'adverse_evidence_and_alternative':adverse,'reopening_test':reopen,'release':'BLOCKED'})
 assert set(PROBES)<=used
 old=jcs.read('evidence/genesis-reconciliation.json')
 assert old['release_status']=='BLOCKED' and old['human_approved']==0
 assert len(jcs.validate(jcs.corpus()))==1533
 return {'scope':'Selected corpus priority reconciliation: death, resurrection, judgment, and inheritance. Pinned local witness projections; no new manuscript collation, no independent scholarly review. All prior Genesis candidates and reconciliation overlay unchanged.','source_genesis_sha256':jcs.verify_source()['sha256'],'base_reconciliation_sha256':sha('evidence/genesis-reconciliation.json'),'groups':groups,'metrics':{'groups':len(groups),'distinct_references':len(used),'witness_uses':sum(len(g['witnesses']) for g in groups),'diagnostic_phrases':len(PROBES)},'dependency_test':finite(),'today_attachment':today_probe(),'translation_release':'BLOCKED'}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');o=a.parse_args();d=generate();dest='evidence/inheritance-life-judgment.json'
 if o.write:jcs.write(dest,d)
 else:assert jcs.read(dest)==d
 print('PASS',d['metrics'],d['dependency_test']['evaluation_count'],'only',d['dependency_test']['forcing_sets'],'forcing bridge sets')
