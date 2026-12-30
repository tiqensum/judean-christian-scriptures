#!/usr/bin/env python3
"""Checkpoint 032: distinguish scope, differentiated responsibility, adjudication
and immortality. The finite constraints are conditional, not text axioms."""
import argparse, itertools, json, re
import jcs, inheritance_life_judgment as prior
ROOT=jcs.ROOT
SRC='sources/accountability/greek-selected.txt'
REG='sources/accountability/registry.json'
SPANS=[(1,11,20,24),(1,25,31,46),(3,12,35,48),(3,20,34,38),
 (4,5,19,30),(4,9,39,41),(4,12,44,50),(4,15,18,25),
 (5,17,22,31),(5,24,14,16),(6,1,18,23),(6,2,1,16),(6,3,19,26),
 (6,6,20,23),(7,15,20,28),(7,15,42,58),(8,5,1,10),(13,4,13,18),
 (19,10,26,31),(21,4,3,6),(27,20,4,15)]
def span(b,c,a,z):return [f'{b:02}.{c:02}.{v:02}' for v in range(a,z+1)]
def combined(*parts):return [r for p in parts for r in (span(*p) if isinstance(p,tuple) else p.split())]
# Deliberately distinguish passage contexts, not just word identities.
GROUPS=[
 ('knowledge_and_stewardship', combined((3,12,35,48),(19,10,26,31)),
  'Luke 12 contrasts the knowing disobedient servant with the unknowing servant who nevertheless does things deserving blows; more entrusted, more required. Heb 10 describes willful sin after receiving knowledge, and greater punishment.',
  'Extent of entrusted knowledge aggravates accountability; ignorance of a particular instruction is not universal immunity from penalty. Luke addresses servants within a household scenario, not an explicit census of resurrected dead.',
  'A narrow resurrection-summons model can distinguish household disciplinary responsibility from resurrection eligibility. Conversely the passage cannot establish that ignorance excludes any judgment. Do not assign degrees of punishment numerically from the model.',
  'Demonstrate the mapping from servant and knowledge to candidate resurrection population before imposing an eligibility threshold.'),
 ('sodom_and_comparative_judgment', combined('Gen.18.23 Gen.18.25 Gen.19.24 Gen.19.25 Gen.19.29',(1,11,20,24)),
  'Abraham distinguishes righteous from wicked in asking the Judge of all the earth to do justice; Genesis narrates Sodom’s destruction. Jesus contrasts cities’ responses to mighty works and says Tyre, Sidon and the land of Sodom will have a more tolerable day of judgment.',
  'Judgment language reaches beyond hearers of Jesus in his ministry; comparative exposure matters. Prior historical destruction and later day of judgment must not be equated.',
  'The unit addressed can be a city or land, with representative or corporate rhetoric; the text does not explicitly state every historic individual of Sodom will be bodily raised. The restricted gospel-hearer-only theory needs an account of these older cities.',
  'Resolve corporate/person scope and day correspondence rather than asserting a list of historical individuals from city names.'),
 ('conscience_beyond_written_law', combined((6,1,18,23),(6,2,1,16)),
  'Romans 1 describes divine evidence and suppression; Romans 2 says sinners without law perish without law, sinners in law are judged through law; Gentiles may do things of law, conscience and thoughts accuse or defend, and God judges human secrets through Christ.',
  'Written-law possession is not an exhaustive criterion for accountability. Distinguish Mosaic law, knowledge of God, conscience, particular revelation and gospel reception. Impartial judgment and individual deeds are explicit.',
  'Without-law perish does not specify whether death is first death, final adverse outcome or a mechanism involving resurrection. Conscience may accuse or defend; it does not itself prove every conscience-holder is summoned or finally saved.',
  'A revealed-will-and-called threshold must explain Romans without silently redefining written law or conscience; a universal summons needs an independent population bridge.'),
 ('revelation_increases_responsibility', combined((4,9,39,41),(4,15,18,25),(4,12,44,50),(5,17,22,31)),
  'Jesus contrasts blindness and claimed sight, and speech/works with absence of excuse; rejected words judge on the last day. Acts says God overlooked times of ignorance, now commands all everywhere to repent, and set a day to judge the inhabited world through the appointed risen man.',
  'Receipt and rejection of revelation matter; the universal command and world judgment cannot be narrowed to a community merely by assertion. Earlier ignorance was overlooked, not characterized here as universal sinlessness.',
  'John 9 and 15 use context-specific counterfactual sin language; reading it as absolute sinlessness for all uninformed humans conflicts with Romans 1–3. Acts 17 does not say all historical individuals heard the command or will be raised at one event.',
  'Keep claim-specific culpability, past divine forbearance, instructed obedience and bodily summons separately typed.'),
 ('john_summons_domains',combined('Dan.12.2',(4,5,19,30),(5,24,14,16),(7,15,20,28)),
  'Daniel has many sleepers awakening to two outcomes. John 5:25 says hour coming and now is; 5:28 says hour coming when all in tombs hear; 5:29 differentiates life and judgment. Acts 24 expects resurrection of just and unjust; Paul names Christ’s own at his coming.',
  'The explicit universal in John 5:28 ranges over those in tombs, not a specified subset of hearers of gospel. Many describes plurality, not logically only some. John 5:25 and 5:28 have distinct temporal phrasing; their referent identity is a separate question.',
  'Universal bodily-dead coverage may be the natural tomb idiom, but the bridge to every dead person at one event remains to be shown. Restricted appearance needs positive textual support for tomb-domain limitation, not a definitional substitution. A strictly universal total event must account for later raising populations.',
  'Resolve domain coverage, physical-entombment idiom and event identity; never use burial circumstances or a human roster as an eligibility rule.'),
 ('krisis_and_tribunal',combined((4,5,19,30),(8,5,1,10),(4,12,44,50)),
  'John 5:22,27 ascribes judgment authority to the Son; 5:24 says the hearing/believing person does not come into krisis; 5:29 contrasts resurrection of life and krisis. 2 Cor 5:10 says all of us must be manifested before Christ’s bema to receive according to deeds.',
  'In John 5:29 adverse judgment is contextually favored by contrast with life; in 5:24 no adverse judgment can harmonize with appearing before the tribunal, if the subjects overlap. Preserve the word judgment in the source-facing translation with sense note rather than mechanically replace every krisis by condemnation.',
  'No judicial appearance remains a possible 5:24 interpretation if contexts, people or events differ. Neither all-us nor hear-and-believe is proven coextensive; later perseverance is not overridden by a bare present-tense predicate.',
  'Check the lexical range and identity of people and occasions; retain juridical appearance, adjudication and adverse verdict as three predicates.'),
 ('justification_and_deeds',combined((6,2,6,16),(6,3,19,26),(6,6,20,23),(8,5,10,10),(27,20,11,15)),
  'Romans 2 says according to deeds and seeking incorruption; Romans 3 asserts freely justified by grace through redemption in Christ, and Romans 6 contrasts sin’s wages with God’s gift of eternal life. Revelation describes books and deed judgment plus life book.',
  'Ground of justification, evidence of response, verdict and life as gift are not equivalent relations. Both deed-account and grace clauses must remain true in a model.',
  'The place of good works in adjudication, perseverance and relation to justification cannot be made equivalent to merit merely from according-to-deeds. Conversely grace cannot erase the explicit judgment and ethical contrasts.',
  'Model entitlement ground and evidential response separately in the subsequent atonement study; do not approve a soteriology from this pass.'),
 ('immortality_qualified',combined((3,20,34,38),(7,15,42,58),(27,20,4,6)),
  'Luke 20 speaks of those counted worthy to attain that age and resurrection: they cannot die any more. Paul says resurrection is in incorruption, dead raised incorruptible, living changed, mortal puts on immortality. Revelation first resurrection participants are beyond second-death authority.',
  'Deathlessness is attributed to qualified recipients or the stated transformation, not to raising as an unqualified event. There is a distinction between ordinary bodily life and incorruptible life.',
  'Do not force every raising to be mortal revival; do not infer every raised human is granted immortality simply because Paul speaks of incorruptible raising. Luke’s worthiness clause qualifies its domain.',
  'Map recipient sets and distinguish incorruption, immortality and second-death immunity; the local alignment does not prove identity of every group.'),
 ('time_and_event_granularity',combined((7,15,20,28),(7,15,42,58),(13,4,13,18),(8,5,10,10),(27,20,4,15)),
  'Paul places Christ first, his own at coming, then the end; dead in Christ precede gathering of living in 1 Thess 4. Revelation describes first resurrection, rest of dead, subsequent judgment. 1 Cor 15:52 says the dead shall be raised incorruptible.',
  'Same-recipient strict emergence < verdict < grant conflicts with incorruption-at-that-emergence if grant is the transition to incorruption. Co-temporal verdict/grant or prior verdict is mathematically possible; a phased reading needs separate emergence and completion event referents.',
  'A distinct phase might comport with a staged theory, but is not supplied by ordering symbols. Paul’s first and then are relative to the specified groups/actions, not automatically a chronological map of every judgment.',
  'No elapsed time, global chronology, or exact first-resurrection population assigned. Test phase semantics, not a change to the translation of egerthesontai aphthartoi.'),
 ('universal_and_segmented_judgment',combined((1,25,31,46),(21,4,3,6),(27,20,4,15),(5,17,30,31)),
  'Matthew’s Son of Man gathers all nations, separates groups and names enduring life and punishment. 1 Peter speaks of account to judge living and dead, gospel preached even to dead. Revelation depicts dead from sea, death and Hades, and individualized judgment.',
  'These expansive terms weigh against casual restriction of final judgment. Nations, living/dead and sea/death/Hades are different domains; first and later events cannot simply be collapsed.',
  'Matt 25 may be collective-nations imagery with individual separation; 1 Pet 4:6 leaves open whether dead at preaching or at reference time; Revelation may involve visions and distinct phases. Neither unified literal census nor a named theological restriction follows automatically.',
  'Test event-specific and overall coverage separately, and retain 1 Pet 4:6 timing and Revelation textual-variant questions for full collation.')
]
PROBES={
 'Gen.18.25':'השפט כל הארץ לא יעשה משפט',
 'Dan.12.2':'ורבים מישני אדמת עפר יקיצו',
 '01.11.22':'ἀνεκτότερον ἔσται ἐν ἡμέρᾳ κρίσεως','01.11.24':'γῇ Σοδόμων ἀνεκτότερον',
 '01.25.32':'πάντα τὰ ἔθνη','01.25.46':'κόλασιν αἰώνιον',
 '03.12.47':'ὁ γνοὺς τὸ θέλημα','03.12.48':'ὁ δὲ μὴ γνοὺς',
 '03.20.35':'οἱ δὲ καταξιωθέντες','03.20.36':'οὐδὲ γὰρ ἀποθανεῖν ἔτι δύνανται',
 '04.05.22':'τὴν κρίσιν πᾶσαν','04.05.24':'εἰς κρίσιν οὐκ ἔρχεται',
 '04.05.25':'ἔρχεται ὥρα καὶ νῦν ἐστιν','04.05.27':'κρίσιν ποιεῖν',
 '04.05.28':'πάντες οἱ ἐν τοῖς μνημείοις','04.05.29':'ἀνάστασιν κρίσεως',
 '04.09.41':'ἡ ἁμαρτία ὑμῶν μένει','04.12.48':'κρινεῖ αὐτὸν ἐν τῇ ἐσχάτῃ ἡμέρᾳ',
 '04.15.22':'πρόφασιν οὐκ ἔχουσιν','04.15.24':'ἁμαρτίαν οὐκ εἴχοσαν',
 '05.17.30':'πάντας πανταχοῦ μετανοεῖν','05.17.31':'κρίνειν τὴν οἰκουμένην',
 '05.24.15':'δικαίων τε καὶ ἀδίκων','06.02.06':'κατὰ τὰ ἔργα αὐτοῦ',
 '06.02.07':'ἀφθαρσίαν ζητοῦσιν','06.02.11':'οὐ γάρ ἐστιν προσωπολημψία',
 '06.02.12':'ἀνόμως καὶ ἀπολοῦνται','06.02.14':'μὴ νόμον ἔχοντα',
 '06.02.15':'τῆς συνειδήσεως','06.02.16':'κρίνει ὁ Θεὸς τὰ κρυπτὰ',
 '06.03.24':'δικαιούμενοι δωρεὰν','06.06.23':'τὸ δὲ χάρισμα τοῦ Θεοῦ',
 '07.15.23':'οἱ τοῦ Χριστοῦ','07.15.42':'ἐγείρεται ἐν ἀφθαρσίᾳ',
 '07.15.52':'οἱ νεκροὶ ἐγερθήσονται ἄφθαρτοι','07.15.53':'ἐνδύσασθαι ἀθανασίαν',
 '08.05.10':'πάντας ἡμᾶς φανερωθῆναι','13.04.16':'ἀναστήσονται πρῶτον',
 '19.10.26':'τὴν ἐπίγνωσιν τῆς ἀληθείας','19.10.29':'χείρονος ἀξιωθήσεται τιμωρίας',
 '21.04.05':'κρῖναι ζῶντας καὶ νεκρούς','21.04.06':'νεκροῖς εὐηγγελίσθη',
 '27.20.05':'οἱ λοιποὶ τῶν νεκρῶν','27.20.06':'ὁ δεύτερος θάνατος οὐκ ἔχει ἐξουσίαν',
 '27.20.12':'κατὰ τὰ ἔργα αὐτῶν','27.20.13':'ἔδωκεν ἡ θάλασσα τοὺς νεκρούς',
 '27.20.15':'τῇ βίβλῳ τῆς ζωῆς'}
