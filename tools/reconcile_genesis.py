#!/usr/bin/env python3
"""Source-bound reconciliation overlay, never a replacement of the immutable draft.
Classifications are explicit hypotheses, not implied by lexical codes. No fallback.
"""
import argparse, collections, hashlib, json, pathlib, sys
import jcs, genesis_review_queue
from xml.etree import ElementTree as ET

# Every tagged hit is covered by an explicitly assigned contextual class.
# A class may select a lexical sense while a larger interpretation remains open.
CLASSES = {
"nephesh": [
 ("living_creature", "1.20 1.21 1.24 2.7 2.19 9.10 9.12 9.15 9.16", "living being; animal and human share the expression, not necessarily all properties"),
 ("life_present", "1.30", "life in the creature; construction differs from the predicate in 2:7"),
 ("blood_life", "9.4 9.5", "life/blood and accountability; not an assertion of separable substance"),
 ("person_count", "12.5 14.21 17.14 36.6 46.15 46.18 46.22 46.25 46.26 46.27", "persons, counted or legally accountable"),
 ("life_at_risk", "12.13 19.17 19.19 19.20 32.31 37.21", "life preserved or endangered"),
 ("wish", "23.8", "wish or willingness in a request"),
 ("self_agency", "27.4 27.19 27.25 27.31 49.6", "personal agency or self; first-person English may carry the sense"),
 ("attachment", "34.3 34.8 44.30", "attachment of living persons; referents determined from discourse"),
 ("dying_life", "35.18", "life going out as Rachel dies; destination and postmortem state unasserted"),
 ("felt_distress", "42.21", "distress experienced by the person; compare repeated distress in same verse"),
],
"ruach": [
 ("divine_water_movement", "1.2", "divine association and hovering; wind/breath/spirit and construct reading remain open"),
 ("wind_circumstance", "3.8", "wind/time-of-day circumstance; exact idiom open"),
 ("divine_possessive_mortality", "6.3", "divine possessive, flesh and mortality; disputed verb and 120 years scope"),
 ("creature_life_breath", "6.17 7.15", "breath of life shared by living flesh"),
 ("compound_life_breath", "7.22", "neshamah + ruach + life, nostrils and actual death; preserve distinct terms"),
 ("instrumental_wind", "8.1", "God causes wind to pass; waters diminish"),
 ("living_disposition", "26.35 41.8 45.27", "living person's bitterness, disturbance or recovery; no bodily resurrection in 45:27"),
 ("reported_divine_endowment", "41.38", "Pharaoh's attribution within speech, not an ontological identification"),
],
"basar":[
 ("body_tissue","2.21 40.19","physical tissue/flesh"),
 ("kin_bodily_origin","2.23 29.14 37.27","bodily origin or kinship"),
 ("marital_union","2.24","one flesh in marriage; not identity of persons"),
 ("mortality","6.3","flesh in divine speech about human mortality"),
 ("corruption_scope","6.12 6.13","corruption/violence and judgment; ethical scope not mechanically equal to animal covenant"),
 ("flood_creature_scope","6.17 6.19 7.15 7.16 7.21 8.17 9.11 9.15 9.16 9.17","shared flesh of creatures; exact scope governed locally"),
 ("meat_blood","9.4","flesh as food with life/blood restriction"),
 ("covenant_sign_body","17.11 17.13 17.14 17.23 17.24 17.25","circumcision in bodily flesh, not a metaphysical contrast"),
 ("animal_condition","41.2 41.3 41.4 41.18 41.19","animal flesh/body condition in Pharaoh dream and report"),
],
"muth":[
 ("warning_or_denial","2.17 3.3 3.4","prohibition or quoted denial, not independently reported temporal event"),
 ("actual_death","5.5 5.8 5.11 5.14 5.17 5.20 5.27 5.31 7.22 9.29 11.28 11.32 23.2 25.8 25.17 35.8 35.18 35.19 35.29 36.33 36.34 36.35 36.36 36.37 36.38 36.39 38.12 46.12 48.7 50.15 50.26","narrated death or later reference to actual death"),
 ("dead_burial","23.3 23.4 23.6 23.8 23.11 23.13 23.15","dead person in purchase/burial discourse"),
 ("judicial_killing","18.25 26.11 44.9","judicial/rhetorical killing or conditional death penalty; not observed death"),
 ("threat_or_condition","19.19 20.3 20.7 26.9 33.13 38.11 42.2 42.20 43.8 44.22 44.31 47.15 47.19","threat, fear, projected or conditional mortality; speech not outcome"),
 ("anticipated_death","27.4 45.28 46.30 47.29 48.21 50.5 50.24","expected or approaching death of living speaker/referent"),
 ("rhetorical_distress","25.32 30.1","reported extreme distress or projected death, not narrated death"),
 ("intended_killing","37.18 42.37","plot or proposed sanction, not actual death of target"),
 ("caused_death","38.7 38.10","narrator attributes death to YHWH; causal claim kept as stated"),
 ("reported_death_wrong","42.38 44.20","Joseph reported dead by characters; narrative shows alive in 45:3"),
],
"gava":[
 ("creature_perishing","6.17 7.21","flood destruction; threat in 6:17, narrated event in 7:21"),
 ("expiration","25.8 25.17 35.29 49.33","expiration/death in sequence, not burial timing"),
],
"asaph":[
 ("collect_food","6.21","gather food"),
 ("gathered_to_people","25.8 25.17 35.29 49.29","death formula; relationship to burial and postmortem ontology differentiated"),
 ("collect_flocks","29.3 29.7 29.8","gather flocks"),
 ("collect_people","29.22 34.30 49.1","gather people, socially or against a person"),
 ("remove_reproach","30.23","removal of reproach"),
 ("collect_custody","42.17","bring persons into custody"),
 ("mixed_death_bed","49.33","two tokens have distinct roles; see explicit overrides"),
],
"zera":[
 ("plant_seed","1.11 1.12 1.29 47.19 47.23 47.24","seed for plants or sowing"),
 ("offspring_hostility","3.15","offspring collective; singular grammar does not settle individual referent; same striking root both clauses"),
 ("particular_child","4.25","Seth specifically as offspring in place of Abel"),
 ("animal_offspring","7.3","animal posterity, not exclusively covenant descendants"),
 ("sowing_season","8.22","agricultural cycle paired with harvest"),
 ("noah_descendants","9.9","collective descendants in Noah covenant"),
 ("land_promise","12.7 13.15 15.18 17.8 24.7 26.3 28.4 28.13 35.12 48.4","offspring in land promise; distinguish named addressee, heirs, gift and actual receipt"),
 ("multiplied_descendants","13.16 15.5 16.10 22.17 24.60 26.4 26.24 28.14 32.13 48.19","descendant multitude; includes associated land/blessing/possession clauses at repeated tokens"),
 ("heir_absence","15.3","absence of offspring in household succession dispute"),
 ("sojourning_descendants","15.13","descendants collectively sojourning and afflicted"),
 ("covenant_generations","17.7 17.9 17.10 17.12 17.19","covenant lineage and generation scope; household males can be non-descendants"),
 ("procreation","19.32 19.34","offspring preserved through procreation in quoted plan"),
 ("designated_isaac","21.12","named lineage through Isaac; distinguish Ishmael biological descent in next verse"),
 ("ishmael_descendant","21.13","Ishmael remains Abraham's offspring; promise of nation distinct from designated inheritance"),
 ("nations_blessing","22.18","blessing of nations in/by offspring; voice and referent scope remain hypotheses"),
 ("attributed_lineage","38.8 38.9","offspring raised for deceased brother; distinguish biological and attributed lineage"),
 ("genealogical_descendants","46.6 46.7 48.11","concrete descendants in family migration or encounter"),
],
"olam":[
 ("unending_life_condition","3.22","living forever made conditional on access to tree of life; not inherent immortality"),
 ("disputed_duration","6.3","duration within a disputed statement; no general mathematical duration inferred"),
 ("remote_past","6.4 49.26","of old/ancient; differs from prospective duration"),
 ("covenant_duration","9.12 9.16 17.7 17.13 17.19","enduring covenant/generations; scope distinct from land or life"),
 ("land_duration","13.15 17.8 48.4","durable promised land/holding; don't reduce to a temporary burial plot or assert fulfillment from duration alone"),
 ("divine_title","21.33","everlasting God; personal referent and divine title distinct from general noun duration"),
],
"achuzzah":[
 ("promised_land_holding","17.8 48.4","promised Canaan holding; distinguish present purchase/other land"),
 ("burial_holding","23.4 23.9 23.20 49.30 50.13","specific purchased burial holding; retain legal acquisition and extent"),
 ("edom_holding","36.43","Edomite settlement/holding, not Canaan covenant fulfillment"),
 ("egypt_holding","47.11","holding in Egypt under Pharaoh, not Canaan covenant fulfillment"),
],
"nachalah":[
 ("household_inheritance","31.14","Rachel and Leah's paternal household share/inheritance"),
 ("tribal_inheritance","48.6","offspring labeled by Ephraim/Manasseh's inheritance, not arbitrary biological identity"),
],
"yarash":[
 ("succession","15.3 15.4 21.10","heir succession in household, distinction from descent alone"),
 ("land_inherit","15.7 15.8 28.4","inherit or possess promised land; future/receiving question not actual possession"),
 ("enemy_gate","22.17 24.60","possession of enemy gate, not interchangeable with burial or heir succession"),
 ("impoverishment","45.11","Niphal become impoverished under famine; don't force inherit gloss"),
],
"paqad":[
 ("divine_attention","21.1","YHWH attends to Sarah as promised and acts"),
 ("human_appointment","39.4 39.5 40.4 41.34","human appointment/assignment, not necessarily divine visitation"),
 ("future_divine_attention","50.24 50.25","emphatic divine attention and future ascent; cross-reference Exodus 3:16 and 13:19"),
],
"chesed":[
 ("rescue_kindness","19.19","kindness in rescue/life preserved"),
 ("requested_kindness","20.13 40.14","requested human favor; wording does not endorse every requested act"),
 ("reciprocal_kindness","21.23 24.49 47.29","human reciprocal, marriage negotiation, or burial pledge fidelity"),
 ("prayed_kindness","24.12 24.14","servant requests and seeks sign of kindness to Abraham"),
 ("divine_loyal_kindness","24.27 32.11 39.21","reported or narrated divine loyal kindness; context not automatic covenant enactment"),
],
"emet":[
 ("faithfulness","24.27 24.49 32.11 47.29","relational reliability paired with chesed; compare consistent English"),
 ("reliable_way","24.48","true/reliable way in servant report"),
 ("tested_truth","42.16","test truth of reported words; scope is evidentiary, not every proposition"),
],
"shevet":[
 ("ruling_scepter","49.10","scepter/ruling staff anchored by ruling context; Shiloh clause separately unresolved"),
 ("tribe","49.16 49.28","tribe(s), not literal scepter"),
],
"chaqaq":[("ruler_staff_or_person","49.10","participle, ruler/lawgiver or ruler's staff; syntax and metonymy remain open")],
"shiloh":[("unresolved_reading","49.10","written form and variant/referent unresolved; do not identify it solely by later reception")],
}
# Refined classifications where repetition has different functions.
OVERRIDES={
 ("asaph","016vG"):("draw_feet","active gathering of feet into bed"),
 ("asaph","01EKA"):("gathered_to_people","passive death formula; narrated before embalming/burial"),
 ("nephesh","01Cus"):("father_attachment","first possessive; father inferred from 44:30–31 discourse"),
 ("nephesh","01tUH"):("son_attachment","second possessive; young man inferred from 44:30–31 discourse"),
}
OPEN={
 ("ruach","1.2"),("ruach","3.8"),("ruach","6.3"),("ruach","7.22"),("ruach","41.38"),
 ("nephesh","35.18"),("nephesh","44.30"),
 ("muth","2.17"),("muth","3.4"),("muth","20.3"),("muth","20.7"),
 ("asaph","25.8"),("asaph","25.17"),("asaph","35.29"),("asaph","49.29"),("asaph","49.33"),
 ("zera","3.15"),("zera","22.18"),("zera","26.4"),("zera","28.14"),("zera","38.9"),
 ("olam","6.3"),("olam","49.26"),("chaqaq","49.10"),("shiloh","49.10"),
}
# Exact before/after replacements in the overlay; no change to prior ledgers.
PATCHES={
 "Gen.32.13":("your seed like the sand","your offspring like the sand","Match 22:17 and 13:16: human posterity compared to innumerable quantity, not plant seed; preserve seed as an alternate."),
 "Gen.35.12":("your seed after you","your offspring after you","Match 17:8, 28:13, 48:4; land grant continuity, named recipients remain distinct."),
 "Gen.42.21":("the distress of his life","his distress","Tsarat nafsho is distress of his person, with same tsarah in final clause; use natural English without a detached entity; literal note retained."),
 "Gen.44.30":("his life is bound up with his life","my father’s life is bound up with the young man’s life","44:30–31 predicts father's death on seeing the young man absent. Explicitly resolve likely possessive antecedents in English; literal pronouns and alternate order retained; bounded open."),
 "Gen.47.29":("loyal kindness and truth","loyal kindness and faithfulness","Chesed + emet in a pledge context as 24:27,49 and 32:11; retain truth as alternate."),
 "Gen.49.6":("Let my person not enter into their council","Let me not enter into their council","First-person nephesh agency as 27:4,19,25,31, here voluntary dissociation; parallel honor retained."),
 "Gen.49.30":("as a burial holding","as a burial possession","Align the exact achuzzah burial construction to 23:4,9,20; keep holding as alternate."),
 "Gen.50.13":("as a burial holding","as a burial possession","Align identical purchase/burial formula to 23:4,9,20 and 49:30."),
}
# Cross-verse gates: concrete boundary/control, not a proof of theological ontology.
CASES=[
 ("shared_living_being",["1.20","1.24","2.7","2.19","9.10","9.16"],"Human becomes a living being; animals called living beings. Same expression does not establish identical properties or an immortal component."),
 ("death_warning_and_report",["2.17","3.4","3.19","3.22","5.5","20.3","20.7","26.11","42.38","44.20","45.3"],"Distinguish emphatic threat, denial, conditional escape, actual death and erroneous reported death. Neither same-day biological death nor a spiritual-death mechanism follows from the root alone."),
 ("ruach_range",["1.2","3.8","6.3","6.17","7.15","7.22","8.1","26.35","41.8","41.38","45.27"],"Different predicates and participants constrain sense: divine movement, wind, life breath, disposition and attributed endowment; 1:2 stays open."),
 ("expiration_and_burial",["25.8","25.17","35.18","35.29","49.29","49.33","50.2","50.13"],"Death and gathering formula precede burial in Jacob's case; both Isaac and Ishmael use the formula. No evidence here of conscious destination or its negation."),
 ("flesh_scope",["2.23","2.24","6.12","6.17","7.21","9.4","9.16","17.13","37.27"],"Local participants determine flesh scope: union, kin, life, flood, food, covenant sign. Moral predicate cannot be projected from flood/covenant scope to every animal."),
 ("seed_roles",["1.11","3.15","4.25","7.3","13.16","16.10","21.12","21.13","22.17","22.18","38.8","38.9","48.19"],"Seed refers to plants, particular offspring, collectives and attributed lineage. Isaac designation and Ishmael descent coexist; singular grammatical form alone cannot settle 3:15 or all promise referents."),
 ("promise_vs_holding",["12.7","13.15","15.7","15.8","17.8","23.4","23.20","26.3","28.13","35.12","36.43","47.11","48.4","50.24"],"Personal addressees and descendants explicit; named holding and acquisition are not interchangeable with promise. Genesis ends with promise anticipated after Joseph's death."),
 ("duration",["3.22","6.3","6.4","9.12","13.15","17.7","17.8","21.33","48.4","49.26"],"Past age, indefinite duration, enduring covenant and life without end differ in referent and aspect. Preserve rather than globally normalize olam."),
 ("divine_attention",["21.1","39.4","40.4","41.34","50.24","50.25"],"Human appointment and divine attendance share lexical family; promise fulfillment in Sarah and anticipated ascent in Joseph have different event status."),
 ("judah_trajectory",["49.8","49.9","49.10","49.16","49.28"],"Royal/ruling trajectory is textually grounded; exact Shiloh reading and ruler's staff/person remain unsettled, even if later witness identifies a Davidic heir."),
 ("speech_and_truth",["20.13","24.27","24.49","32.11","40.14","42.16","47.29"],"Reported request, truthful testing and relational faithfulness are distinct; requests for kindness do not certify the act or speaker."),
]
def digest(s):return hashlib.sha256(s.encode()).hexdigest()
def generate():
 queue=genesis_review_queue.generate()
 assert queue==jcs.read('evidence/genesis-review-queue.json')
 c=jcs.corpus()
 rs={r['verse']:r for r in jcs.validate(c)}
 out=[]; seen=set()
 for g in queue['groups']:
  family=g['id']; lookup={}
  for label,refs,basis in CLASSES[family]:
   for ref in refs.split():
    assert ref not in lookup,(family,ref)
    lookup[ref]=(label,basis)
  assert set(lookup)=={h['reference'][4:] for h in g['hits']}, (family,set(lookup)^{h['reference'][4:] for h in g['hits']})
  for h in g['hits']:
   r=h['reference'][4:]; t=h['token']
   assert t['id'] not in seen;seen.add(t['id'])
   label,basis=OVERRIDES.get((family,t['id']),lookup[r])
   out.append({'family':family,'reference':h['reference'],'token':t,'base_candidate_sha256':h['candidate_sha256'],'context_class':label,'basis':basis,'disposition':'bounded_open' if (family,r) in OPEN else 'context_preferred','approval':'BLOCKED'})
 patches=[]
 for ref,(before,after,reason) in PATCHES.items():
  r=rs[ref]; old=r['candidate'];assert old.count(before)==1,(ref,before)
  new=old.replace(before,after);assert new!=old
  patches.append({'reference':ref,'base_sha256':r['candidate_sha256'],'before':old,'after':new,'after_sha256':digest(new),'reason':reason,'base_alternatives':r['model']['alternatives'],'new_alternate':before,'source_token_ids':[t['id'] for t in c[ref]['tokens']],'status':'bounded_open' if ref=='Gen.44.30' else 'preferred_candidate','approval':'BLOCKED'})
 cases=[]
 for name,refs,claim in CASES:
  cases.append({'id':name,'claim':claim,'source_rows':[{'reference':'Gen.'+ref,'text':' '.join(t['display'] for t in c['Gen.'+ref]['tokens']),'token_ids':[t['id'] for t in c['Gen.'+ref]['tokens']]} for ref in refs]})
 # Every prior alternate is accounted for. No automatic lexical choice or approval.
 # Only explicitly discussed verses are reviewed by this pass; all others remain pending.
 handled={x['reference'] for x in out}|{x['reference'] for x in patches}
 open_refs={'Gen.'+ref for fam,ref in OPEN}
 alternatives=[{**r,'disposition':('bounded_open' if r['reference'] in open_refs else 'targeted_family_review_other_alternatives_pending' if r['reference'] in handled else 'deferred_verse_review'),'approval':'BLOCKED'} for r in queue['alternatives']]
 assert len(out)==310 and len(OVERRIDES)==4 and all(k[1] in seen for k in OVERRIDES)
 assert len(alternatives)==309 and sum(len(a['alternatives']) for a in alternatives)==380
 return {'scope':'Genesis 1–50; exact tagged hits for 17 selected lexical families, not exhaustive semantic or variant review. Immutable base draft, separately reviewable candidate overlay.','base_source_sha256':queue['source_sha256'],'source_blob_sha1':queue['source_blob_sha1'],'base_verse_count':1533,'human_approved':0,'release_status':'BLOCKED','classifications':out,'patches':patches,'cases':cases,'alternate_inventory':alternatives}
