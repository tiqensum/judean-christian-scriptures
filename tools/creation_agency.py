#!/usr/bin/env python3
"""Translation-directed creation/agency reconciliation. Conditional models, not theology axioms."""
import argparse,collections,csv,hashlib,itertools,json,re,xml.etree.ElementTree as ET
import jcs,translation_closure as tc,messiah_convergence as mc
ROOT=jcs.ROOT;D='sources/creation-agency/';OUT='evidence/creation-agency.json';PREVIEW='translation/genesis-creation-agency-candidate.md'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def g(b,c,a,z):return [f'{b:02}.{c:02}.{v:02}' for v in range(a,z+1)]
def h(b,c,a,z):return [f'{b}.{c}.{v}' for v in range(a,z+1)]
def sw(b,c,a,z):return [f'Swete:{b}.{c}.{v}' for v in range(a,z+1)]
def H(spec):
 refs=[]
 for q in spec.split():
  b,c,v=q.split('.');a,_,z=v.partition('-');refs+=h(b,int(c),int(a),int(z or a))
 return refs
def G(spans):return [r for span in spans for r in g(*span)]
def S(spec):
 refs=[]
 for q in spec.split():
  b,c,v=q.split(':');a,_,z=v.partition('-');refs+=sw(b,int(c),int(a),int(z or a))
 return refs
