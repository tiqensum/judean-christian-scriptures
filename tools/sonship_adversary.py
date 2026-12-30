#!/usr/bin/env python3
"""Checkpoint 037: lexical boundaries, sonship and judgment hypotheses; reversible translation overlay."""
import argparse,collections,csv,hashlib,itertools,json,re,unicodedata,xml.etree.ElementTree as ET
import jcs,creation_agency as ca,translation_closure as tc
ROOT=jcs.ROOT;D='sources/sonship-adversary/';OUT='evidence/sonship-adversary.json';PREVIEW='translation/genesis-sonship-adversary-candidate.md';NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
H=ca.H;G=ca.G;S=ca.S
# Contextually diagnostic source rows, separate from all corpus-scan hits.
GROUPS=[
('sonship',H('Gen.1.26-27 Gen.3.5 Gen.3.15 Gen.3.22 Gen.4.25-26 Gen.5.1-3 Gen.6.1-4 Gen.11.5-8 Exod.4.21-23 Deut.14.1-2 Job.1.6 Job.2.1 Job.38.4-7 Ps.2.7 Ps.29.1 Ps.82.1-8 Ps.89.6-8 Ps.89.26-30 Hos.2.1 Hos.11.1-4 2Sam.7.12-16 Dan.3.25 Isa.1.2-4 Isa.63.8-16 Jer.31.9')+S('01-gen.tsv:6:2-4 30-job.tsv:1:6-12 30-job.tsv:2:1-7 30-job.tsv:38:4-7 25-ps.tsv:28:1-2 25-ps.tsv:81:1-8 25-ps.tsv:88:6-8 55-dan.tsv:3:92')+G([(3,20,34,36),(4,1,10,14),(6,8,12,17),(6,9,3,9),(9,3,23,29),(9,4,1,7),(19,1,1,14),(23,3,1,10),(22,1,3,4)]),
 'Exact definite plural construct in Gen 6:2,4 and Job 1:6,2:1; Job 38:7 same noun pair without article. Ps 29:1/89:7 sons of elim, Ps 82:6 sons of Most High, Hos 2:1 sons of living El, Israel son in Exod 4:22 and Deut 14:1 children to YHWH. Dan 3:25 Aramaic bar elahin occurs in royal speech, Swete native 3:92 messenger of God. Sonship can be heavenly, covenantal, royal, participatory and resurrection-related, not one biological/species category.',
 'Exact phrase favors heavenly contextual interpretation of Gen 6 over a named human lineage, but no unique identity theorem. Seth appointed in 4:25; name invocation in 4:26; Adam/Seth likeness in 5:1–3 are real positive human-lineage evidence, not naming Sethites sons of God or daughters Cainites. Rulers hypothesis needs specific role markers; Psalm 82 referent debated. Luke 20:36 explicitly calls the worthy raised sons of God/sons of resurrection; Rom 8 and Gal adoption/participation distinct from Jesus’ unique sonship.'),
('nephilim',H('Gen.6.1-13 Gen.8.21 Gen.9.28-29 Gen.11.10-11 Gen.16.4 Num.13.25-33 Num.14.1-10 Deut.2.10-12 Deut.2.20-23 Deut.3.11 Josh.11.21-23 2Sam.21.15-22')+S('01-gen.tsv:6:1-13 04-num.tsv:13:25-33 05-deut.tsv:2:10-12 05-deut.tsv:2:20-23 05-deut.tsv:3:11')+G([(22,2,4,6),(21,3,18,22),(26,1,5,8)]),
 'H5303 exactly three main-text tokens in Gen 6:4 and Num 13:33 (twice). Gen 6:4 distinguishes temporal existence of Nephilim, unions and births, mighty men of renown; antecedent of these can connect groups but not uniquely specify genealogy. Swete Gen 6:2 angels and 6:4 sons; Greek gigantes in 6:4 and short Num 13:33 (omits expanded Anak/Nephilim clause). Num report from spies, Num 14 reaction. Anakim, Rephaim and other tall/warrior groups separately named. Gen 6:5,11–13 explicitly identifies human evil/corruption/violence as judgment rationale.',
 'No asserted genotype, dimensions, post-Flood survival mechanism, or equation Nephilim = sons of God = every giant/warrior. Preserve reported vs narrated claims. Literal went in to is consistent with Gen 16:4 and birth language; this does not decide identity. 120 years scope constrained by Noah/Shem later ages, not an immediate universal maximum.'),
('immortality',H('Gen.2.16-17 Gen.3.19 Gen.3.22-24 Gen.6.3 Gen.9.28-29 Gen.11.10-11 Job.4.12-21 Job.15.11-16 Job.42.7-9 Ps.103.19-22 Ps.104.4 Ps.148.1-6 Neh.9.6 Ezek.18.4 Ezek.18.20-32')+S('30-job.tsv:4:12-21 30-job.tsv:15:11-16 30-job.tsv:42:7-9 25-ps.tsv:102:19-22 25-ps.tsv:148:1-6')+G([(1,22,23,33),(2,12,18,27),(3,20,27,40),(19,1,1,14),(1,24,35,36),(15,5,17,22),(15,6,13,16),(7,15,42,57),(6,5,12,21),(6,6,1,23),(19,7,15,17),(22,1,3,11),(23,1,5,10),(23,2,1,2),(23,3,1,18),(20,1,12,18),(27,20,1,15),(27,21,1,8),(27,22,1,9)]),
 'Ps 103 faithful messengers do divine word; Heb 1:14 all ministering spirits sent. Matt 22:30/Mark 12:25 heavenly angels comparison nonmarrying; Luke 20:34–36 worthy raised cannot die any longer, equal to angels, sons of resurrection. Preserve strong actual nonmarrying/deathless comparison, not mere longevity. 1 Tim 6:16 God uniquely has immortality; 1 Cor 15:53–54 received immortality; Christ no longer dies. 1 John 3:9 explicitly cannot sin (ou dynatai hamartanein) of divinely begotten, with 1:8/2:1 and 3:6–10 in discourse. God not temptable Jas 1:13. Job 4:18/15:15 claims by Eliphaz, assessed in light of Job 42:7.',
 'Do not derive universal historical impeccability from actual obedience, deathlessness, nonmarriage or divine commission. Sin implies actual personal death for every being under all circumstances is an extra bridge, not Rom 6:23’s explicit domain. If sin necessarily entails actual own death and same-scope deathlessness forbids it, impeccability follows conditionally. Do not weaken actual divine promise of life/security. Heavenly rebellion hypothesis must address how same class/time/order relates to nonmarriage; nonmarriage does not assert inability to reproduce. 1 Cor 6:3 judge angels does not prove misconduct; elect angels 1 Tim 5:21 not proof of a non-elect class.'),
('judgment',H('Gen.6.2-5 Gen.6.11-13 Gen.19.1-13 Num.16.1-11 Num.16.23-35 Num.26.9-11 Ps.106.16-18 Zech.3.1-2')+S('01-gen.tsv:6:2-4 04-num.tsv:16:1-11 04-num.tsv:16:23-35 45-zech.tsv:3:1-2')+G([(21,3,18,22),(21,4,5,6),(22,2,1,22),(26,1,1,25),(27,12,1,18),(27,20,1,15)]),
 'Jude 6 messengers did not keep their own arche, left dwelling, kept in enduring bonds beneath gloom until great-day judgment. 7 like manner to these (toutois), sexual boundary transgression of cities, nearest masculine plural antecedent angels supports comparison, not necessarily identical offense. 8 repudiation of lordship/reviling glories. 2 Pet 2:4 angels having sinned, Nestle σειροῖς ζόφου pits of gloom, tartaroō, reserved for judgment; 2:5 ancient world Flood then 2:6 Sodom. 1 Pet 3:19–20 spirits in prison formerly disobedient in Noah days; 3:22 angels/authorities subject; not explicitly same identity. Jude names Korah separately in v11; Num 16:9 Swete service language contains no angelos, 16:33 Hades not Tartarus, 16:35 distinct fire judgment.',
 'Heavenly transgression is stronger unmarked contextual candidate for Jude/Peter; historical Watchers reception strengthens Genesis link but identification and nature of specific sin remain open. Korah parallel is thematic but lacks lexical naming and sexual offense; chronology of Peter’s sequence disfavors identity; do not claim all 250 swallowed. Alternative heavenly overreach/blasphemy must be weighed (Jude 8, 2 Pet 2:10–11). Enoch 1:9 direct Jude 14–15 parallel, chapters 6/10 confinement and 15 describes immortal nonmarrying watchers transgressing (historical reception, not axiom). Do not import extra Enoch genealogy or a timetable.'),
('adversary',H('Gen.3.1-24 Gen.4.7-8 Num.22.21-35 1Sam.29.3-5 2Sam.19.21-24 1Kgs.5.17-19 1Kgs.11.14-25 Job.1.6-22 Job.2.1-10 Ps.109.1-8 Zech.3.1-10 1Chr.21.1-4 2Sam.24.1-4 Isa.14.4-21 Ezek.28.1-19')+S('04-num.tsv:22:21-35 09-1kgdms.tsv:29:3-5 10-2kgdms.tsv:19:21-24 10-2kgdms.tsv:24:1-4 13-1chr.tsv:21:1-4 30-job.tsv:1:6-12 30-job.tsv:2:1-7 45-zech.tsv:3:1-10 25-ps.tsv:108:1-8 47-isa.tsv:14:4-21 52-ezek.tsv:28:1-19')+G([(1,4,1,11),(1,12,22,32),(1,16,21,28),(2,8,31,38),(3,4,1,13),(3,10,17,24),(3,22,1,6),(3,22,31,34),(4,6,66,71),(4,8,31,47),(4,13,21,30),(5,5,1,11),(5,13,8,12),(6,16,17,20),(8,11,12,15),(8,12,6,10),(10,6,10,20),(26,1,9,11),(27,12,1,18),(27,20,1,15)]),
 'H7854 27 tokens in 23 verses: YHWH messenger adversary to Balaam, human opponents, the adversary in Job/Zech with definite article, and articleless 1 Chr 21:1/Ps 109:6; H7853 verbal opposition. 2 Sam 24:1 divine anger/incitement vs 1 Chr 21:1 adversary incites, neither erased. Peter addressed Satan (Matt 16:23), Judas diabolos (John 6:70–71), human slanderers plural, Job narrative dialogue, wilderness dialogue, Luke 22/John 13, Eph 6 beyond flesh/blood, Revelation dragon/Satan/Devil/ancient serpent imagery. Isaiah 14 addresses Babylon king, Ezek 28 Tyre ruler/king; no satan lexeme; Rev 12 visionary narrative with child enthronement and war, Rev 20 binding/release separately.',
 'A role word can describe righteous, human or accusatory adversaries; no single fixed ontology follows from the word. Personal adversarial-actor language is positive and cannot be reduced by lexical role alone; exclusive internal-personification theory must explain narrative dialogue, sending/accusing and beyond flesh/blood. Conversely one universal fallen angel and precreation fall not stated by every usage, no explicit Jude/2 Peter/Satan identity. Rev 12/20 expressly associate ancient serpent; Genesis 3 has serpent but no H7854 or devil name. Preserve association without retroactively inserting proper noun or date.'),
('accountability',H('Gen.3.1-24 Gen.4.7-8 Gen.6.5 Gen.6.11-13 Gen.8.21 Jer.17.9-10 Ezek.18.20-32')+S('01-gen.tsv:3:1-24 01-gen.tsv:6:5-13')+G([(2,7,20,23),(5,5,1,11),(6,5,12,21),(6,6,1,23),(6,7,14,25),(6,8,1,17),(7,15,20,28),(7,15,42,57),(19,2,5,18),(20,1,12,18),(23,3,1,18),(23,1,5,10),(10,4,25,27)]),
 'Genesis serpent deceives; woman and man choose; sin crouches in Gen 4:7; human heart inclination Gen 6:5/8:21; Mark 7 evil proceeds from heart; James 1 each drawn by own desire, temptation matures into sin/death; Acts 5 Satan fills heart and Ananias himself conceives deception. Rom 5 one man/death through sin; Rom 6 sin wages death; Rom 7 sin dwells, wars; Heb 2:14 same katargeō as Rom 6:6 with different objects; 1 John 3 Son appeared to dissolve works of devil; Cain example. 1 Cor 15 death ultimately abolished.',
 'Real external temptation and real human accountability are compatible. Sin personified, adversary roles and death-power linked in Messiah’s victory; identity of sin and devil not derived solely from shared outcome or lexical verb. Heb 2:14–18 incarnation, death, liberation and Abraham offspring; resurrection-secured life not prior moral status by default.'),
('demon_boundary',H('Deut.32.17-18 Ps.106.35-39 Gen.6.4')+S('05-deut.tsv:32:17-18')+G([(1,8,28,34),(1,12,22,32),(3,10,17,24),(7,10,14,22),(20,2,19,19),(27,9,1,11)]),
 'Deut 32:17 and Ps 106:37 shedim in worship polemic; 1 Cor 10:20–21 daimonia sacrifices; Gospel deliverance narratives and James 2:19 demons believe/tremble. Enoch 15:8–11 genealogy of evil spirits from giants is historical external reception, not a direct canonical identification.',
 'Do not equate daimonion, diabolos, Satan, angels, and Nephilim as a single category. No canonical bridge establishes hybrid-offspring demon genealogy or equates confined messengers with free demonic agents. Avoid modern diagnosis on the basis of ancient narrative.'),
('messiah',H('Gen.3.15 Gen.5.1-3 Gen.6.2 Exod.4.21-23 Hos.11.1-4 2Sam.7.12-16 Ps.2.7 Ps.89.26-30')+G([(3,20,34,36),(4,1,10,14),(6,8,12,39),(6,9,3,9),(7,15,20,28),(7,15,42,57),(9,3,23,29),(9,4,1,7),(19,1,1,14),(19,2,5,18),(19,7,15,17),(22,1,3,11),(23,3,1,18),(23,5,16,21)]),
 'Israel son, royal Davidic heir, Jesus distinguished above messengers Heb 1, shares flesh and blood and saves Abraham offspring Heb 2, no longer subject to death; believers children through spirit/adoption and co-heirs Rom 8, Gal 3–4; worthy raised sons of God equal to angels in deathless nonmarrying state Luke 20. 1 John 3 begetting and moral transformation. Related conditions, not uniform species or innate divinity.',
 'Do not conflate created heavenly messenger, royal heir, Messiah as uniquely designated Son, human image, adoption, resurrection state and moral abiding. No automatic inference that all divine sons share all attributes, or that human sons of God never sin. Preserve resurrection promise, actual deathlessness, conformity to divine life and moral state.')
]
def read_sources():
 reg=jcs.read(D+'registry.json')
 for fn,pin in reg['file_sha256'].items():assert sha(D+fn)==pin,(fn,'pin')
 hsrc=D+'hebrew-selected.xml';gsrc=D+'greek-selected.txt';ssrc=D+'swete-selected.tsv';w={};hebrew={}
 bm={r:b for b in reg['hebrew']['scanned_books'] for r in b['selected']}
 for v in ET.parse(ROOT/hsrc).getroot().iter(NS+'verse'):
  r=v.get('osisID');assert r in bm and r not in w;words=[{'id':x.get('id'),'lemma':x.get('lemma'),'morph':x.get('morph'),'raw':x.text or ''} for x in v.findall(NS+'w')];hebrew[r]=words
  text=' '.join(x['raw'].replace('/','') for x in words)
  w[r]={'edition':'OSHB WLC','text':text,'source':hsrc,'parent_git_blob_sha1':bm[r]['sha'],'token_ids':[x['id'] for x in words],'source_notes':len(v.findall(NS+'note'))}
 assert set(bm)==set(w)
 greek={}
 for line in (ROOT/gsrc).read_text().splitlines():
  r,t=line.split(' ',1);assert r not in w;greek[r]=t;w[r]={'edition':'Nestle 1904','text':t,'source':gsrc,'parent_git_blob_sha1':reg['greek']['sha']}
 assert len(greek)==reg['greek']['selected']
 sm={b['file']:b for b in reg['swete']['books']}
 for x in csv.DictReader((ROOT/ssrc).read_text().splitlines(),delimiter='\t'):
  r='Swete:'+x['file']+'.'+x['chapter']+'.'+x['verse'];assert r not in w;w[r]={'edition':'Swete','text':x['text'],'source':ssrc,'parent_git_blob_sha1':sm[x['file']]['sha']}
 assert len(w)==reg['hebrew']['selected']+reg['greek']['selected']+reg['swete']['rows']
 return reg,w,hebrew,greek
