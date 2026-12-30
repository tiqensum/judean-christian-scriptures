#!/usr/bin/env python3
"""Source-pinned Messiah convergence. Models are conditional, never interpretations as axioms."""
import csv,itertools,json,re,xml.etree.ElementTree as ET
import jcs,atonement_reconciliation as ar,inheritance_life_judgment as prior
ROOT=jcs.ROOT; D='sources/messiah-convergence/'; NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
g,h,s=ar.g,ar.h,ar.s
# Each Greek range is a native Nestle 1904 book/chapter/verse coordinate.
# Related witnesses may recur across groups, but are stored only once.
GROUPS=[
('birth_and_seed',[(1,1,18,25),(3,1,26,35),(6,1,1,4),(9,4,4,7)],h('Isa',7,14,14)+h('Isa',9,5,6)+h('Mic',5,1,4)+['Gen.3.15','Gen.12.3','Gen.22.18','Gen.49.10']+h('2Sam',7,12,16)+s('47-isa.tsv',7,14,14)+s('47-isa.tsv',9,5,6),
 'Real conception, birth, Davidic descent according to flesh and sonship through divine action; Rom 1:4 distinguishes designation in power by resurrection.',
 'Luke 1:35 gives the conception-to-sonship relation, not an exhaustive denial of earlier existence. Isa 9 native titles differ from Swete; ancient origins in Micah do not uniquely specify timeless personal existence. Resolve birth and prior existence as separate claims.'),
('sonship_and_appointment',[(1,3,13,17),(1,16,13,17),(3,3,21,23),(5,13,22,39)],h('Ps',2,1,12)+h('Ps',89,27,30)+s('25-ps.tsv',2,7,8)+g(19,1,5,5)+g(19,5,5,5),
 'Son designation at baptism, Davidic appointment, resurrection and exaltation are not a single event.',
 'Acts 13:33 raised up Jesus and v34 raised from dead must be kept distinct; appointment in power does not prove absence of earlier sonship. Psalm 2 royal begetting language and Psalm 110:3 Hebrew/Greek difference require separate decisions.'),
('word_and_origin',[(4,1,1,18),(4,3,13,18),(4,3,31,36),(4,6,35,40),(4,6,44,51),(4,6,60,65),(4,8,23,29),(4,8,54,59)],[],
 'John 1 Word with God, Word as God, creation through Word, becoming flesh; descent, prior location and before Abraham language strongly constrain an origin model.',
 'Nestle 1904 John 1:18 reads monogenes theos; do not silently substitute son. Personal prebirth existence is a strong natural reading; purpose/wisdom/prolepsis requires explaining the specifically personal and temporal language. Neither anarthrous theos nor logos alone settles metaphysical identity.'),
('prior_glory_and_love',[(4,16,27,28),(4,17,1,26),(21,1,18,21)],[],
 'John 17:5 glory had with Father before world, v24 loved before foundation; 1 Peter 1:20 foreknown before foundation then manifested; John 16 departure and return.',
 'Foreknowledge and actual prior possession are not synonymous. A prospective reading requires explicit justification for eichen, beloved and return language. Earlier existence is distinct from timelessness; v22 shared glory does not erase distinction.'),
('cosmic_agency',[(7,8,4,6),(7,10,1,5),(11,2,5,11),(12,1,12,23),(19,1,1,14),(27,3,12,14)],h('Ps',102,26,29)+s('25-ps.tsv',101,26,28),
 'Father from whom all, Son through whom all; Col 1 visible/invisible creation, firstborn of creation and separately firstborn from dead; Heb 1 ages made through Son and creator psalm addressed in context.',
 'Original creation scope and actual personal agency are weighty constraints; limiting all creation to a new creation needs evidence. Firstborn neither automatically first created nor solely new creation. Phil 2 preexistent or Adamic reading must address form/equality/emptying; Rev 3:14 arche not uniquely settled.'),
('divine_designation',[(4,20,24,31),(6,9,4,5),(12,2,8,10),(15,1,17,17),(15,3,16,16),(15,6,13,16),(23,5,20,20)],h('Ps',45,7,8)+s('25-ps.tsv',44,7,8)+g(4,1,18,18)+g(19,1,8,9)+h('Isa',9,5,6),
 'Thomas addresses Jesus as my Lord and my God; Hebrews 1 addresses Son in Psalm 45, yet your God anoints; Col 2 fullness of deity bodily.',
 'Preserve designation, differentiation, vocative alternative, Rom 9:5 punctuation, 1 John 5:20 antecedent, 1 Tim 3:16 Nestle relative pronoun and textual variant. 1 Tim 6:16 sole immortality does not itself settle received immortality or scope. Titles do not alone decide shared nature or numerical person identity.'),
('father_son_relations',[(1,11,25,27),(2,10,17,18),(2,13,32,32),(4,5,17,30),(4,5,36,47),(4,8,16,19),(4,10,27,38),(4,12,44,50),(4,14,6,11),(4,14,24,28),(4,20,17,17),(7,11,3,3)],g(4,17,1,5),
 'Sender, sent, given life and judgment, obedience, mutual knowledge, greater Father, my God; Son does what Father does; one (neuter hen) and seeing Father through Son.',
 'Irreflexive personal sending distinguishes agents under that premise. It neither disproves a shared nature nor proves numerical identity. Mark 13:32 knowledge asymmetry and Mark 10:18 good alone require scope; John 10:34 gods argument cannot erase stronger divine designations.'),
('real_flesh_and_obedience',[(1,4,1,11),(1,26,36,46),(2,15,34,34),(3,2,40,52),(6,8,1,4),(19,2,1,18),(19,4,14,16),(19,5,1,10),(21,2,21,25),(21,3,18,18),(23,4,1,3),(23,4,14,16)],h('Ps',8,4,10)+s('25-ps.tsv',8,5,7),
 'Actual shared flesh and blood, human growth, temptation without sin, learned obedience, perfected through suffering, prayers to one able to save out of death.',
 'Sinlessness does not negate actual temptation or death; perfected does not imply personally sinful. Rom 8:3 condemns sin in flesh. A distinct-respect model of mortality is not excluded merely by death, and must still explain the subject dying. Prior atonement burden is not personal culpability.'),
('resurrection_and_exaltation',[(5,2,22,36),(5,4,24,30),(5,10,34,43),(5,17,24,31),(6,6,8,11),(27,1,17,18)],g(11,2,9,11)+g(15,6,13,16)+g(6,4,23,25)+g(6,5,6,11),
 'God raised Jesus, made Lord and Christ, exalted, granted name; death no longer rules him; dead and alive forever.',
 'Received authority and post-resurrection deathlessness are explicit. Grant does not establish lack of previous authority. Same-subject, same-time, same-respect deathlessness and real death conflict; another respect is not excluded by that rule. Distinguish intrinsic from received life without importing definitions.'),
('royal_priest_kingdom',[(1,22,41,46),(1,28,16,20),(3,20,41,44),(7,15,20,28),(21,3,22,22),(27,5,9,14),(27,22,12,16)],h('Dan',7,13,14)+h('Ps',110,1,7)+s('25-ps.tsv',109,1,4)+h('Zech',3,8,8)+h('Zech',6,12,13)+['OG:dan.7.13','Theodotion:dan-th.7.13'],
 'Davidic Lord, all authority given, humanlike ruler receives dominion, priest on throne, Son subjected to the One who subjected all things; Lamb receives honor, root and offspring of David.',
 'Daniel Old Greek comparison to Ancient of Days differs from Theodotion approach; preserve native Aramaic and both Greek witnesses. Ps 110:3 Hebrew dew/youth versus Swete begetting before dawn. Universal delegated rule and final subjection do not alone settle divine nature; worship is positive evidence, not to be erased.'),
('living_priest_and_receipt',[(6,5,12,21),(6,8,28,34),(15,2,5,6),(19,7,23,28),(19,9,11,15),(19,9,24,28),(19,10,5,14)],g(19,2,10,18)+g(19,5,7,10)+g(6,5,6,11)+g(7,15,17,17)+g(9,3,29,29)+g(19,11,13,13)+g(19,11,39,40)+h('Ps',110,4,4),
 'Messiah actual death, resurrection, deathlessness, enduring priesthood, living intercession; one mediator the man Christ Jesus; covenant and inheritance reception.',
 'Death-only independent sufficiency fails in Pauline unraised counterfactual; living mediation is necessary in the stated account. Heb 7:25 intercession and salvation of those approaching through him do not imply universal automatic completion; received reconciliation, continuance and completion remain separate.'),
('participation_and_embodiment',[(6,8,14,17),(7,15,42,49),(11,3,20,21),(22,1,3,4),(23,3,1,3)],g(27,3,12,12)+g(7,15,20,28)+g(4,17,20,23),
 'Children and joint heirs, resurrection body, transformation to his glorious body, participation in divine nature, future likeness and purification.',
 'Participation and likeness do not imply coidentity; neither do they erase real transformation. Personal embodied inheritance after death depends on raising, not disembodied completion by definition.'),
('prophetic_mission',[(3,24,25,27),(3,24,44,49),(4,1,29,34),(4,12,37,41),(5,3,13,26)],h('Deut',18,15,19)+h('Isa',11,1,10)+h('Isa',42,1,7)+h('Isa',49,1,6)+s('47-isa.tsv',42,1,4)+s('47-isa.tsv',49,6,6),
 'Prophet like Moses, servant chosen and spirit-endowed, light to nations, Davidic branch, God glorifies his servant, Scriptures frame suffering and resurrection.',
 'John 12:41 Isaiah seeing glory must not be dismissed; complete Isaiah 6 cross-edition context is a follow-up. Prophetic agency does not automatically exhaust Messiah ontology; suffering and glory must be interpreted together.')]