# Matching scope, not ontological identity; Hebrew variants and Greek edition rows remain distinct.
GROUPS=[
 ('creation',H('Gen.1.1-5 Gen.1.26-31 Gen.2.1-4 Gen.2.7 Gen.8.1 Ps.33.6-9 Ps.148.1-5 Job.38.4-11 Isa.40.12-31 Isa.43.10-13 Isa.44.6-8 Isa.44.24-28 Isa.45.5-12 Isa.45.18-25 Deut.4.32-40 Deut.6.4-5 Deut.32.39')+S('25-ps.tsv:32:6-9 25-ps.tsv:148:1-5 30-job.tsv:38:4-11 47-isa.tsv:44:6-8 47-isa.tsv:44:24-28 47-isa.tsv:45:5-12')+G([(4,1,1,18),(7,8,4,6),(12,1,12,23),(19,1,1,14),(19,11,3,3),(5,17,24,31),(27,4,11,11)]),
 'Genesis attributes creation to God in the singular; Isaiah 44:24 emphatically YHWH alone stretches the heavens; 45:5–7,18 and Deut 4:35,39 exclude rival deities. Psalm 33 describes creation by YHWH’s word and breath. 1 Cor 8:6 distinguishes Father from whom all things and Lord Jesus through whom all things. Col 1:16 explicitly includes heaven/earth and visible/invisible. Heb 1:2 through Son and 1:10–12 creator psalm. These are all positive constraints.',
 'One ultimate divine source is better supported than rival independent creators; do not weaken alone into a meaningless term. Distinguish no independent source from no mediated means or participant. If alone excludes all participants and the NT refers to original creation through a personally existent agent other than the Father, there is a conflict. Alternative compatible readings must explain the scope of alone, identity and mediation; Genesis does not name Jesus or a second creator.'),
 ('ruach',H('Gen.1.2 Gen.3.8 Gen.6.3 Gen.6.17 Gen.7.15 Gen.7.22 Gen.8.1 Gen.26.35 Gen.41.8 Gen.41.16 Gen.41.38-39 Gen.45.27 Gen.2.7 Exod.31.1-5 Num.11.16-17 Num.11.24-29 Num.24.1-3 Deut.32.11-12 Ps.33.6-9 Ps.104.24-30 Job.26.7-14 Job.33.4 Job.34.14-15 Ezek.37.1-14 Isa.42.1-9 Isa.63.7-14 2Sam.23.1-3')+S('02-exod.tsv:31:1-5 04-num.tsv:11:16-17 04-num.tsv:11:24-29 25-ps.tsv:32:6-9 25-ps.tsv:103:29-30 30-job.tsv:33:4 47-isa.tsv:63:7-14')+G([(4,3,5,8),(3,1,26,35),(6,8,9,17),(6,8,26,27),(7,2,10,16),(7,12,4,13)]),
 'All eleven Genesis ruach verse occurrences have distinct contexts. Genesis 1:2 and 41:38 exact ruach elohim; Exod 31:3 spirit of God with wisdom/skill. Deut 32:11 hovering eagle root rachaph. Ps 33:6 word and breath of his mouth, Ps 104:29–30 creature breath taken and divine spirit sent, Job 33:4 spirit of God made me; Ezek 37 repeats wind/breath/spirit in a restoration vision. Num 11 spirit on Moses and elders, 2 Sam 23:2 Spirit of YHWH speaks, word on tongue.',
 'Spirit of God is the preferred Gen 1:2 rendering, not capitalized proof of ontology. Wind from God remains possible; 8:1 is explicitly caused wind; 3:8 meteorological and temporal; 6/7 creature breath. Physical wind alone cannot exhaust all uses. Life-giving, empowering and communicating activity is stronger than a uniform gloss. Ezekiel 37 has deliberate polysemy; distinguish visionary event from Israel restoration referent.'),
 ('council',H('Gen.1.26-27 Gen.3.5 Gen.3.22 Gen.6.1-4 Gen.11.5-9 Gen.28.12-13 Gen.31.53 Gen.35.7 Job.1.6-12 Job.2.1-6 Job.38.4-11 Ps.82.1-8 Deut.32.8-9 Deut.32.11-12 Isa.6.1-13')+S('30-job.tsv:1:6-12 30-job.tsv:2:1-6 30-job.tsv:38:4-11 25-ps.tsv:81:1-8 05-deut.tsv:32:8-12 47-isa.tsv:6:1-13')+G([(4,10,30,38),(19,2,5,18),(7,8,4,6)]),
 'Gen 1:26 plural proposal followed by singular creation; 3:22 one of us; 11:7 plural proposal followed by YHWH singular scattering. Job 1:6 and 2:1 exact sons of God before YHWH, 38:7 heavenly praise at foundation. Ps 82 God judges amid elohim, calls them sons of Most High and announces death. Deut 32:8 WLC sons of Israel, Swete angels of God. Isa 6:8 Hebrew who will go for us amid seraphim; Swete who will go to this people lacks the plural pronoun.',
 'Heavenly assembly/address is a strong contextual option, with actual plurality of heavenly beings separately attested, not proof of their creative participation or exhaustive explanation of every us. Gen 3:5 Greek plural theoi and 3:22 support preferred divine beings; Hebrew comparative remains ambiguous. Gen 6:2 exact Job formula gives heavenly reading a substantive advantage; no automatic equation with Nephilim or Jude/2 Peter, which are next study. Psalm 82 referent debated; John 10 uses the designation, not a universal ontology. Deut 32:8 and Isa 6:8 are edition-specific.'),
 ('messenger',H('Gen.16.7-14 Gen.18.1-5 Gen.18.9-15 Gen.18.20-22 Gen.19.1-3 Gen.19.12-24 Gen.21.17-19 Gen.22.11-18 Gen.24.7 Gen.24.40 Gen.28.12-17 Gen.31.11-13 Gen.31.53 Gen.32.2-7 Gen.32.25-32 Gen.35.7 Gen.48.15-16 Exod.3.1-15 Exod.4.14-17 Exod.14.19-20 Exod.23.20-23 Exod.33.7-23 Exod.34.5-9 Num.22.22-35 Judg.6.11-24 Judg.13.2-23 Hos.12.3-6')+S('02-exod.tsv:3:1-15 02-exod.tsv:23:20-23 02-exod.tsv:33:11-23 02-exod.tsv:34:5-9 07-judg.tsv:6:11-24 07-judg.tsv:13:2-23 35-hos.tsv:12:3-6')+G([(5,7,30,38),(5,7,48,53),(4,5,19,30),(4,12,44,50),(4,14,6,11),(19,3,1,6)]),
 'Gen 16 messenger first-person promise and narrator YHWH attribution; 19:13 explicitly says YHWH sent us to destroy, 19:24 YHWH from YHWH; 22:12 from me and 22:16 utterance of YHWH; 31:11–13 messenger I am the God of Bethel. Exod 3 angel appears, YHWH sees, God calls; Acts 7 names angel. Exod 4:16 Moses will be to Aaron as God, 23:21 divine name in messenger, Judg 6 and 13 messenger encounters with attribution to God. Hosea 12:4–5 WLC Jacob strives with God and messenger. Exod 33:11 face to face vs 33:20 no one sees face and lives.',
 'Mediated presence and direct divine attribution are supported without importing a later legal shaliach axiom. Explicit sending/commission distinguishes roles; not automatic identity, nature, or separate god. The source attribution rule is existential (some commissioned acts are attributed to God), not universal (every God-designated figure is only a created messenger). Exod 33 and Hosea prevent forcing unrestricted visual access from seeing language. Gen 31:53 plural judge and 35:7 plural revealed versus Greek singular remain explicit; Gen 32 native Greek numbering adjusted.'),
 ('word_wisdom',H('Gen.1.1-5 Ps.33.6-9 Prov.1.20-23 Prov.3.19-20 Prov.8.12-31 Prov.9.1-6 Isa.44.24')+S('25-ps.tsv:32:6-9 27-prov.tsv:1:20-23 27-prov.tsv:8:12-31 27-prov.tsv:9:1-6')+G([(4,1,1,18),(7,1,24,31),(3,7,35,35),(3,11,49,51),(1,11,19,19),(12,1,12,23),(19,1,1,14),(27,3,14,14)]),
 'YHWH creates by speaking; Ps 33:6 speaks of word and breath of his mouth; Prov 3:19 establishes earth by wisdom, Prov 8 Wisdom speaks in first person with YHWH before his works, rejoices; Prov 1/9 personified wisdom calls/builds. Prov 8:22 Hebrew qanah (acquire/possess/create context-dependent), Swete ektisen (created); 8:30 Hebrew amon disputed, Greek arranging/fitting. Paul calls Christ wisdom of God, John Word with God and Word as God, all things through Word, Word became flesh.',
 'Wisdom personification makes a word/wisdom interpretation of Logos a serious literary hypothesis, not a proof of nonpersonal existence. Identify a proposed bridge between Wisdom and Jesus explicitly; Proverbs is not an unqualified biography of Jesus. Conversely, direct cosmic and personal language in John/Col/Heb cannot be reduced to personification by resemblance alone. Both preexistence and nature remain distinct.'),
 ('prior_personhood',H('Prov.8.22-31 Isa.48.12-16 Gen.1.1-3')+S('27-prov.tsv:8:22-31 47-isa.tsv:48:12-16')+G([(4,1,1,18),(4,6,60,65),(4,8,54,59),(4,17,1,26),(3,1,26,35),(11,2,5,11),(12,1,12,23),(19,1,1,14),(21,1,18,21),(4,20,17,29),(7,15,24,28),(7,15,45,49),(7,10,1,5)]),
 'John 17:5 glory I had with you before world, 17:24 loved before foundation, 6:62 where he was before, 8:58 before Abraham came to be I am; Col 1:16 all things through him and for him, Heb 1:2 through him ages made. Luke 1:35 conception grounds child called Son of God; 1 Peter explicitly foreknown before foundation, manifested later. Isaiah 48:16 speaker/sender/spirit clause follows creation and redemption language, but speaker transition and syntax need care. 1 Cor 10:4 identifies the spiritual rock as Christ within retrospective Exodus discourse.',
 'Actual prior personal existence remains strong on ordinary temporal and personal readings, and Wisdom analogy does not cancel the specific evidence. Prospective glory/foreknowledge hypothesis must show why possession/previous location and creation agency here are prospective rather than merely possible elsewhere. No such passage alone proves timelessness, underived existence, shared nature, or numerical identity with the Father; birth-sonship and appointment are different relations. The rock-Christ identification raises the distinction between retrospective typological identification and actual antecedent personal agency; do not choose mode from the copula alone.'),
 ('spirit_agency',H('Gen.1.2 Gen.6.3 Gen.41.38 Exod.31.1-5 Num.11.16-17 Num.11.24-29 2Sam.23.1-3 Isa.48.12-16 Isa.63.7-14 Ezek.37.1-14 Ps.104.29-30')+S('47-isa.tsv:48:12-16 47-isa.tsv:63:7-14 25-ps.tsv:103:29-30')+G([(4,14,6,28),(4,15,26,27),(4,16,7,15),(5,5,1,11),(5,13,1,4),(6,8,9,17),(6,8,26,27),(7,2,10,16),(7,12,4,13),(3,1,26,35)]),
 'Isa 63:10 holy spirit grieved; 63:14 spirit gives rest; 2 Sam 23:2 spirit speaks; John 14–16 Paraclete sent, teaches, witnesses, hears and speaks; Acts 5 lying to Holy Spirit / God, Acts 13 says set apart, 1 Cor 12:11 distributes as wills, Rom 8 intercedes. 1 Cor 2:10–12 compares knowing God through God’s Spirit with human spirit knowing human thoughts; Luke 1:35 spirit/power parallel.',
 'Bare meteorological wind or mere inert force does not capture these active predicates unless literary attribution is explained. God acting by his own operative spirit/presence and distinct personal agency hypotheses must both account for speech/volition/sending and the unity of divine action. Grammatical gender or personification alone cannot settle personal distinction; neither may speaking/willing texts be dismissed solely by the noun wind.'),
 ('isaiah_glory',H('Isa.6.1-13 Isa.44.24 Isa.48.12-16')+S('47-isa.tsv:6:1-13 47-isa.tsv:44:24 47-isa.tsv:48:12-16')+G([(4,12,37,50),(4,1,14,18),(4,14,6,11),(4,17,1,26)]),
 'Isaiah 6 sees Lord enthroned, seraphim say YHWH of hosts, receives commission. John 12:37–41 quotes Isaiah 53:1 and 6 judgment language; 12:41 says Isaiah saw his glory and spoke about him in the discourse about Jesus. John 14:9 seeing Son/seeing Father is parallel representational evidence; prior glory in John 17 is adverse to restricting all glory to future events.',
 'Do not replace the personal pronouns or claim John explicitly names the enthroned Lord in Isaiah 6 as an unrelated figure. Positive association of Jesus with Isaiah’s divine glory is strong. The precise scope of the vision/revelation (direct personal encounter, mediated manifestation, shared divine glory or prophetic anticipation) needs explanation; association is not by itself numerical identity or proof of nonpersonal anticipation. Isa 6:8 Hebrew/Swete difference retained.'),
 ('one_god_relations',H('Deut.4.32-40 Deut.6.4-5 Deut.32.39 Isa.43.10-13 Isa.44.6-8 Isa.44.24 Isa.45.5-12 Isa.45.18-25 Ps.82.1-8')+S('05-deut.tsv:6:4-5 05-deut.tsv:32:39 47-isa.tsv:44:6-8 47-isa.tsv:44:24 47-isa.tsv:45:5-12')+G([(7,8,4,6),(4,5,19,30),(4,10,30,38),(4,14,6,28),(4,17,1,26),(4,20,17,29),(7,15,24,28),(11,2,5,11),(8,5,18,20),(19,1,1,14),(27,5,9,14)]),
 'Deut/Isa affirm uniqueness of YHWH, none beside him; 1 Cor 8:6 names one God Father and one Lord Jesus; John 17:3 Father only true God and sent Jesus; 5:19 Son does what sees Father doing, given life/judgment; 20:17 my God and your God and 20:28 my Lord and my God. 1 Cor 15:24–28 final subjection. Heb 1 and Rev 5 give exalted designation and worship.',
 'No text here is allowed to disappear in either synthesis. Distinguish ultimate source, authorized mediation, divine title, personal identity, shared nature, received life/authority and timelessness. Unique divine source rules out competing independent ultimate creators; does not settle whether subordinate/mediating agency shares nature. Interpretations of John 20:28 and Heb 1:8–12 must remain explicit and not be silently rewritten.')
]
# Exact full-Genesis lexeme coverage, classified by contextual role without importing ontology.
RUACH={'1.2':'divine-associated creative hovering','3.8':'day breeze/time','6.3':'YHWH possessive spirit in humanity','6.17':'creature life-breath','7.15':'creature life-breath','7.22':'compound breath/spirit of life in nostrils','8.1':'God-caused meteorological wind','26.35':'human disposition (bitterness)','41.8':'human disposition (disturbance)','41.38':'divine spirit associated with human wisdom','45.27':'human disposition/life restored'}
MESSENGER={v:'commissioned divine messenger' for v in '16.7 16.9 16.10 16.11 19.1 19.15 21.17 22.11 22.15 24.7 24.40 28.12 31.11 32.2 48.16'.split()}
MESSENGER.update({'32.4':'human courier sent by Jacob','32.7':'human couriers return'})
def sources(c):
 reg=jcs.read(D+'registry.json')
 for p,pin in reg['file_sha256'].items():assert sha(D+p)==pin,(p,'source pin mismatch')
 src={};allsel=set();gsrc=D+'greek-selected.txt';hs=D+'hebrew-selected.xml';ss=D+'swete-selected.tsv'
 hm={r:b for b in reg['hebrew']['books'] for r in b['references']}
 for v in ET.parse(ROOT/hs).getroot().iter(NS+'verse'):
  r=v.get('osisID');assert r in hm and r not in src
  words=list(v.findall(NS+'w'));allwords=list(v.iter(NS+'w'));src[r]={'edition':'OSHB WLC','text':' '.join((w.text or '').replace('/','') for w in words),'token_ids':[w.get('id') for w in allwords],'source':hs,'parent_git_blob_sha1':hm[r]['parent_git_blob_sha1'],'source_notes':len(v.findall(NS+'note'))}
 assert set(src)==set(hm);allsel.update(src)
 for line in (ROOT/gsrc).read_text().splitlines():
  r,t=line.split(' ',1);assert r not in src;src[r]={'edition':'Nestle 1904','text':t,'source':gsrc,'parent_git_blob_sha1':reg['greek']['sha']};allsel.add(r)
 assert sum(r['edition']=='Nestle 1904' for r in src.values())==reg['greek']['rows']
 sm={b['file']:b for b in reg['swete']['books']};expected={'Swete:'+b['file']+'.'+r for b in sm.values() for r in b['native_references']}
 for x in csv.DictReader((ROOT/ss).read_text().splitlines(),delimiter='\t'):
  r='Swete:'+x['file']+'.'+x['chapter']+'.'+x['verse'];assert r not in src;src[r]={'edition':'Swete','text':x['text'],'source':ss,'parent_git_blob_sha1':sm[x['file']]['parent_git_blob_sha1']};allsel.add(r)
 assert expected=={r for r in src if r.startswith('Swete:')}
 # Independent overlap check against accumulated source projections, not multiple independent witnesses.
 old,_,_=mc.sources();overlap=sorted(set(src)&set(old))
 for r in overlap:assert src[r]['text']==old[r]['text'],(r,src[r]['text'],old[r]['text'])
 assert sha(tc.SW)==tc.PIN
 swg={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 return src,allsel,overlap,swg
def finite():
 bits=lambda n:itertools.product((False,True),repeat=n)
 # Source-only agency facts: sender and agent distinct roles, commission and attribution observed.
 # Questions of ontology/nature not encoded as observations. Distinct personal agents is a bridge.
 agency=[dict(zip(['same_person','shared_nature','distinct_roles','commission','divine_attribution'],x)) for x in bits(5) if x[2] and x[3] and x[4]]
 assert len(agency)==4 and {x['same_person'] for x in agency}=={False,True} and {x['shared_nature'] for x in agency}=={False,True}
 personal_sending=[x for x in agency if not x['same_person']];assert len(personal_sending)==2
 # one ultimate source excludes rival independently ultimate creator; allows mediated participation.
 creation=[]
 for x in bits(4):
  one,independent,mediated,ban_all_participation=x
  if (one and independent) or (mediated and ban_all_participation):continue
  creation.append(dict(zip(['one_ultimate_source','rival_independent_source','mediated_participant','ban_all_participation'],x)))
 assert any(x['one_ultimate_source'] and x['mediated_participant'] for x in creation)
 assert not any(x['one_ultimate_source'] and x['rival_independent_source'] for x in creation)
 # Speech predicates demand explanation: literal action or figurative/representational attribution.
 spirit=[dict(zip(['spoken_willed','literal_distinct_person_action','attributed_action','bare_inert_only'],x)) for x in bits(4) if x[0] and (x[1] or x[2]) and (not x[3] or x[2]) and not(x[1] and x[3])]
 assert any(x['literal_distinct_person_action'] for x in spirit) and any(not x['literal_distinct_person_action'] and x['attributed_action'] for x in spirit)
 assert not any(x['bare_inert_only'] and not x['attributed_action'] for x in spirit)
 prior=[dict(zip(['actual_prior_personal_possession','prospective_ascription','prior_personal_existence'],x)) for x in bits(3) if (x[0] or x[1]) and (not x[0] or x[2])]
 assert any(x['prospective_ascription'] and not x['prior_personal_existence'] for x in prior)
 assert all(not x['actual_prior_personal_possession'] or x['prior_personal_existence'] for x in prior)
 return {'scope':'Finite countermodels of explicitly stipulated bridges, not mathematical proof of an interpretation. Distinct literary roles are not asserted to be distinct persons.','role_attribution':agency,'with_irreflexive_personal_sending':personal_sending,'creation':creation,'spirit_predicates':spirit,'prior_possession':prior,'tested_states':32+16+16+8}
def gen():
 c=jcs.corpus();base={r['verse']:r for r in jcs.validate(c)};old=jcs.read(tc.P);assert old==tc.generate()
 olddec={x['reference']:x for x in old['decisions']};inherit={x['reference']:x for x in jcs.read('evidence/genesis-reconciliation.json')['patches']}
 before={r:(olddec[r]['after'] if r in olddec else inherit[r]['after'] if r in inherit else q['candidate']) for r,q in base.items()}
 assert all(jcs.digest(t)==old['candidate_hashes'][r] for r,t in before.items())
 src,sel,overlap,swg=sources(c);groups=[];used=set()
 for name,rr,anchor,boundary in GROUPS:
  # Paired Genesis and Swete rows at native numbering; Genesis 32 offset known.
  refs=list(dict.fromkeys(rr))
  for r in rr:
   if r.startswith('Gen.'):
    assert r in c
    if r not in src:src[r]={'edition':'OSHB WLC Genesis','text':' '.join(w['display'] for w in c[r]['tokens']),'token_ids':[w['id'] for w in c[r]['tokens']],'source':'sources/oshb/Gen.xml','source_notes':c[r]['source_note_count']}
    gref=tc.native(r);k='Swete:01-gen.tsv.'+gref
    if k not in src:src[k]={'edition':'Swete Genesis','text':swg[gref],'source':tc.SW,'native_reference':gref}
    if k not in refs:refs.append(k)
  missing=set(refs)-set(src);assert not missing,(name,sorted(missing))
  used.update(refs);groups.append({'id':name,'references':refs,'observations':anchor,'adverse_and_boundary':boundary,'status':'SCOPED_INTERPRETATION_OPEN'})
 # Record all selected rows even if context rows were not explicitly used in group anchors.
 classifications={}
 for lemma,roles in [('7307',RUACH),('4397',MESSENGER)]:
  hits={r.split('.',1)[1]:[w for w in v['tokens'] if w['lemma'].split('/')[-1].split()[0]==lemma] for r,v in c.items() if any(w['lemma'].split('/')[-1].split()[0]==lemma for w in v['tokens'])}
  assert set(hits)==set(roles),(lemma,set(hits)^set(roles))
  classifications[lemma]=[{'reference':'Gen.'+r,'token_ids':[w['id'] for w in hits[r]],'role':roles[r]} for r in hits]
 gd={x['id']:x for x in groups};dec={};after=before.copy()
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];assert r not in dec and r in before;names=x['groups'].split();assert all(n in gd for n in names)
  assert any(r in gd[n]['references'] for n in names),(r,names)
  t=before[r]
  if x['old_span']:
   assert x['new_span'] and x['old_span']!=x['new_span'] and t.count(x['old_span'])==1
   t=t.replace(x['old_span'],x['new_span'])
  else:assert not x['new_span']
  assert x['status'] in ('P','O') and x['basis'] and x['alternative'] and x['reopen']
  after[r]=t
  dec[r]={'reference':r,'base_sha256':jcs.digest(before[r]),'before':before[r],'after':t,'candidate_sha256':jcs.digest(t),'agency_wording':'context_preferred' if x['status']=='P' else 'bounded_open','prior_queue_disposition':olddec.get(r,{}).get('disposition','outside_alternate_queue'),'observations':x['basis'],'retained_alternative':x['alternative'],'original_alternatives':olddec.get(r,{}).get('original_alternatives',[]),'reopen':x['reopen'],'groups':names,'release':'BLOCKED'}
 # Every source gets a per-row content hash; originals remain in source files.
 for x in src.values():x['text_sha256']=jcs.digest(x['text'])
 return {'schema_version':1,'scope':'Focused whole-scripture creation and divine agency inquiry; not an exhaustive concordance of all Hebrew/Greek Scriptures. Full Genesis ruach and malakh lemma coverage. Word choices are provisional; ontology remains separately bounded.','source_pins':{'registry_sha256':sha(D+'registry.json'),'prior_035_sha256':sha(tc.P),'decisions_sha256':sha(D+'decisions.tsv')},'metrics':{'reviewed_verses':len(dec),'context_preferred_wording':sum(d['agency_wording']=='context_preferred' for d in dec.values()),'bounded_open_wording':sum(d['agency_wording']=='bounded_open' for d in dec.values()),'changed_verses':sum(before[r]!=t for r,t in after.items()),'groups':len(groups),'distinct_group_witnesses':len(used),'selected_external_witnesses':len(sel),'previous_source_exact_overlaps':len(overlap),'selected_context_not_group_used':len(sel-used),'ruach_occurrences':len(classifications['7307']),'malakh_occurrences':len(classifications['4397']),'base_verses':len(base),'release_blocked':len(jcs.release_errors(list(base.values())))},'groups':groups,'witnesses':{r:src[r] for r in sorted(src)},'selected_context_not_group_used':sorted(sel-used),'full_genesis_lexeme_roles':classifications,'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'conditional_models':finite(),'human_approved':0,'release':'BLOCKED'}
def render(d):
 old=jcs.read(tc.P);text=tc.render(old);dec={x['reference']:x for x in d['decisions']}
 lines=text.splitlines();ch=None;out=[]
 for line in lines:
  if line.startswith('**Checkpoint 035'):line='**Checkpoint 036: creation and divine agency overlay, provisional.**'
  if line.startswith('All fifty chapters;'):line='All fifty chapters; checkpoint 035 is preserved. Double dagger (‡) marks an inherited bounded-open source or interpretation question; dagger (†) a prior contextual preference. Section mark (§) marks a new focused agency disposition (not approval or resolution of every issue in the verse). Consult the checkpoint 036 ledger; all verses remain release-blocked.'
  m=re.fullmatch(r'## Genesis (\d+)',line)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡]?)\*\* (.*)$',line)
  if m:
   r=f'Gen.{ch}.{m[1]}';x=dec.get(r);t=m[3]
   if x:
    assert t==x['before'];t=x['after'];line=f'**{m[1]}{m[2]}§** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(line)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');o=a.parse_args();d=gen();p=render(d)
 if o.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(p)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==p
 print(json.dumps(d['metrics'],indent=2))