def sources():
 reg=jcs.read(REG); old=prior.load_witnesses(); selected={}
 assert reg['source_blob_sha']==jcs.read('sources/anthropology/registry.json')['greek']['blob_sha']
 assert reg['revision']==jcs.read('sources/anthropology/registry.json')['greek']['revision']
 digest=prior.sha(SRC);assert digest==reg['projection_sha256']
 for line in (ROOT/SRC).read_text(encoding='utf-8').splitlines():
  ref,t=line.split(' ',1); assert ref not in selected
  selected[ref]={'reference':ref,'source_path':SRC,'source_sha256':digest,'edition':'Nestle 1904 verse projection','text':t,'text_sha256':jcs.digest(t)}
 expected=sorted(set(combined(*SPANS)))
 assert list(selected)==expected==reg['selection']
 overlaps=set(selected)&set(old)
 for ref in overlaps:assert selected[ref]['text']==old[ref]['text'],ref
 return {**old,**selected},len(overlaps),len(selected)
def finite():
 # Stipulated dead subject without explicit revelation. John-domain anchor T=>R.
 bnames=('all_dead_in_tomb_domain','raising_requires_accountability','accountability_requires_explicit_revelation')
 tnames=('in_tomb_domain','raised','accountable')
 allbits=list(itertools.product((False,True),repeat=3));rows=[]
 for b in allbits:
  u,a,k=b;vs=[]
  for t in allbits:
   d,r,q=t
   if (not d or r) and (not u or d) and (not a or not r or q) and (not k or not q):vs.append(dict(zip(tnames,t)))
  assert (not vs)==all(b)
  rows.append({'bridges':dict(zip(bnames,b)),'viable_states':vs,'conflict':not vs})
 # Same-event chronology only: rank order sufficient for these relational constraints.
 rank=list(itertools.product(range(3),repeat=3));time_rows=[]
 for b in allbits:
  rv,vg,gr=b
  valid=[t for t in rank if (not rv or t[0]<t[1]) and (not vg or t[1]<t[2]) and (not gr or t[2]<=t[0])]
  assert (not valid)==all(b)
  time_rows.append({'constraints':dict(zip(('raising_before_verdict','verdict_before_grant','grant_no_later_than_same_raising'),b)),
                    'viable':len(valid),'example':list(valid[0]) if valid else None,'conflict':not valid})
 # If the person is both a John hearer/believer and part of the tribunal cohort.
 hearing=[{'appears':p,'adverse':a,'tribunal':p,'no_adverse':not a,'no_appearance':not p} for p,a in itertools.product((False,True),repeat=2)]
 assert sum(t['tribunal'] and t['no_adverse'] for t in hearing)==1
 assert sum(t['tribunal'] and t['no_appearance'] for t in hearing)==0
 return {'scope':{'anchor':'Dead person stipulated, no explicit revelation; John tomb-domain inclusion entails raising. No source identifies this constructed person.',
                  'bridge_sets':8,'trial_states':8,'evaluations':64,'inconsistent_sets':1,'rows':rows},
         'time':{'anchor':'Same recipient and same raising/grant referents, ranks are ordinal only; grant constitutes receipt of incorruption.',
                 'constraint_sets':8,'rank_assignments':27,'evaluations':216,'inconsistent_sets':1,'rows':time_rows,
                 'phased_countermodel':{'emergence':0,'verdict':1,'grant':2,'completed_raising':2}},
         'hearing':{'anchor':'Only for subject common to believer and tribunal populations. Apparent conflict disappears under adverse-verdict interpretation, not proof of common scope or unique lexical reading.',
                    'states':hearing},
         'knowledge_control':{'anchor':'Luke 12 servant cases. Ranks 0/1/2 schematic, not stripes counts or eschatological fate.',
                              'cases':[{'knows':k,'wrong':w,'penalty_rank':(2 if k else 1) if w else 0} for k,w in itertools.product((False,True),repeat=2)]}}