def lexeme(w):
 return w['lemma'].split('/')[-1].split()[0]
def normalized(t):
 return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('ς','σ')
def inventory(reg,hebrew,greek):
 hits={l:[] for l in ['7853','7854','5303']};adj=[]
 for r,q in hebrew.items():
  for x in q:
   l=lexeme(x)
   if l in hits:hits[l].append({'reference':r,**x,'definite_article':'d' in x['lemma'].split('/')[:-1]})
  for a,b in zip(q,q[1:]):
   if lexeme(a) in ('1121','1247') and lexeme(b) in ('430','410','5945','3068','426','424'):
    # Explicit excludes adjacent suffix/predicate false matches, not syntax inferred solely by tags.
    lane='candidate_construct'
    if r in ('Deut.8.5','Judg.17.2'):lane='not_construct_pair_suffix_or_predicate'
    elif r in ('Gen.6.2','Gen.6.4','Job.1.6','Job.2.1'):lane='exact_definite_benei_ha_elohim'
    elif r=='Job.38.7':lane='benei_elohim_without_article'
    elif r=='Dan.3.25':lane='aramaic_royal_speech'
    else:lane='related_divine_son_phrase'
    adj.append({'reference':r,'first':a,'next':b,'lane':lane})
 # Confirm candidate-hit coverage from scanned provider metadata, no false completeness for unretained raw books.
 declared={r for b in reg['hebrew']['scanned_books'] for r in b['candidate_hits']};actual={x['reference'] for rr in hits.values() for x in rr}|{x['reference'] for x in adj}
 assert actual==declared,(actual^declared)
 assert {k:len(v) for k,v in hits.items()}=={'7853':6,'7854':27,'5303':3}
 assert len(adj)==12;assert sum(x['lane']=='exact_definite_benei_ha_elohim' for x in adj)==4
 # Role by source context, all noun rows.
 def adversary_role(r):
  if r.startswith('Num.22.'):return 'YHWH messenger, righteous opposition'
  if r.startswith(('1Sam.','2Sam.','1Kgs.')):return 'human opponent or absence of opponent'
  if r.startswith(('Job.','Zech.')):return 'definite adversary, narrative/vision of accusation'
  if r=='1Chr.21.1':return 'articleless adversary, incitement; identity open'
  if r=='Ps.109.6':return 'adversary/accuser in petition'
  raise ValueError(r)
 for x in hits['7854']:x['role']=adversary_role(x['reference'])
 for x in hits['5303']:x['role']='Nephilim narrated label' if x['reference'].startswith('Gen.') else 'Nephilim in spies’ reported speech'
 # Accent-normalized surface forms. All hits in projection match full scan receipt exactly.
 actualg={}
 for r,t in greek.items():
  words=re.findall(r'[^\W\d_]+',normalized(t),re.UNICODE);h={k:[x for x in words if x in f] for k,f in reg['greek']['forms'].items()};h={k:v for k,v in h.items() if v}
  if h:actualg[r]=h
 assert actualg==reg['greek']['hits']
 counts={k:sum(len(v.get(k,[])) for v in actualg.values()) for k in reg['greek']['forms']}
 assert counts=={'satan':36,'devil':37,'angel':176,'archangel':2,'equal_to_angels':1}
 return {'hebrew':hits,'adjacent_son_divine_pairs':adj,'greek_surface_forms':actualg,'greek_counts':counts,'scope':'Complete pinned source scan receipt; exact projected matches reproducible, no exhaustive semantic synonym survey. Greek surface forms are not independent morphological lemmatization.'}