def sources():
 old,_,_=ar.sources();reg=jcs.read(D+'registry.json');added={}
 for k,f in [('hebrew','hebrew-selected.xml'),('greek','greek-selected.txt'),('swete','swete-selected.tsv')]:assert reg[k]['projection_sha256']==prior.sha(D+f)
 hp=D+'hebrew-selected.xml'; hm={r['reference']:r for r in reg['hebrew']['selection']}
 for v in ET.parse(ROOT/hp).getroot().iter(NS+'verse'):
  r=v.get('osisID');ws=list(v.iter(NS+'w'));ids=[w.get('id') for w in ws];assert ids==hm[r]['token_ids'];t=' '.join((w.text or '').replace('/','') for w in v.findall(NS+'w'))
  added[r]={'reference':r,'source_path':hp,'source_sha256':prior.sha(hp),'edition':'OSHB WLC selected','text':t,'token_ids':ids,'all_word_tokens':[{'id':w.get('id'),'text':(w.text or '').replace('/','')} for w in ws]}
 assert set(added)==set(hm)
 gp=D+'greek-selected.txt';gr=[]
 for line in (ROOT/gp).read_text().splitlines():
  r,t=line.split(' ',1);gr.append(r);assert r not in added;added[r]={'reference':r,'source_path':gp,'source_sha256':prior.sha(gp),'edition':'Nestle 1904','text':t,'text_sha256':jcs.digest(t)}
 assert gr==reg['greek']['selection'] and len(gr)==len(set(gr))
 sp=D+'swete-selected.tsv';sr=[]
 for row in csv.DictReader((ROOT/sp).open(),delimiter='\t'):
  r='Swete:'+row['file']+'.'+row['chapter']+'.'+row['verse'];sr.append(r);assert r not in added;added[r]={'reference':r,'source_path':sp,'source_sha256':prior.sha(sp),'edition':'Swete','text':row['text'],'text_sha256':jcs.digest(row['text'])}
 for entry,prefix in zip(reg['daniel_greek'],['OG:','Theodotion:']):
  p=D+entry['file'];assert prior.sha(p)==entry['projection_sha256'];rows=list(csv.DictReader((ROOT/p).open(),delimiter='\t'));assert len(rows)==entry['rows'] and all(x['ref']==entry['reference'] for x in rows)
  r=prefix+entry['reference'];t=' '.join(x['pre']+x['word']+x['post'] for x in rows);added[r]={'reference':r,'edition':prefix[:-1],'source_path':p,'source_sha256':prior.sha(p),'text':t,'token_rows':rows}
 overlap=set(added)&set(old)
 for r in overlap:assert added[r]['text']==old[r]['text'],(r,added[r]['text'],old[r]['text'])
 return {**old,**added},set(added),{'hebrew_rows':len(hm),'greek_rows':len(gr),'swete_rows':len(sr),'daniel_versions':2,'exact_overlaps':len(overlap),'greek_exact_overlaps':len(overlap&set(gr))}