def generate():
 w,overlap,selected=sources();gs=[];refs=set();seen=set()
 for name,rr,direct,pref,adverse,reopen in GROUPS:
  assert len(rr)==len(set(rr)),name
  ws=[]
  for r in rr:
   row=dict(w[r]);refs.add(r)
   if r in PROBES:
    q=PROBES[r];assert prior.norm(q) in prior.norm(row['text']),(r,q,row['text'])
    row['diagnostic_substring']=q;seen.add(r)
   ws.append(row)
  gs.append({'id':name,'direct_observation':direct,'bounded_resolution':pref,'adverse_and_alternative':adverse,'reopening_test':reopen,'witnesses':ws,'status':'BOUNDED_OPEN'})
 assert seen==set(PROBES)
 assert all(f'{b:02}.{c:02}.{v:02}' in refs for b,c,a,z in SPANS for v in range(a,z+1))
 return {'checkpoint':'032','basis':'Pinned public-domain Nestle 1904 verse rows and prior WLC/OSHB Hebrew. Greek selection is not a new manuscript collation.',
  'prior_evidence_sha256':prior.sha('evidence/inheritance-life-judgment.json'),
  'source_selection':{'greek_rows':selected,'same_edition_overlap_exact':overlap,'new_relative_to_prior_source_loader':selected-overlap},
  'metrics':{'groups':len(gs),'distinct_references':len(refs),'witness_uses':sum(len(g['witnesses']) for g in gs),'diagnostic_phrases':len(seen)},
  'groups':gs,'conditional_models':finite(),'translation_release':'BLOCKED'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');o=p.parse_args();d=generate()
 if o.write:jcs.write('evidence/accountability-judgment.json',d)
 else:assert jcs.read('evidence/accountability-judgment.json')==d
 print('PASS',d['source_selection'],d['metrics'])