def finite():
 # Conditional logic only; no source interpretation declared true.
 bits=lambda n:itertools.product((False,True),repeat=n)
 # actual sin, actual death, deathlessness, universal own-death consequence
 mortality=[dict(zip(('sin','death','deathless','sin_necessarily_death'),x)) for x in bits(4) if not(x[2] and x[1]) and not(x[0] and x[3] and not x[1])]
 assert any(x['sin'] and x['deathless'] for x in mortality) and not any(x['sin'] and x['deathless'] and x['sin_necessarily_death'] for x in mortality)
 # present obedience vs modal inability, no claim about earlier state
 history=[dict(zip(('now_obeys','past_sin','always_impeccable'),x)) for x in bits(3) if not(x[1] and x[2])]
 assert any(x['now_obeys'] and x['past_sin'] for x in history)
 # equality in deathlessness and marriage is not equality of moral modality or species
 equality=[dict(zip(('equal_deathlessness','equal_nonmarriage','equal_impeccability','same_species'),x)) for x in bits(4) if x[0] and x[1]]
 assert len(equality)==4
 # source says not marry; literal historical violation can coexist with a rule if rule normative
 marriage=[dict(zip(('nonmarriage_rule','married','rule_absolute_in_scope','same_scope'),x)) for x in bits(4) if not all(x)]
 assert any(x['nonmarriage_rule'] and x['married'] and not x['rule_absolute_in_scope'] for x in marriage)
 # role and source identity not forced by shared noun; identity requires an added bridge.
 identity=[dict(zip(('shared_word','same_individual','same_identity_bridge'),x)) for x in bits(3) if x[0] and (not x[2] or x[1])]
 assert any(not x['same_individual'] for x in identity)
 accountability=[dict(zip(('external_temptation','own_desire','culpable_choice'),x)) for x in bits(3) if x[1] and x[2]]
 assert len(accountability)==2
 # Both projects defeat unlicensed identification by matched conditional obligations.
 return {'tested_states':16+8+16+16+8+8,'mortality':mortality,'history':history,'resurrection_comparison':equality,'nonmarriage_scope':marriage,'shared_word_identity':identity,'accountability':accountability,'scope':'Countermodels under explicitly stated Boolean relations; they do not prove which bridge is biblical.'}