def preview(data):
 c=jcs.corpus();rs={r['verse']:r for r in jcs.validate(c)}
 patches={p['reference']:p for p in data['patches']}
 lines=['# Genesis — reconciliation preview','', 'Candidate English only. All verses remain blocked for independent review. Bold references identify proposed overlay changes; original draft and exact source remain in prior ledgers.','']
 for ref,r in rs.items():
  ch,v=ref.split('.')[1:]
  if v=='1':lines.extend(['',f'## Chapter {ch}',''])
  p=patches.get(ref)
  lines.append(f"{'**'+v+'**' if p else v}. {p['after'] if p else r['candidate']}"+(' [reconciliation candidate]' if p else ''))
 return '\n\n'.join(lines)+'\n'
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');o=a.parse_args()
 d=generate(); path='evidence/genesis-reconciliation.json'; p='translation/genesis-reconciliation-preview.md'
 if o.write: jcs.write(path,d);pathlib.Path(p).write_text(preview(d))
 else:
  assert jcs.read(path)==d
  assert pathlib.Path(p).read_text()==preview(d)
 print('PASS',len(d['classifications']),collections.Counter(x['disposition'] for x in d['classifications']),len(d['patches']),len(d['cases']),collections.Counter(x['disposition'] for x in d['alternate_inventory']))
