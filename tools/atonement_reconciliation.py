#!/usr/bin/env python3
"""Checkpoint 033: atonement, reconciliation, holiness and realized life.
Exact pinned source projections and conditional models; no doctrinal axioms."""
import argparse,csv,itertools,json,re,xml.etree.ElementTree as ET
import jcs,inheritance_life_judgment as prior,accountability_judgment as aj
ROOT=jcs.ROOT
D='sources/atonement-reconciliation/'
REG=D+'registry.json'
def g(b,c,a,z):return [f'{b:02}.{c:02}.{v:02}' for v in range(a,z+1)]
def h(b,c,a,z):return [f'{b}.{c}.{v}' for v in range(a,z+1)]
def s(b,c,a,z):return [f'Swete:{b}.{c}.{v}' for v in range(a,z+1)]
def refs(*p):return [x for a in p for x in (a.split() if isinstance(a,str) else a)]
GROUPS=[
('genesis_provision_and_gift',refs(h('Gen',2,16,17),h('Gen',3,7,24),h('Gen',4,3,7),h('Gen',8,20,22),g(19,11,4,4)),
 'Genesis distinguishes breach, shame, coverings provided by God, exclusion from life, offerings, differential regard and moral admonition. Cain and Abel both offer minchah; Hebrews 11:4 foregrounds faith.',
 'Do not invent a sacrifice behind the garments of skin or assert Cain was rejected simply because his gift lacked blood. Divine provision and faithful conduct are distinct.',
 'Genesis 3:21 does not describe the production of the garments or specify an offering. Abel offers firstlings and fat, and Noah a burnt offering; the animal-offering pattern is real.',
 'Separate provision, gift, acceptance, moral response and restoration to divine presence; do not derive an entire rite from an unstated event.'),
('local_substitution_and_passover',refs(h('Gen',22,7,14),h('Exod',12,12,14),h('Exod',24,3,8),g(19,11,17,19),g(7,5,6,8),g(1,26,26,29),g(4,1,29,29)),
 'The ram is offered tachat his son; Passover blood is a sign and houses are passed over; Exodus 24 blood of covenant accompanies words and covenant commitment. Christ is Passover and lamb; the cup is covenant blood poured out for many for forgiveness.',
 'Local substitution is explicit in Genesis 22; Passover, covenant inauguration, remission and sacrifice have related but nonidentical functions. Hebrews 11 links Abraham’s faith with divine power to raise.',
 'Do not dismiss substitution as absent from Scripture. Nor does a ram in Isaac’s place establish that all rites transfer personal guilt or every phrase about Christ specifies a penal equivalence.',
 'Test identity of rite, object, beneficiary and causal function independently; distinguish local narrative replacement from a universal metaphysical mechanism.'),
('local_remission_and_blood',refs('Lev.1.4',h('Lev',4,18,20),'Lev.4.26',h('Lev',5,1,16),h('Num',17,11,13),h('Exod',30,11,16),s('03-lev.tsv',5,11,16),g(19,9,18,23)),
 'Leviticus provides animal offering and graded alternatives including flour for the poor; the priest makes atonement and forgiveness is granted. Incense atonement stops a plague; ransom money is atonement for lives. Heb 9:22 says almost all purified with blood under law, and no remission without bloodshedding.',
 'A universal assertion that the individual rite granting forgiveness must itself shed blood fails for the flour case. A wider sacrificial-economy relation is compatible, not proved by that counterexample. Hebrew salach and Greek aphethesetai directly assert forgiveness.',
 'The second clause of Heb 9:22 is not grammatically softened just by moving schedon (almost) from the first clause. Flour is placed on altar of burnt offerings, within an existing sacrificial economy; it is not proof of the irrelevance of Christ’s blood.',
 'Distinguish local offering event versus system-wide basis, purification versus remission, and the causal claims of Hebrews. Do not erase either the flour alternative or no-remission formulation.'),
('impurity_and_holy_objects',refs(h('Lev',12,6,8),h('Lev',15,19,24),h('Lev',15,28,31),h('Lev',16,6,10),h('Lev',16,15,22),h('Lev',16,29,34),s('03-lev.tsv',16,15,22),s('03-lev.tsv',16,30,30)),
 'Torah provides purification rites for bodily conditions including childbirth and discharges. On Day of Atonement, sanctuary, tent, altar, priest and people are targets. A living goat receives confessed wrongs and bears them away, distinct from slain goat blood.',
 'Ritual impurity, personal culpability, sacred-space cleansing, pardon and symbolic burden have distinct objects. Sanctuary cannot be said to commit personal wrongdoing merely because kipper applies.',
 'Lev 16:16 names impurities AND transgressions/sins; do not reduce the day to nonmoral hygiene. The living goat explicitly has confessed iniquities put on its head; this is evidence for bearing/assignment not mere unrelated slaughter. The whole rite includes blood.',
 'Retain recipient and object types, actual confession and removal, role of priest, two goats and sacred space. Azazel referent stays open.'),
('blood_and_life',refs(h('Lev',17,10,14),s('03-lev.tsv',17,11,11),'Gen.9.4 Gen.9.5 Gen.9.6',g(19,9,11,17)),
 'Leviticus 17:11 links nephesh of flesh with blood and gives blood on altar to atone for lives; Hebrew ban-nephesh construction is preserved. Swete reads anti tes psyches (in place of life), an explicitly substitution-shaped reception.',
 'Life, blood, divine provision and atonement are linked. The Old Greek supplies a genuine interpretive witness, not a license to flatten the Hebrew preposition into only one English rendering.',
 'The Hebrew text may support by virtue of the life, by/with life, or substitution-related readings; Old Greek anti is stronger than a generic instrument. Both editions are evidence. Blood is not itself an autonomous moral agent.',
 'Test Hebrew prepositional syntax, Hebrew-to-Greek equivalence and broader sacrificial scope; preserve both source readings rather than replacing one with another.'),
('justice_mercy_and_return',refs(h('Isa',1,11,17),h('Ps',51,18,21),'Hos.6.6',h('Mic',6,6,8),'Deut.24.16 Ezek.18.20',g(23,1,5,10),g(23,2,1,2),g(23,4,9,11)),
 'Prophets reject sacrifices without amendment and justice; Psalm 51 says contrite heart and later approved sacrifices. Deut 24:16 bars execution of parent/child for the other; Ezek 18:20 says person who sins dies, offspring does not bear parent iniquity. 1 John joins cleansing, confession, forgiveness and walking in light; divine love initiates hilasmos.',
 'Personal moral guilt and collective consequence must not be collapsed. Ritual participation without faithful response is not sufficient in prophetic critique. Divine provision and ethical return are concurrent relations.',
 'Deut 24:16 concerns judicial execution and Ezek 18 a father/son responsibility context; neither alone proves no voluntary righteous sufferer may bear others’ consequences. 1 John provides advocacy when someone sins, not claim of current universal sinlessness.',
 'Test type, subject and purpose of bearing; respect prophetic criticism without declaring every historical sacrifice worthless.'),
('servant_bears_others_sins',refs(h('Isa',52,13,15),h('Isa',53,1,12),s('47-isa.tsv',53,4,5),s('47-isa.tsv',53,10,12),g(8,5,14,21),g(21,2,21,25),g(21,3,18,18),g(9,3,10,14),g(19,4,14,16),g(19,9,26,28)),
 'Isaiah’s righteous servant is bruised for others’ iniquities, bears sins, pours out life to death and intercedes; 53:10 has asham and nephesh. Greek 53:10 differs materially (cleansing from wound and giving concerning sin); 53:12 says handed over because of their lawlessness. Paul says sinless one made sin for us and Christ became curse for us. Peter says righteous for unrighteous and bears sins to enable righteous life.',
 'Sin-bearing and suffering for others cannot be equated with personally committing their sins. Adverse burden, legal liability, divine judicial action and moral guilt must be separately tested; there is positive textual evidence of representative/substitution-related benefit.',
 'Isa 53:5 chastisement/peace, Gal 3:13 curse, 2 Cor 5:21 made sin, and Rom 3:25 blood must not be paraphrased away to defend a nonpenal theory. Hamartia can designate sin or offering in Greek cultic context, but 2 Cor 5:21 is not determined uniquely by that lexical fact. A legal imputation model may not assert personal moral guilt.',
 'Resolve the MT asham syntax and Old Greek divergence, mediation and burden meaning; compare penal, representation, purification, victory and participation models without granting any automatic authority.'),
('god_righteous_and_justifying',refs(g(6,3,21,26),g(6,4,23,25),g(6,5,6,11),g(6,8,1,4),g(9,3,10,14),g(23,4,9,11)),
 'Rom 3 connects free justification, redemption, hilasterion, faith, blood, God’s righteousness, passing over former sins/forbearance and justifying. Rom 8:3 states God condemned sin in flesh, sending his own Son in likeness of sinful flesh and concerning sin; the grammatical object of condemned is sin. Rom 5 associates divine love, justified by blood and saved in life.',
 'God’s righteousness is demonstrated, not suspended, in the justification account. Condemnation of sin is explicit; equating it with condemnation of the sinless Son as personally guilty requires an extra premise. Hilasterion (Rom 3:25) and mercy-seat (Heb 9:5) relation is relevant, not mechanically identical in referent.',
 'Judicial and curse language is real. The condemned object being sin does not exclude any theory of bearing judicial consequences. Faith, redemption, blood, righteousness and the Son’s obedient action are not synonyms.',
 'Do not define justification as either merit or a legal fiction without further argument. Preserve hilasterion and peri hamartias alternatives; resolve divine justice, faith and imputation as separate relationships.'),
('death_and_living_mediator',refs(g(6,4,23,25),g(6,5,6,11),g(7,15,12,22),g(19,2,10,18),g(19,5,7,10),g(19,7,23,28),g(19,9,24,28),g(21,3,18,18),g(21,1,18,21)),
 'Romans 4:25 says delivered for transgressions and raised for justification; 5:10 reconciled through death, saved in his life. 1 Cor 15:17 explicitly if Christ not raised, faith futile and still in sins. Hebrews 7 says he lives to intercede; 5:7–9 includes prayers to one able to save him out of death, learned obedience and perfected, source of eternal salvation to obeyers.',
 'A counterfactual theory in which Christ’s death alone independently ensures the audience is no longer in sins even if unraised conflicts with 1 Cor 15:17. His death and resurrection/living mediation are both integral. Christ’s perfection through suffering does not imply prior moral failure.',
 'Do not deny death’s explicit atoning efficacy or claim that resurrection alone automatically applies salvation. The counterfactual audience is Paul’s addressees; generalizing the rule requires a bridge. Hebrews 5:7 does not by itself settle what saved out of death means for Christ’s own sacrificial benefit.',
 'Test priestly mediation, obedience, sinlessness, death, resurrection and beneficiaries. Do not import either an intrinsic divine deathlessness premise or a claim of Christ’s personal guilt.'),
('forgiveness_and_final_removal',refs(g(19,9,1,17),g(19,9,18,28),g(19,10,1,25),h('Lev',4,18,20),h('Lev',5,11,13),'Lev.16.30',s('03-lev.tsv',16,30,30),h('Ps',40,7,9),s('25-ps.tsv',39,7,9)),
 'Heb 9:9 prior sacrifices cannot perfect conscience; 9:13 gives flesh purification; 9:14 Christ’s blood cleanses conscience to serve the living God. Heb 10:4 says animal blood cannot take sins away; 10:14 once offering perfects those being sanctified. Torah explicitly says forgiven and clean. Psalm 40 Hebrew ears dug, Swete body prepared, Heb 10 receives Greek.',
 'Keep Torah’s granted forgiveness and Hebrews’ final removal/perfected conscience distinct. The distinction permits reconciliation, not proof that aphesis invariably means only one level. Preserve Hebrew/Greek Psalm difference; the body-prepared wording is reception, not a substitute Hebrew transcription.',
 'Heb 10:10 says we have been sanctified; 10:14 perfecting is real, not merely hypothetical. Conversely present sanctification does not establish present bodily immortality or that the person cannot sin. Prior covenant forgiveness cannot be silently denied.',
 'Compare remission, cleansing, perfecting, sanctifying, bodily change and their patient/time. Do not treat final removal as a proven technical definition of every forgiveness clause.'),
('covenant_and_inward_formation',refs(h('Jer',31,31,34),h('Ezek',36,25,28),g(19,8,6,13),g(19,10,15,25),g(6,6,1,14),g(6,6,20,23),g(6,8,1,4),'Lev.19.2 Lev.20.7 Lev.20.8'),
 'Jeremiah new covenant includes law written inwardly and no remembrance; Ezekiel clean water, new heart, Spirit, obedience. Heb 8 and 10 receive covenant and no remembrance. Rom 6 joins baptism into death, newness of life, freedom from sin, service, fruit to holiness and eternal life as gift. Lev 20 both human sanctifying and God sanctifies.',
 'Relational restoration has a formation trajectory: inward law, Spirit, participation, righteous walk and holiness. Gift does not eliminate response; transformed conduct is not independent payment for life.',
 'Rom 6 uses imperatives, not merely legal status, and says sin must not reign. Do not assume every baptized or currently sanctified person is now incorruptible, impeccable or guaranteed to persevere. Heb 10:14 present participle does not settle each individual’s timeline.',
 'Retain participation and divine action alongside faith/obedience, not as causal equivalence. Test covenant promises, visible transformation and future completion.'),
('provision_application_and_inheritance',refs(g(8,5,14,21),g(12,1,19,23),g(10,2,11,22),g(19,9,15,15),g(19,9,28,28),g(19,5,9,9),g(23,2,1,2),g(23,4,9,11),g(27,5,9,10),g(19,13,10,16)),
 '2 Cor 5 says God reconciling world, not counting trespasses, yet appeals be reconciled; Col 1 says reconciled through death for holy presentation, if indeed continuing in faith; Eph 2 one body and access to Father. Heb 9:15 death redemption so called receive promised eternal inheritance, 9:28 future salvation for waiting. 1 John hilasmos for whole world; Rev 5 blood purchases people for God.',
 'Provision, received reconciliation, ongoing faith, holy presentation, judgment and realized inheritance are distinct. Universal scope of provision is not a formal proof of universal completed salvation; model each bridge. One offering can coexist with praise, good works and sharing (Heb 13).',
 'The cosmic reconciliation of all things in Col 1:20 and whole-world claim in 1 John are genuine and must be accounted for by restricted application theories. Continued faith clause must be accounted for by unconditional-application theories. Do not use our model to select a person’s fate.',
 'Establish recipient and temporal scope, conditional force of ei ge, how once-for-all provision relates to future receipt. Tie to earlier personal inheritance and judgment only under independently justified bridges.'),
('judgment_and_gift_completion',refs('04.05.24 04.05.28 04.05.29 08.05.10 06.02.06 06.02.07 06.02.08 06.02.12 06.02.15 06.02.16 19.10.26 19.10.29 07.15.52 07.15.53 03.20.35 03.20.36 27.20.12 27.20.15',g(6,3,24,26),g(6,6,20,23),g(19,9,15,15),g(19,10,14,18)),
 'Prior checkpoint distinguishes judgment according to deeds, grace and gift of life, tribunal appearance from adverse judgment and final bodily immortality. Hebrews 10:26–29 warns after received knowledge, while 10:14–18 asserts perfected sanctified recipients, no further offering. Heb 9:15 names promised eternal inheritance.',
 'Atonement provision cannot be collapsed into an assertion of present incorruptibility or a guarantee of final verdict for every recipient. Faithful participation, continued response, actual verdict, resurrection and receipt must be modeled across the same persons and events. Final gift remains gift; deed judgment does not entail merit as purchase price.',
 'Do not dismiss genuine assurance of perfecting or present eternal life. Hebrews warning against willful sin after knowledge confronts unconditional models, but whether its recipients were finally perfected in the same sense needs independent argument. 1 Cor 15:52 and Luke 20 qualified deathlessness remain prior constraints.',
 'Explicitly test whether offered, reconciled, sanctified, condemned, raised and deathless populations are coextensive, and whether “finished” refers to provision, covenant standing or bodily completion. No global timeline or final-fate rule is declared.')
]
PROBES={
 'Gen.3.21':'כתנות עור','Gen.4.3':'מנחה','Gen.4.4':'מנחתו','Gen.22.13':'תחת בנו',
 'Exod.12.13':'הדם לכם לאת','Exod.24.8':'דם הברית','Exod.30.15':'לכפר על נפשתיכם',
 'Lev.5.11':'עשירת האפה סלת','Lev.5.13':'וכפר עליו הכהן','Lev.5.16':'חמישתו יוסף',
 'Lev.12.8':'וכפר עליה הכהן וטהרה','Lev.16.16':'וכפר על הקדש','Lev.16.21':'על ראש השעיר החי',
 'Lev.16.22':'ונשא השעיר עליו את כל עונתם','Lev.16.30':'לטהר אתכם','Lev.17.11':'הדם הוא בנפש יכפר',
 'Lev.20.8':'אני יהוה מקדשכם','Num.17.12':'ויתן את הקטרת ויכפר על העם',
 'Isa.1.17':'למדו היטב דרשו משפט','Isa.53.5':'מוסר שלומנו עליו','Isa.53.10':'אם תשים אשם נפשו',
 'Isa.53.11':'ועונתם הוא יסבל','Isa.53.12':'והוא חטא רבים נשא','Ps.40.7':'אזנים כרית לי',
 'Hos.6.6':'חסד חפצתי ולא זבח','Jer.31.34':'אסלח לעונם','Ezek.36.27':'ואת רוחי אתן בקרבכם',
 'Deut.24.16':'איש בחטאו יומתו','Ezek.18.20':'בן לא ישא בעון האב',
 'Swete:03-lev.tsv.5.13':'καὶ ἀφεθήσεται αὐτῷ','Swete:03-lev.tsv.16.22':'τὰς ἀδικίας αὐτῶν',
 'Swete:03-lev.tsv.17.11':'ἀντὶ τῆς ψυχῆς','Swete:25-ps.tsv.39.7':'σῶμα δὲ κατηρτίσω μοι',
 'Swete:47-isa.tsv.53.10':'βούλεται καθαρίσαι αὐτὸν τῆς πληγῆς','Swete:47-isa.tsv.53.12':'ἁμαρτίας πολλῶν ἀνήνεγκεν',
 '01.26.28':'εἰς ἄφεσιν ἁμαρτιῶν','04.01.29':'ὁ αἴρων τὴν ἁμαρτίαν τοῦ κόσμου',
 '06.03.24':'δικαιούμενοι δωρεὰν','06.03.25':'ἱλαστήριον διὰ πίστεως','06.03.26':'δίκαιον καὶ δικαιοῦντα',
 '06.04.25':'ἠγέρθη διὰ τὴν δικαίωσιν','06.05.10':'σωθησόμεθα ἐν τῇ ζωῇ αὐτοῦ',
 '06.06.04':'ἐν καινότητι ζωῆς περιπατήσωμεν','06.06.22':'τὸν καρπὸν ὑμῶν εἰς ἁγιασμόν',
 '06.08.03':'κατέκρινεν τὴν ἁμαρτίαν ἐν τῇ σαρκί','07.15.17':'ἔτι ἐστὲ ἐν ταῖς ἁμαρτίαις ὑμῶν',
 '08.05.19':'μὴ λογιζόμενος αὐτοῖς τὰ παραπτώματα','08.05.20':'καταλλάγητε τῷ Θεῷ',
 '08.05.21':'τὸν μὴ γνόντα ἁμαρτίαν','09.03.13':'γενόμενος ὑπὲρ ἡμῶν κατάρα',
 '12.01.20':'ἀποκαταλλάξαι τὰ πάντα','12.01.23':'εἴ γε ἐπιμένετε τῇ πίστει',
 '19.05.08':'ἔμαθεν ἀφ’ ὧν ἔπαθεν τὴν ὑπακοήν','19.05.09':'τοῖς ὑπακούουσιν αὐτῷ',
 '19.07.25':'πάντοτε ζῶν εἰς τὸ ἐντυγχάνειν','19.09.09':'κατὰ συνείδησιν τελειῶσαι',
 '19.09.05':'ἱλαστήριον','19.02.10':'διὰ παθημάτων τελειῶσαι','19.09.14':'καθαριεῖ τὴν συνείδησιν','19.09.15':'τῆς αἰωνίου κληρονομίας',
 '19.09.22':'χωρὶς αἱματεκχυσίας οὐ γίνεται ἄφεσις','19.09.28':'πολλῶν ἀνενεγκεῖν ἁμαρτίας',
 '19.10.04':'ἀφαιρεῖν ἁμαρτίας','19.10.05':'σῶμα δὲ κατηρτίσω μοι',
 '19.10.14':'τετελείωκεν εἰς τὸ διηνεκὲς τοὺς ἁγιαζομένους','19.10.18':'οὐκέτι προσφορὰ περὶ ἁμαρτίας',
 '21.02.24':'τῇ δικαιοσύνῃ ζήσωμεν','21.03.18':'δίκαιος ὑπὲρ ἀδίκων',
 '23.01.09':'ἀφῇ ἡμῖν τὰς ἁμαρτίας','23.02.02':'περὶ ὅλου τοῦ κόσμου','23.04.10':'ἱλασμὸν περὶ τῶν ἁμαρτιῶν'
}
def sources():
 old,_,_=aj.sources();reg=jcs.read(REG);added={}
 for k,f in [('hebrew','hebrew-selected.xml'),('greek','greek-selected.txt'),('old_greek','swete-selected.tsv')]:
  assert reg[k]['projection_sha256']==prior.sha(D+f)
 hp=D+'hebrew-selected.xml';hh=prior.sha(hp)
 m={r['reference']:r for r in reg['hebrew']['selection']}
 for v in ET.parse(ROOT/hp).getroot().iter('{http://www.bibletechnologies.net/2003/OSIS/namespace}verse'):
  r=v.attrib['osisID'];ws=list(v.iter('{http://www.bibletechnologies.net/2003/OSIS/namespace}w'));ids=[w.get('id') for w in ws]
  assert ids==m[r]['token_ids'],r
  t=' '.join((w.text or '').replace('/','') for w in ws)
  added[r]={'reference':r,'source_path':hp,'source_sha256':hh,'edition':'OSHB WLC selected','text':t,'token_ids':ids}
 assert set(added)==set(m)
 gp=D+'greek-selected.txt';gh=prior.sha(gp);gr=[]
 assert reg['greek']['blob_sha']==jcs.read('sources/anthropology/registry.json')['greek']['blob_sha']
 for line in (ROOT/gp).read_text().splitlines():
  r,t=line.split(' ',1);gr.append(r);assert r not in added
  added[r]={'reference':r,'source_path':gp,'source_sha256':gh,'edition':'Nestle 1904 verse projection','text':t,'text_sha256':jcs.digest(t)}
 assert gr==reg['greek']['selection'] and len(gr)==len(set(gr))
 sp=D+'swete-selected.tsv';sh=prior.sha(sp);ss=[]
 for row in csv.DictReader((ROOT/sp).open(),delimiter='\t'):
  k=(row['book_file'],int(row['chapter']),int(row['verse']))
  r='Swete:'+'.'.join([k[0],str(k[1]),str(k[2])]);ss.append(k)
  assert r not in added
  added[r]={'reference':r,'source_path':sp,'source_sha256':sh,'edition':'Swete printed Old Greek','text':row['text'],'text_sha256':jcs.digest(row['text'])}
 assert ss==[(r['file'].split('/')[-1],r['chapter'],r['verse']) for r in reg['old_greek']['selection']]
 overlap=set(added)&set(old)
 for r in overlap:assert added[r]['text']==old[r]['text'],(r,added[r]['text'],old[r]['text'])
 return {**old,**added},set(added),{'hebrew_rows':len(m),'greek_rows':len(gr),'swete_rows':len(ss),'exact_overlaps':len(overlap),'greek_exact_overlaps':len(overlap&set(gr)),'new_greek_relative_to_prior_source_loaders':len(gr)-len(overlap&set(gr))}