def generate():
 c=jcs.corpus();base={q['verse']:q for q in jcs.validate(c)}
 prior=jcs.read(ca.OUT);assert prior==ca.gen()
 old=jcs.read(tc.P);olddec={x['reference']:x for x in old['decisions']};ad={x['reference']:x for x in prior['decisions']};inherit={x['reference']:x for x in jcs.read('evidence/genesis-reconciliation.json')['patches']}
 before={r:(ad[r]['after'] if r in ad else olddec[r]['after'] if r in olddec else inherit[r]['after'] if r in inherit else q['candidate']) for r,q in base.items()}
 assert all(jcs.digest(t)==prior['candidate_hashes'][r] for r,t in before.items())
 reg,w,heb,greek=read_sources();external=set(w);inv=inventory(reg,heb,greek)
 # Compare exact retained edition projections from prior checkpoint; no conflation of versification.
 overlaps=sorted(set(w)&set(prior['witnesses']))
 for r in overlaps:assert w[r]['text']==prior['witnesses'][r]['text'],(r,w[r]['text'],prior['witnesses'][r]['text'])
 swg={x['chapter']+'.'+x['verse']:x['text'] for x in csv.DictReader((ROOT/tc.SW).read_text().splitlines(),delimiter='\t')}
 groups=[];used=set()
 for name,refs,anchor,limit in GROUPS:
  rr=list(dict.fromkeys(refs))
  for r in refs:
   if r.startswith('Gen.'):
    assert r in c
    text=' '.join(t['display'] for t in c[r]['tokens'])
    if r in w:assert w[r]['text']==text
    else:w[r]={'edition':'OSHB WLC Genesis','source':'sources/oshb/Gen.xml','text':text,'token_ids':[t['id'] for t in c[r]['tokens']]}
    native=tc.native(r);sw='Swete:01-gen.tsv.'+native
    if sw in w:assert w[sw]['text']==swg[native]
    else:w[sw]={'edition':'Swete Genesis','source':tc.SW,'text':swg[native]}
    if sw not in rr:rr.append(sw)
  assert not(set(rr)-set(w)),(name,sorted(set(rr)-set(w)))
  used.update(rr);groups.append({'id':name,'references':rr,'observations':anchor,'adverse_and_boundary':limit})
 gd={g['id']:g for g in groups};dec={};after=before.copy()
 for x in csv.DictReader((ROOT/(D+'decisions.tsv')).read_text().splitlines(),delimiter='\t'):
  r='Gen.'+x['reference'];names=x['group'].split();assert all(n in gd for n in names) and any(r in gd[n]['references'] for n in names),(r,names)
  assert r not in dec and x['status'] in ('P','O')
  t=before[r]
  if x['old_span']:assert t.count(x['old_span'])==1 and x['new_span'];t=t.replace(x['old_span'],x['new_span'])
  else:assert not x['new_span']
  dec[r]={'reference':r,'before':before[r],'before_sha256':jcs.digest(before[r]),'after':t,'after_sha256':jcs.digest(t),'wording':'context_preferred' if x['status']=='P' else 'bounded_open','groups':names,'basis':x['basis'],'alternative':x['alternative'],'reopen':x['reopen'],'release':'BLOCKED'}
  after[r]=t
 # Only use verse source coordinates and hashes in ledger; actual text preserved in selected projections.
 witnesses={r:{**{k:v for k,v in q.items() if k!='text'},'text_sha256':jcs.digest(q['text'])} for r,q in sorted(w.items())}
 rec=jcs.read(D+'reception-witnesses.json')
 return {'schema_version':1,'scope':'Focused synthesis plus full pinned lexical scan. Source comparison not full manuscript collation or human approval; interpretation and wording separate.','pins':{'registry_sha256':sha(D+'registry.json'),'prior_036_sha256':sha(ca.OUT),'decisions_sha256':sha(D+'decisions.tsv'),'reception_witnesses_sha256':sha(D+'reception-witnesses.json')},'metrics':{'groups':len(groups),'diagnostic_witnesses':len(used),'selected_external_witnesses':len(external),'inventory_or_context_not_explicitly_group_used':len(external-used),'exact_prior_overlap':len(overlaps),'hebrew_books_scanned':len(reg['hebrew']['scanned_books']),'hebrew_verse_elements_scanned':reg['hebrew']['scanned_verse_elements'],'greek_verse_rows_scanned':reg['greek']['scanned'],'reviewed_genesis_verses':len(dec),'wording_preferred':sum(x['wording']=='context_preferred' for x in dec.values()),'bounded_open':sum(x['wording']=='bounded_open' for x in dec.values()),'new_revisions':sum(after[r]!=before[r] for r in after),'release_blocked':len(jcs.release_errors(list(base.values())))},'source_inventory':inv,'groups':groups,'witnesses':witnesses,'additional_inventory_or_context':sorted(external-used),'reception':rec,'conditional_models':finite(),'decisions':list(dec.values()),'candidate_hashes':{r:jcs.digest(t) for r,t in after.items()},'release':'BLOCKED','human_approved':0}