def finite():
 bits=lambda n:list(itertools.product((False,True),repeat=n))
 origin=[];conv=[]
 for b in bits(4):
  a,p,e,n=b;v=[t for t in bits(2) if (not(a and p) or t[0]) and (not e or not t[0] or t[1]) and (not n or not t[1])]
  assert (not v)==all(b);origin.append({'bridges':b,'viable':v,'conflict':not v})
  x,y,z,w=b;vv=[t for t in bits(4) if (not x or t[0]) and (not(y and t[0]) or t[1]) and (not(z and t[1]) or t[2]) and (not(w and t[2]) or t[3])]
  assert vv and all(t[3] for t in vv)==all(b);conv.append({'bridges':b,'viable':vv,'forces_receipt':all(t[3] for t in vv)})
 return {'origin':{'bridge_order':['original_creation','actual_personal_agency','action_requires_existence','no_prebirth_existence'],'state_order':['early_action','early_existence'],'evaluations':64,'rows':origin},'convergence':{'bridge_order':['risen_deathless','deathless_priest','priest_intercedes','intercession_completes_for_stipulated_participant'],'state_order':['deathless','enduring_priest','intercedes','completed_receipt'],'evaluations':256,'rows':conv},'agency':{'state_order':['same_person','divine_designations','shared_nature'],'viable':[t for t in bits(3) if not t[0] and t[1]]},'glory':{'state_order':['prior_ascription','actual_possession','prior_existence'],'viable':[t for t in bits(3) if t[0] and (not t[1] or t[2])]},'mortality':{'state_order':['died','same_respect_deathless_at_death','later_deathless','different_respect_deathless'],'viable':[t for t in bits(4) if t[0] and not t[1] and t[2]]},'authority':{'state_order':['grant','authority_now','authority_earlier'],'viable':[t for t in bits(3) if t[0] and t[1]]}}

def generate():
 w,selected,m=sources();groups=[];used=set()
 for name,spans,other,anchor,adverse in GROUPS:
  refs=list(dict.fromkeys([r for span in spans for r in g(*span)]+other));missing=set(refs)-set(w);assert not missing,(name,missing);used.update(refs)
  groups.append({'id':name,'references':refs,'textual_anchor':anchor,'adverse_and_reopening_test':adverse,'status':'BOUNDED_OPEN'})
 assert not selected-used,sorted(selected-used)
 return json.loads(json.dumps({'schema_version':1,'translation_release':'BLOCKED','source_selection':m,'metrics':{'groups':len(groups),'distinct_references':len(used),'witness_uses':sum(len(g['references']) for g in groups)},'witnesses':{r:w[r] for r in sorted(used)},'groups':groups,'conditional_models':finite()},ensure_ascii=False))
if __name__=='__main__':
 d=generate();p=ROOT/'evidence/messiah-convergence.json';p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');print(d['metrics'],d['source_selection'])