def finite():
 bits=lambda n:list(itertools.product((False,True),repeat=n))
 rites=[dict(zip(('forgiven','local_bloodshed','economy_blood','final_removal'),t)) for t in bits(4)]
 local=[r for r in rites if r['forgiven'] and not r['local_bloodshed'] and (not r['forgiven'] or r['local_bloodshed'])]
 economy=[r for r in rites if r['forgiven'] and not r['local_bloodshed'] and (not r['forgiven'] or r['economy_blood'])]
 assert len(local)==0 and len(economy)==2
 bearing=[dict(zip(('bears_others_sins','personal_guilt','adverse_burden','legal_liability'),t)) for t in bits(4)]
 viable=[b for b in bearing if b['bears_others_sins'] and not b['personal_guilt']]
 ident=[b for b in viable if not b['bears_others_sins'] or b['personal_guilt']]
 assert len(viable)==4 and not ident
 life=[dict(zip(('death','risen','still_in_sins'),t)) for t in bits(3)]
 cf=[t for t in life if t['death'] and not t['risen'] and (t['risen'] or t['still_in_sins'])]
 sole=[t for t in cf if not t['death'] or not t['still_in_sins']]
 assert len(cf)==1 and not sole
 app=[];allbits=bits(3)
 for b in allbits:
  p,q,c=b
  v=[dict(zip(('reconciled','continued','completed'),t)) for t in allbits if (not p or t[0]) and (not q or t[1]) and (not(c and t[0] and t[1]) or t[2])]
  assert v;forces=all(t['completed'] for t in v);assert forces==all(b)
  app.append({'bridges':dict(zip(('receipt','continuance','completion_promise'),b)),'viable_states':v,'forces_completion':forces})
 return {'ritual':{'anchor':'Flour remission case: forgiven, no local bloodshed. Economy blood and final removal unconstrained before bridges.','trial_states':16,'local_rule_viable':local,'economy_rule_viable':economy},
  'bearing':{'anchor':'Sinless bearer stipulated; moral guilt means personal culpability, not imputed liability. Burden and liability separately unconstrained by these two predicates alone; no denial of actual suffering.','trial_states':16,'identity_viable':ident,'anchor_viable':viable},
  'life':{'anchor':'Stipulate death occurred; 1 Cor 15:17 unraised counterfactual implies audience remains in sins. Death-alone sufficiency means remission regardless of rising.','trial_states':8,'paul_viable':cf,'death_alone_viable':sole},
  'application':{'anchor':'Provision available to stipulated person. Receipt, continued faith, and their joint implication to completed receipt are three optional bridges, not a universal population proof.','bridge_sets':8,'trial_states':8,'evaluations':64,'all_consistent':True,'forcing_sets':1,'rows':app},
  'formation':{'anchor':'Heb 10:14 perfected and sanctifying, bodily incorruptibility not specified by this conjunction.','viable':[{'perfected':True,'sanctifying':True,'bodily_incorruptible':b} for b in (False,True)]}}