def render(d):
 prior=(ROOT/ca.PREVIEW).read_text();dec={x['reference']:x for x in d['decisions']};out=[];ch=None
 for line in prior.splitlines():
  if line.startswith('**Checkpoint 036:'):line='**Checkpoint 037: sonship, angelic judgment and adversarial agency overlay, provisional.**'
  if line.startswith('All fifty chapters;'):line='All fifty chapters preserved. †/‡ indicate earlier contextual preferences/open decisions; § marks focused creation-agency decisions; ¶ marks sonship/adversary review, not approval or settlement of every ambiguity. All verses release-blocked.'
  m=re.fullmatch(r'## Genesis (\d+)',line)
  if m:ch=m[1]
  m=re.match(r'^\*\*(\d+)([†‡§]*)\*\* (.*)$',line)
  if m:
   r=f'Gen.{ch}.{m[1]}';x=dec.get(r);t=m[3]
   if x:assert t==x['before'];t=x['after'];line=f'**{m[1]}{m[2]}¶** {t}'
   assert jcs.digest(t)==d['candidate_hashes'][r]
  out.append(line)
 return '\n'.join(out)+'\n'
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args();d=generate();t=render(d)
 if a.write:(ROOT/OUT).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(t)
 else:assert jcs.read(OUT)==d and (ROOT/PREVIEW).read_text()==t
 print(json.dumps(d['metrics'],indent=2))