def generate():
 w,selected,metrics=sources();gs=[];used=set();seen=set()
 for name,rs,direct,assessment,adverse,reopen in GROUPS:
  assert len(rs)==len(set(rs)),name
  ws=[]
  for r in rs:
   row=dict(w[r]);used.add(r)
   if r in PROBES:
    p=PROBES[r];assert prior.norm(p) in prior.norm(row['text']),(r,p,row['text']);row['diagnostic_substring']=p;seen.add(r)
   ws.append(row)
  gs.append({'id':name,'direct_observation':direct,'bounded_resolution':assessment,'adverse_and_alternative':adverse,'reopening_test':reopen,'witnesses':ws,'status':'BOUNDED_OPEN'})
 assert seen==set(PROBES),(set(PROBES)-seen)
 assert selected<=used,sorted(selected-used)
 return {'checkpoint':'033','basis':'Selected WLC/OSHB Hebrew, Swete printed Old Greek, Nestle 1904 NT; reused prior aligned source archives and exact newly selected Greek rows. No critical collation or doctrinal approval.',
  'prior_evidence_sha256':prior.sha('evidence/accountability-judgment.json'),'source_selection':metrics,
  'metrics':{'groups':len(gs),'distinct_references':len(used),'witness_uses':sum(len(g['witnesses']) for g in gs),'unique_diagnostic_phrases':len(seen)},
  'groups':gs,'conditional_models':finite(),'translation_release':'BLOCKED'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');o=p.parse_args();d=generate()
 if o.write:jcs.write('evidence/atonement-reconciliation.json',d)
 else:assert jcs.read('evidence/atonement-reconciliation.json')==d
 print('PASS',d['source_selection'],d['metrics'])
