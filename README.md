# Judean Christian Scriptures (JCS)

An independent Tiqen open-source project investigating the Hebrew and Aramaic Scriptures first, then the Greek Scriptures, from a historically Jewish starting point: **What if Jesus of Nazareth is the promised Messiah of Israel?**

This is an inquiry, not a creed or a conclusion. No religious institution, denomination, established theology, commentator, or later doctrinal tradition governs translation. No endorsement is claimed.

## Current state — v0.35 working branch
- Complete Genesis source: 50 chapters, 1,533 verses, Westminster Leningrad Codex via Open Scriptures Hebrew Bible (OSHB).
- Original Genesis source bytes and morphology preserved; Git blob and SHA-256 checks verified.
- Exodus 1–40 (complete book): 1,213 Hebrew-primary drafts; 1,161 distinct primary Hebrew/Swete pairs, 52 without a separate primary pairing (including nine explicitly grouped continuations in 37–40), and four supplemental native rows. Native verse order, split and grouped rows, and edition differences are retained in chapter ledgers. Whole-book reconciliation: both full parent corpus hashes restored, 17 proposed revised verses (18 reversible operations), 423 bounded-open decisions retained.
- Leviticus 1–6: 134 Hebrew-primary candidates, 134 paired Swete displayed labels, 1,976 annotated Hebrew word elements. Leviticus 7–9 adds 98 candidates, 98 paired displayed Swete rows and 1,368 annotated Hebrew word elements. Leviticus 10–12 adds 75 candidates, 75 paired displayed Swete rows and 1,037 annotated Hebrew word elements. Leviticus 13–15 adds 149 candidates, 149 paired displayed Swete rows and 2,167 annotated Hebrew word elements. Leviticus 16–18 adds 80 candidates, 80 paired displayed Swete rows and 1,170 annotated Hebrew word elements. Leviticus 19–21 adds 88 candidates, 88 paired displayed Swete rows and 1,173 annotated Hebrew word elements. Leviticus 22–24 adds 100 candidates, 100 paired displayed Swete rows and 1,309 annotated Hebrew word elements. Leviticus 25–27 adds 135 candidates, 135 paired displayed Swete rows and 1,750 annotated Hebrew word elements. Numbers 1–3 adds 139 candidates, 139 paired displayed Swete rows and 1,528 annotated Hebrew word elements. Numbers 4–6 adds 107 candidates, 107 paired displayed Swete rows and 1,490 annotated Hebrew word elements. Numbers 7–9 adds 138 candidates, 138 paired displayed Swete rows and 1,787 annotated Hebrew word elements. Numbers 10–12 adds 87 candidates, 87 paired displayed Swete rows and 1,127 annotated Hebrew word elements. Numbers 13–15 adds 119 candidates, 119 paired displayed Swete rows and 1,540 annotated Hebrew word elements. Numbers 16–18 adds 95 candidates, 95 paired displayed Swete rows and 1,409 annotated Hebrew word elements. Numbers 19–21 adds 86 candidates, 86 paired displayed Swete rows and 1,236 annotated Hebrew word elements. Numbers 22–24 adds 96 candidates, 96 paired displayed Swete rows and 1,347 annotated Hebrew word elements. Numbers 25–27 adds 107 candidates, 106 distinct displayed Swete rows and 1,225 annotated Hebrew word elements. Numbers 28–30 adds 87 candidates, 87 distinct displayed Swete rows and 1,031 annotated Hebrew word elements. Numbers 31–33 adds 152 candidates, 152 displayed Swete rows and 1,696 annotated Hebrew word elements. Numbers 34–36 adds 76 candidates. Total draft coverage: 4,894 verses (Genesis 1–50 + Exodus 1–40 + Leviticus 1–27 + Numbers 1–36). Leviticus draft coverage is complete: 859 native verses.
- Genesis 1–50 (all 1,533 verses): preliminary English candidates, verse-level source anchors, and selected ambiguity records. No verse is human approved. This is full-book draft coverage, not a finished translation.
- A SILO-inspired evidence-governance adapter implements an inspectable model → probe → repair → verify loop. It is a project-specific implementation, not a release of the SILO core.
- 13 reproducible Genesis-wide lexical probes establish exact occurrence locators, not semantic conclusions.
- Genesis seedbed method and first contextual dossier: [nephesh chayyah](docs/NEPHESH_CHAYYAH.md), all 43 Genesis lexical tokens and ten adjacent phrase candidates, with selected Greek reception evidence.
- [Death, human nature and resurrection study](docs/DEATH_LIFE_RESURRECTION.md): 98 additional Hebrew verses, 299 Greek NT passages and five Old Greek rows; 15 source-bound claims; standalone Lean relationship model compiled. Foundation reviewed as constraints for the next draft increment; unresolved adverse cases remain explicit.
- [Abrahamic and Davidic structural promises](docs/PROMISE_STRUCTURE.md): 224 additional Hebrew, 264 Old Greek and 385 Greek NT verse rows; typed 10-node dependency graph and 15 relations; fresh Lean module compiled.
- [Flood and covenant study](docs/FLOOD_COVENANT.md): 97 new verses, 97 Old Greek comparison rows, 24 Greek NT reception rows, eight source-bound controls. Consulted Scripture Lean models; no new Lean build or human review claimed.
- [Shared seedbed evidence](docs/SHARED_SEEDBED.md): 84 additional drafts, 84 Old Greek comparison rows, 20 NT comparison rows, seven source-bound observations, and three explicit historical-nature hypotheses; source reuse is not independent corroboration.
- [Abram’s inheritance, priesthood and reckoning](docs/ABRAM_PROMISE_BRIDGE.md): 63 additional preliminary verses, full verse token ledgers, 63 Swete comparison rows, 70 selected Nestle reception rows, 15 paired source tag obligations and five matched finite-model controls. The source-binding verifier is reproducible; kernel results are recorded separately.
- [Election and inheritance: Ishmael/Isaac](docs/ISAAC_ISHMAEL_ELECTION.md): 43 new drafts, 192 context Swete rows, 258 Nestle verses, 30 paired source tag controls and 22 paired scoped model obligations.
- [Purpose of election, righteousness, justice and judgment](docs/ELECTION_JUSTICE_JUDGMENT.md): Genesis 18–19 (71 drafts), holistic prophetic and NT context, 52 paired tag vectors and 29 scoped formal model checks.
- [Abraham’s test, offering, faith and resurrection](docs/ABRAHAM_TEST_OFFERING.md): Genesis 20–22 (76 drafts), 77 paired full tag vectors, 31 scoped model obligations and 11 edition phrase checks.
- [Inheritance, death and covenant succession](docs/INHERITANCE_SUCCESSION.md): Genesis 23–25 (121 drafts), 110 paired full tag vectors, 32 scoped model obligations and 15 edition phrase checks; standalone Lean and Isabelle PASS ([CI](https://github.com/tiqensum/judean-christian-scriptures/actions/runs/52538131811)); full cumulative Lean and Isabelle PASS (658 Lean jobs, 97 regression files, 29,303 audited declarations; 30 Isabelle theories); translation approval remains separate.
- [Covenant renewal, blessing, deception and Bethel](docs/COVENANT_RENEWAL.md): Genesis 26–28 (103 drafts), 121 paired tag vectors, 31 scoped obligations and 13 edition phrase checks. Both cumulative kernels passed on the authorized proof runtime (Lean 660 jobs, 98 regression files and 30,097 audited declarations; Isabelle 31 theories, quick_and_dirty=false).
- [Genesis closing dossier](docs/GENESIS_CLOSURE.md): Genesis 46–50 (146 drafts), 207 paired source-tag vectors, 28 scoped paired model controls, 35 exact Greek phrase checks. Lean cumulative and release audit PASS (674 jobs, 105 regression files, 37,922 audited declarations); Isabelle focused module PASS (235 lemmas, quick_and_dirty=false), full cumulative replay status recorded in the matching archive. All 1,533 release decisions remain blocked. A whole-book review queue now tracks 17 priority lexical families (310 matched source tokens) and 380 explicit alternatives across 309 verses.
- [Repentance, surety and reconciliation](docs/REPENTANCE_RECONCILIATION.md): Genesis 43–45 (96 drafts), 231 paired tag vectors, 28 scoped model obligations and 29 edition phrase checks. Lean cumulative PASS (672 jobs, 104 regressions, 36,882 declarations); Isabelle cumulative PASS (37 theories, 3,408 named lemma declarations); focused semantic model session also PASS.
- [Foreknowledge, governance and accountability](docs/FOREKNOWLEDGE_GOVERNANCE.md): Genesis 40–42 (118 drafts), 241 paired tag vectors, 31 scoped model obligations and 28 edition phrase checks. Lean cumulative build (670 jobs, 103 regression files, 35,794 declarations) PASS; corrected Isabelle cumulative session PASS (36 theories, 3,149 named lemma declarations).
- [Joseph, Judah, providence, evidence and accountable agency](docs/JOSEPH_JUDAH.md): Genesis 37–39 (89 drafts), 211 paired tag vectors, 38 scoped model obligations and 25 edition phrase checks. Both full cumulative kernels PASS (668 Lean build jobs / 102 regressions / 34,671 audited declarations; 35 Isabelle theories, quick_and_dirty=false). All 56 JCS tests PASS.
- [Covenant identity, inheritance, death and Edom](docs/COVENANT_IDENTITY.md): Genesis 35–36 (72 drafts), 242 paired tag vectors, 35 scoped model obligations and 23 edition phrase checks. Both full cumulative kernels PASS (666 Lean build jobs / 101 regressions / 33,391 audited declarations; 34 Isabelle theories, quick_and_dirty=false). All 53 JCS tests PASS.
- [Israel, reconciliation and justice](docs/ISRAEL_RECONCILIATION.md): Genesis 32–34 (84 drafts), 182 paired tag vectors, 34 scoped model obligations and 22 edition phrase checks. Cumulative Lean and Isabelle kernel verification PASS (664 Lean jobs / 100 regressions / 32,139 audited project declarations; full 33-theory Isabelle session, quick_and_dirty=false).
- [Formation, providence, labor and accountability](docs/FORMATION_PROVIDENCE.md): Genesis 29–31 (132 drafts), 174 paired tag vectors, 34 scoped obligations and 17 edition phrase checks. Cumulative Lean and Isabelle kernel verification PASS (662 Lean build jobs / 99 regressions / 31,136 audited project declarations; full 32-theory Isabelle session, quick_and_dirty=false).
- No full manuscript collation, word-to-English alignment, external linguistic review, or doctrinal conclusions have been completed.

## Run (Python 3.10+, standard library only)

    python3 tools/jcs.py ingest
    python3 tools/jcs.py validate
    python3 tools/lexical_probes.py
    python3 tools/seedbed.py
    python3 tools/anthropology.py
    python3 tools/promises.py
    python3 tools/flood.py
    python3 tools/shared_seedbed.py
    python3 tools/genesis_promise_bridge.py
    python3 tools/isaac_ishmael_bridge.py
    python3 tools/election_justice_bridge.py
    python3 tools/abraham_offering_bridge.py
    python3 tools/inheritance_succession_bridge.py
    python3 tools/covenant_renewal_bridge.py
    python3 tools/formation_providence_bridge.py
    python3 tools/israel_reconciliation_bridge.py
    python3 tools/covenant_identity_bridge.py
    python3 tools/joseph_judah_bridge.py
    python3 tools/foreknowledge_governance_bridge.py
    python3 tools/repentance_reconciliation_bridge.py
    python3 tools/genesis_closure_bridge.py
    python3 tools/genesis_review_queue.py
    python3 -m unittest discover -s tests -v
    python3 tools/jcs.py render
    python3 tools/jcs.py release-check

The last command intentionally fails until human review and independent source/variant verification have been recorded. Open `genesis-pilot.html` in a browser for the fifty-chapter draft and Hebrew word analyses.

## Repository workflow
- `main`: governance, pinned sources, validated infrastructure and explicitly unapproved pilot checkpoints.
- `agnostic`: proposed working branch for draft translation and investigation. No theological branches or orthodoxy tests.
- Propose changes by pull request with verse-level evidence records. A green automated test is not a scholarly approval.
- Read [CHARTER.md](CHARTER.md), [GOVERNANCE.md](GOVERNANCE.md), [CONTRIBUTING.md](CONTRIBUTING.md), [Genesis seedbed method](docs/GENESIS_SEEDBED.md), and [sources/registry.json](sources/registry.json).

## Licensing
Software: MIT. Original translation, documentation and original evidence notes: CC BY 4.0. Third-party data remains separately licensed. Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb. The underlying WLC text is public domain; OSHB annotations are CC BY 4.0. See `sources/oshb/LICENSE.md` for original terms.

## Checkpoint 030 — Genesis lexical reconciliation overlay

Genesis 1–50 remains the unchanged, source-bound 1,533-verse draft. A separate
[reconciliation ledger](evidence/genesis-reconciliation.json) classifies all
310 exact selected tokens (17 families), identifies 35 bounded-open token
occurrences, and proposes eight precise English revisions. No change is a
scholarly approval; the [complete overlay preview](translation/genesis-reconciliation-preview.md)
shows only those proposed verse changes against the immutable baseline.
The [cross-witness ledger](evidence/genesis-reconciliation-witnesses.json)
records 60 exact witness-row checks across seven reconciliation questions,
including adverse evidence and edition conflicts. See [reconciliation
report](docs/GENESIS_RECONCILIATION.md) for boundaries and next work.

```sh
python3 tools/reconcile_genesis.py
python3 tools/reconcile_witnesses.py
python3 -m unittest discover -s tests -v
```

Lean and Isabelle source models describe scoped interpretation constraints,
not proof of biblical ontology or the source interpretation. Current
release remains blocked for independent review and textual variants.

## Checkpoint 031 — death, resurrection, judgment and personal inheritance

The [integrated priority report](docs/INHERITANCE_LIFE_JUDGMENT.md) and
[source-bound evidence ledger](evidence/inheritance-life-judgment.json)
reconcile 154 distinct retained Scripture references (201 witness uses,
44 diagnostic source phrases) across 12 questions. The paired formal
kernels test 21 scoped relationships, including a four-premise minimal
dependency for resurrection when a deceased person must receive an outstanding
embodied promise. All 16 bridge sets and 32 trial states are tested; no
intermediate-state ontology is inferred from this entailment. Historical
national fulfillment, personal promise, verdict, raising, bodily change,
final deathlessness, and receipt remain distinct. Prior Genesis drafts
and the checkpoint-030 overlay are unchanged; every release gate remains closed.

```sh
python3 tools/inheritance_life_judgment.py
python3 -m unittest discover -s tests -v
```

Supplemental [death-exception controls](evidence/death-exception-control.json)
preserve Enoch's reported transfer, creaturely breath and the death-warning
temporal comparison. Run `python3 tools/death_exception_control.py`. This
adds three comparison sets, not another kernel theorem or translation approval.

## Checkpoint 032 — accountability, summons, judgment and immortality

The [accountability reconciliation](docs/ACCOUNTABILITY_JUDGMENT.md) records
187 distinct references across ten groups (267 witness uses, 47 diagnostic
phrases) and 181 pinned Greek source rows, 91 exact overlaps and 90 new
relative to the previous source loader. The paired models distinguish a
knowledge-sensitive penalty from resurrection eligibility, adverse judgment
from appearing before a tribunal, and emergence from incorruptibility.
The 64 scope and 216 timing evaluations identify minimal incompatible
constraint sets; 18 named paired obligations test those relations.
They do not validate the interpretive bridges or impose a doctrine.
All Genesis drafts and prior overlay remain unchanged; no release approval.

```sh
python3 tools/accountability_judgment.py
python3 -m unittest discover -s tests -v
```

## Checkpoint 033 — sacrifice, atonement, reconciliation and holiness

The [atonement reconciliation report](docs/ATONEMENT_RECONCILIATION.md) and
[source ledger](evidence/atonement-reconciliation.json) examine 406 distinct
references in 13 groups (497 witness uses, 71 unique diagnostic phrases).
121 selected Hebrew, 203 Greek NT and 24 Swete Old Greek rows retain source
identities. Conditional models distinguish local ritual remission from a wider
blood economy, bearing sins from personal moral guilt, death from risen life,
provision from application, and present sanctification from final immortality.
26 matched proof obligations test these relations, not prior theological systems.
Prior Genesis drafts, reconciliation overlay and release blocks are unchanged.

```sh
python3 tools/atonement_reconciliation.py
python3 -m unittest discover -s tests -v
```

## Checkpoint 034 — Messiah convergence

The [convergence report](docs/MESSIAH_CONVERGENCE.md) and
[edition-preserving source ledger](evidence/messiah-convergence.json) reconcile
670 distinct references in 13 groups (723 witness uses). The 30 paired named
obligations distinguish personal origin, divine designation, numerical identity,
nature, temporal mortality, received authority, priesthood and completed receipt.
The 64 origin and 256 mediation evaluations expose dependence on explicit bridges;
no interpretation is a kernel axiom. Strong adverse witnesses are retained.
Genesis drafts and eight-patch overlay remain unchanged; release blocked.

```sh
python3 tools/messiah_convergence.py
python3 -m unittest discover -s tests -v
```

## Checkpoint 035 — integrated Genesis translation closure

The [review report](docs/GENESIS_TRANSLATION_CLOSURE.md),
[complete working translation](translation/genesis-reviewed-candidate.md), and
[decision ledger](evidence/genesis-translation-closure.json) apply the cumulative
studies to all 309 inherited alternate-bearing verse records. All 380 original
alternates survive. 238 previously deferred and 54 partially reviewed now have
explicit dispositions, alongside the prior 17 open records. 186 are contextually
preferred (137 retained, 49 revised); 123 bounded open. 68 new verse revisions
plus eight inherited overlay changes. Full source-bound draft preserved; no
human or full variant approval; all 1,533 remain release-blocked. No new kernel
claim is made.

```sh
python3 tools/translation_closure.py
python3 -m unittest discover -s tests -v
```

## Checkpoint 036 — Creation and divine agency

[Holistic inquiry and translation consequences](docs/CREATION_DIVINE_AGENCY.md),
[exact source/decision ledger](evidence/creation-agency.json), and
[complete Genesis working candidate](translation/genesis-creation-agency-candidate.md).
Nine groups, 1,084 distinct edition-specific witness references; 36 focused verse
decisions (27 context-preferred, 9 bounded-open), all 11 Genesis ruach and 17
malakh occurrences, two reversible wording changes. Prior alternatives, source
differences and human approval gate preserved. The 27 preferences do not erase
all inherited ambiguities. Conditional models and 13 paired formal obligations
distinguish role, source, person, nature and prior existence. See correspondence
for kernel status. Translation release remains BLOCKED.

## Checkpoint 037 — Sonship, judgment and adversarial agency

[Holistic reconciliation](docs/SONSHIP_ANGELIC_JUDGMENT_ADVERSARY.md),
[source-bound ledger](evidence/sonship-adversary.json),
[Genesis working translation](translation/genesis-sonship-adversary-candidate.md).
39 Hebrew/Aramaic books and full pinned Greek edition scanned for defined lexical
forms; 1,737 selected edition-specific rows, 1,173 diagnostic references, 23 focused
Genesis decisions, two reversible changes. Separate contextual reception data,
source comparisons, interpretive hypotheses and formal implications. All 1,533
verses remain release-blocked. See formal correspondence for actual kernel status.

### Checkpoint 038 — divine sonship, perfection and inheritance

- [Reconciliation review and targeted Greek renderings](docs/DIVINE_SONSHIP_PERFECTION_INHERITANCE.md).
- [Integrated Genesis candidate](translation/genesis-divine-sonship-candidate.md): 27 focused references annotated, unchanged English wording; 18 context-preferred, 9 bounded-open in this pass. All 1,533 verses remain release-blocked. The previous candidate hashes are retained.
- [Ledger](evidence/divine-sonship.json) and [selected Nestle 1904 source register](sources/divine-sonship/registry.json): 7,943 source rows scanned, 1,186 retained, 357 exact overlaps checked against checkpoint 037; 670 distinct diagnostic verse/edition witnesses. No independent manuscript claim.
- [Lean/Isabelle correspondence](formal/divine-sonship-correspondence.json): 17 matched conditional discriminators passed focused checks in both kernels, not a cumulative project rebuild. No promoted theological axioms.
- Reproduce: `python tools/divine_sonship.py`; run `python -m unittest discover -s tests -v`.

### Checkpoint 039 — offspring, spirit, faith and blessing

[Reconciliation review](docs/SEED_SPIRIT_FAITH_CONVERGENCE.md) · [Genesis candidate](translation/genesis-seed-spirit-faith-candidate.md) · [Evidence ledger](evidence/seed-spirit-faith.json) · [Lean/Isabelle correspondence](formal/seed-spirit-faith-correspondence.json).

19 verse decisions, two English revisions (6:3 and 15:6); 39 Hebrew/Aramaic books scanned, four focused groups, 202 diagnostic witnesses, 14 paired focused kernel checks passed. Distinguish the Niphal blessing forms (12:3,18:18,28:14) and Hitpael forms (22:18,26:4); correct prior overbroad grouping of Gen 28:14. Reproduce with `python tools/seed_spirit_faith.py`.

### Checkpoint 040 — Cain, Abel, sin, sacrifice and acceptance

[Reconciliation review](docs/CAIN_ABEL_SIN_SACRIFICE_ACCEPTANCE.md) · [Genesis candidate](translation/genesis-cain-abel-candidate.md) · [Evidence ledger](evidence/cain-abel.json) · [Lean/Isabelle correspondence](formal/cain-abel-correspondence.json).

18 decisions, one verse revision (4:7), 256 diagnostic witnesses. Distinguish desire from action, person and offering, protection and forgiveness, Hebrew and Old Greek readings; Gen 4:24 and Matt 18:22 exact Greek expression. 14 paired focused kernel checks passed. Reproduce with `python tools/cain_abel.py`.

### Checkpoint 041 — Noah, sacrifice, blood, life and covenant restraint

[Reconciliation review](docs/NOAH_SACRIFICE_BLOOD_COVENANT.md) · [Genesis candidate](translation/genesis-noah-covenant-candidate.md) · [Evidence ledger](evidence/noah-covenant.json) · [Lean/Isabelle correspondence](formal/noah-covenant-correspondence.json).

27 decisions, three revisions (9:4–6), 219 diagnostic witnesses. Eleven Hebrew books (13,013 verses) and pinned Greek source scanned; 260 Hebrew and 108 Greek rows retained. Distinguish judgment from preservation, human inclination from each moral act, life/blood from all nephesh senses, covenant scope from individual redemption. Thirteen paired focused kernel checks passed on 2026-12-30. Reproduce with `python tools/noah_covenant.py`.

### Checkpoint 042 — Noah's household, nations, Babel and Abrahamic election

[Reconciliation review](docs/BABEL_NATIONS_ABRAHAMIC_ELECTION.md) · [Genesis candidate](translation/genesis-babel-nations-candidate.md) · [Evidence ledger](evidence/babel-nations.json) · [Lean/Isabelle correspondence](formal/babel-nations-correspondence.json).

41 decisions, one revision (11:6), 13 bounded alternatives. Named scope of Noah's curse; edition-specific genealogies; Babel's conditions of coordination and self-made name contrasted with Abram's bestowed name, blessing scope, Zephaniah's pure lip and multilingual comprehension in Acts 2. Twelve paired focused kernel checks passed on 2026-12-30. Reproduce with `python tools/babel_nations.py`.

### Checkpoint 043 — Abrahamic inheritance, priesthood and covenant

[Reconciliation review](docs/ABRAHAM_INHERITANCE_PRIESTHOOD_COVENANT.md) · [Genesis candidate](translation/genesis-abraham-inheritance-priesthood-candidate.md) · [Evidence ledger](evidence/abraham-inheritance-priesthood.json) · [Lean/Isabelle correspondence](formal/abraham-inheritance-priesthood-correspondence.json).

50 decisions, one revision (14:20, explicitly Abram as tenth-giver from Heb 7:2,4), eight bounded alternatives; 428 edition-specific diagnostic witnesses. Distinguish grant, collective reception and personal inheritance; heavenly origin and destination; Melchizedek likeness and identity, oath-based enduring priesthood, faith and confirmation. Twelve paired focused kernel checks passed on 2026-12-30. Reproduce with `python tools/abraham_inheritance_priesthood.py`.

### Checkpoint 044 — Hagar, divine messenger agency and covenant election

[Reconciliation review](docs/HAGAR_MESSENGER_AGENCY_ELECTION.md) · [Genesis candidate](translation/genesis-hagar-agency-election-candidate.md) · [Evidence ledger](evidence/hagar-agency-election.json) · [Lean/Isabelle correspondence](formal/hagar-agency-election-correspondence.json).

49 decisions, two revisions (16:14 place-name gloss and 17:19 “Indeed”), six bounded alternatives; 495 diagnostic witnesses. Haggai 1:13's exact messenger title with divine first-person commission, sender/agent attribution, Hagar's hearing/seeing motifs, Ishmael's blessing and circumcision distinct from Isaac's named covenant continuation, physical sign and heart response. Twelve paired focused kernel checks passed on 2026-12-30. Reproduce with `python tools/hagar_agency_election.py`.

### Checkpoints 041–044 — focused replay completed

[Dual-kernel replay and source hash receipt](formal/checkpoint-041-044-kernel-replay.md). All 49 paired obligations passed Lean 4.36.0 and Isabelle2026 (quick_and_dirty=false). Three Isabelle theories repaired for keyword/parser and closed record type scope matching Lean; no translation changes. Full cumulative rebuild and human review remain outstanding; translation release remains BLOCKED.

### Checkpoint 045 — Genesis 18–19

Provisional visitation, righteousness, justice and judgment overlay: 71 reviewed, three changes, 13 bounded open decisions, 16 paired focused obligations (Lean 4.36.0 and Isabelle2026 pass), 183 Python regressions pass. Cumulative kernel integration is a separate gate. All 1,533 Genesis candidates remain blocked from release. See [semantic review](docs/VISITATION_RIGHTEOUSNESS_JUSTICE_JUDGMENT.md), [correspondence](formal/visitation-justice-judgment-correspondence.json), [ledger](evidence/visitation-justice-judgment.json), and [candidate](translation/genesis-visitation-justice-judgment-candidate.md).

### Checkpoint 046 — Genesis 20–22

Provisional covenant protection, inheritance and sacrifice overlay: 76 reviewed, three changes, 15 bounded open decisions, 19 paired focused obligations (both kernels pass), 190 Python regressions pass. Cumulative kernel integration remains a separate gate. All 1,533 Genesis candidates remain blocked from release. [Semantic review](docs/COVENANT_PROTECTION_INHERITANCE_SACRIFICE.md), [correspondence](formal/covenant-protection-sacrifice-correspondence.json), [ledger](evidence/covenant-protection-sacrifice.json), [candidate](translation/genesis-covenant-protection-sacrifice-candidate.md).

### Checkpoint 047 — Genesis 23–25

Provisional land, selection, succession and birthright overlay: 121 verses reviewed, three revisions, 17 bounded open decisions, 23 paired focused obligations (both kernels pass), 197 Python regressions pass. Cumulative kernel integration remains a separate gate. All 1,533 Genesis candidates remain blocked from release. [Semantic review](docs/LAND_SELECTION_SUCCESSION_BIRTHRIGHT.md), [correspondence](formal/land-selection-birthright-correspondence.json), [ledger](evidence/land-selection-birthright.json), [candidate](translation/genesis-land-selection-birthright-candidate.md).

### Checkpoint 048 — Genesis 26–28

103 verses reviewed, three provisional revisions, 13 bounded open decisions, 23 paired focused obligations (both kernels pass), 204 Python regressions pass. Lean v0.66.0 cumulative PASS (710 jobs, 110 regressions, 40376 audited declarations); Isabelle v0.38.0 PASS_COMPOSITIONAL (56 theories: verified 43-theory archived full build + independent additions). Earlier monolithic 045 failed due to resource exhaustion; no monolithic 53–56-theory success claimed. All 1,533 candidates are release-blocked. [Semantic review](docs/COVENANT_ELECTION_BETHEL.md), [correspondence](formal/covenant-election-bethel-correspondence.json), [ledger](evidence/covenant-election-bethel.json), [candidate](translation/genesis-covenant-election-bethel-candidate.md). [Checkpoints 045–047 reconciliation](formal/cumulative-reconciliation-045-047.json).

### Checkpoint 049 — Genesis 29–31

132 verses reviewed in Hebrew-native numbering, five provisional revisions, 29 bounded open decisions (including three absent Swete native labels), 25 new Lean obligations PASS, 211 Python regressions PASS. Lean v0.67.0 cumulative PASS (712 jobs, 110 regression files, 40,662 audited declarations). Isabelle paused unchanged per user instruction at checkpoint 048; 25 new equivalence checks deferred. All 1,533 candidates release-blocked. [Semantic review](docs/HOUSEHOLD_PROVIDENCE_COVENANT.md), [Lean receipt](formal/household-providence-covenant-lean-receipt.json), [ledger](evidence/household-providence-covenant.json), [candidate](translation/genesis-household-providence-covenant-candidate.md).

### Checkpoint 050 — Genesis 32–34

84 verses reviewed in Hebrew-native numbering, five provisional revisions, 18 bounded open decisions, 26 new Lean obligations PASS, 218 Python regressions PASS. Lean v0.68.0 cumulative PASS (714 jobs, 110 regression files, 41051 audited declarations). Isabelle paused unchanged at checkpoint 048; 26 new checks deferred, 51 across checkpoints 049–050. All 1,533 candidates release-blocked. [Semantic review](docs/WRESTLING_RECONCILIATION_JUSTICE.md), [Lean receipt](formal/wrestling-reconciliation-justice-lean-receipt.json), [ledger](evidence/wrestling-reconciliation-justice.json), [candidate](translation/genesis-wrestling-reconciliation-justice-candidate.md).

### Checkpoint 051 — Genesis 35–37

108 verses reviewed, three proposed wording refinements, 32 bounded open decisions, 27 new Lean obligations PASS, 225 Python regressions PASS. Lean v0.69.0 cumulative PASS (716 jobs, 110 regression files, 41496 audited declarations). Isabelle paused unchanged at checkpoint 048; 27 new checks deferred, 78 since pause. All 1,533 candidates release-blocked. [Semantic review](docs/BETHEL_SUCCESSION_JOSEPH.md), [Lean receipt](formal/bethel-succession-joseph-lean-receipt.json), [ledger](evidence/bethel-succession-joseph.json), [candidate](translation/genesis-bethel-succession-joseph-candidate.md).

### Checkpoint 052 — Genesis 38–40

76 verses reviewed, six proposed wording refinements, 27 bounded open decisions, 28 new Lean obligations PASS, 232 Python regressions PASS. Lean v0.70.0 cumulative PASS (718 jobs, 110 regression files, 41941 audited declarations). Isabelle paused unchanged at checkpoint 048; 28 new checks deferred, 106 since pause. All 1,533 candidates release-blocked. [Semantic review](docs/TAMAR_INTEGRITY_INTERPRETATION.md), [Lean receipt](formal/tamar-integrity-interpretation-lean-receipt.json), [ledger](evidence/tamar-integrity-interpretation.json), [candidate](translation/genesis-tamar-integrity-interpretation-candidate.md).

### Checkpoint 053 — Genesis 41–43

129 verses reviewed, five proposed wording refinements, 39 bounded open decisions, 30 new Lean obligations PASS, 239 Python regressions PASS. Lean v0.71.0 cumulative PASS (720 jobs, 110 regression files, 42387 audited declarations). Isabelle paused unchanged at checkpoint 048; 30 new checks deferred, 136 since pause. All 1,533 candidates release-blocked. [Semantic review](docs/WISDOM_STEWARDSHIP_TESTING.md), [Lean receipt](formal/wisdom-stewardship-testing-lean-receipt.json), [ledger](evidence/wisdom-stewardship-testing.json), [candidate](translation/genesis-wisdom-stewardship-testing-candidate.md).

### Checkpoint 054 — Genesis 44–46

96 verses reviewed, four proposed wording refinements, 42 bounded open decisions, 31 new Lean obligations PASS, 247 Python regressions PASS. Lean v0.72.0 cumulative PASS (722 jobs, 110 regression files, 42775 audited declarations). Isabelle paused unchanged at checkpoint 048; 31 new checks deferred, 167 since pause. All 1,533 candidates release-blocked. [Semantic review](docs/SURETY_RECONCILIATION_MIGRATION.md), [Lean receipt](formal/surety-reconciliation-migration-lean-receipt.json), [ledger](evidence/surety-reconciliation-migration.json), [candidate](translation/genesis-surety-reconciliation-migration-candidate.md).

### Checkpoint 055 — Genesis 47–50

112 verses reviewed, five proposed wording refinements, 53 bounded open decisions, 36 new Lean obligations PASS, 256 Python regressions PASS. Lean v0.73.0 cumulative PASS (724 jobs, 110 regression files, 43359 audited declarations). Isabelle paused unchanged at checkpoint 048; 36 new checks deferred, 203 since pause. All 1,533 candidates release-blocked. [Semantic review](docs/INHERITANCE_BLESSING_RETURN.md), [Lean receipt](formal/inheritance-blessing-return-lean-receipt.json), [ledger](evidence/inheritance-blessing-return.json), [candidate](translation/genesis-inheritance-blessing-return-candidate.md). [Coverage audit](evidence/genesis-coverage-055.json): 1,533 draft verses, 1,378 distinct verse decisions, 155 remaining explicit overlay gaps in Genesis 1–15.

### Checkpoint 056 — Exodus 1–3

69 new draft verses and explicit verse decisions; 22 bounded open readings; 24 Lean theorem declarations (23 contextual constraints plus one generic lemma) PASS. Reused the existing ExodusOpeningReception source and alignment module. Lean v0.74.0 cumulative PASS (726 jobs, 110 regression files, 43,890 audited declarations); 265 Python regressions PASS. Isabelle remains paused at checkpoint 048. Genesis 055 unchanged: the 155 count is a late explicit-overlay index metric, not a count of untranslated verses or proof of absent earlier review. The Exodus translation preserves Hebrew-native numbering, witness-level divergences and scoped NT reception. [Semantic review](docs/EXODUS_OPENING_COVENANT_AGENCY.md), [Lean receipt](formal/exodus-opening-lean-receipt.json), [ledger](evidence/exodus-opening.json), [candidate](translation/exodus-01-03-candidate.md). Next: Exodus 4–6.

### Checkpoint 057 — Exodus 4–6

84 new draft verses and explicit source-linked decisions; 33 bounded open readings; 23 Lean theorem declarations PASS. Lean v0.75.0 cumulative PASS (728 jobs, 110 regression files, 44,404 audited declarations); 276 Python regressions PASS. Existing opening and first-audience Hebrew and reception modules retained. Conditional resource-budget model distinguishes unchanged output quotas from reduced inputs. Firstborn sonship, messenger/representative roles, anticipated hardening versus voiced refusal, ruach under oppression, and covenant name/knowledge distinctions preserved. Isabelle is maintained separately by the modularization thread; no changes here. [Semantic review](docs/EXODUS_FIRST_AUDIENCE_COVENANT.md), [Lean receipt](formal/exodus-first-audience-lean-receipt.json), [ledger](evidence/exodus-first-audience.json), [candidate](translation/exodus-04-06-candidate.md). Next: Exodus 7–9.


### Checkpoint 058 — Exodus 7–9

92 new draft verses and explicit source-linked decisions; 33 bounded open readings; 23 Lean theorem declarations PASS. Lean v0.76.0 cumulative PASS (730 jobs, 110 regression files, 44,669 audited declarations); 288 Python regressions PASS. Twelve hardening trace events (including the reused 4:21 antecedent), three Hebrew roots, native Hebrew–Swete alignment, explicit Pharaoh-attributed hardening before and after the first narrated divine action, variable Egyptian response to warning, and Romans 9:17 quotation variants. Existing first-audience and plague Hebrew/reception modules reused. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_PLAGUE_HARDENING_AGENCY.md), [Lean receipt](formal/exodus-plagues-lean-receipt.json), [ledger](evidence/exodus-plagues.json), [candidate](translation/exodus-07-09-candidate.md). Next: Exodus 10–12.


### Checkpoint 059 — Exodus 10–12

90 new draft verses and explicit source-linked decisions; 34 bounded open readings; 27 Lean theorem declarations PASS. Lean v0.77.0 cumulative PASS (732 jobs, 110 regression files, 45,058 audited declarations); 300 Python regressions PASS. 33 exact source controls and 15 selected NT witnesses. Refined hardening attribution, explicit release grants, Passover sign and protection, nephesh as participating person, circumcision and household admission, and 430/435-year edition differences with distinct interval scope. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_PASSOVER_DELIVERANCE.md), [Lean receipt](formal/exodus-passover-lean-receipt.json), [ledger](evidence/exodus-passover.json), [candidate](translation/exodus-10-12-candidate.md). Next: Exodus 13–15.


### Checkpoint 060 — Exodus 13–15

80 new draft verses and explicit source-linked decisions; 26 bounded open readings; 27 Lean theorem declarations PASS. Lean v0.78.0 cumulative PASS (734 jobs, 110 regression files, 45,523 audited declarations); 313 Python regressions PASS. 39 exact source controls, ten Hebrew/Swete Psalm reception pairs, 30 NT rows (six reused). Firstborn dispositions, route risk, hardening attribution, sea crossing agency/entrant scope, ruach and poetic variants, and belief versus later response retained. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_SEA_CONSECRATION_AGENCY.md), [Lean receipt](formal/exodus-sea-lean-receipt.json), [ledger](evidence/exodus-sea.json), [candidate](translation/exodus-13-15-candidate.md). Next: Exodus 16–18.


### Checkpoint 061 — Exodus 16–18

79 new draft verses and explicit source-linked decisions; 16 bounded open readings; 33 Lean theorem declarations PASS. Lean v0.79.0 cumulative PASS (736 jobs, 110 regression files, 45,834 audited declarations); 327 Python regressions PASS. 51 exact source controls and 11 selected NT witnesses. Day-indexed manna and Sabbath provision, distinct direction of testing, physical steadfastness and support, and qualified delegated adjudication with teaching and escalation; Hebrew/Swete differences preserved. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_MANNA_GOVERNANCE.md), [Lean receipt](formal/exodus-manna-governance-lean-receipt.json), [ledger](evidence/exodus-manna-governance.json), [candidate](translation/exodus-16-18-candidate.md). Next: Exodus 19–21.


### Checkpoint 062 — Exodus 19–21

88 new draft verses and source-linked decisions; 25 bounded open readings; 38 Lean theorem declarations PASS. Lean v0.80.0 cumulative PASS (738 jobs, 110 regression files, 46,195 audited declarations); 344 Python regressions PASS. 70 exact source controls; 11 retained NT reception references (178 exact reused tokens). Covenant hearing and keeping, prior deliverance, priestly vocation, holiness and access, contextual fear, household Sabbath, named release, intentionality, edition-specific harm/formation, and knowledge-sensitive liability. Two reordered Swete groups and Hebrew 21:37 / Swete 22:1 mapping preserved. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_SINAI_COVENANT_JUDGMENT.md), [Lean receipt](formal/exodus-sinai-lean-receipt.json), [ledger](evidence/exodus-sinai.json), [candidate](translation/exodus-19-21-candidate.md). Next: Exodus 22–24.


### Checkpoint 063 — Exodus 22–24

81 new draft verses and source-linked decisions; 28 bounded open readings; 41 Lean theorem declarations PASS. Lean v0.81.0 cumulative PASS (740 jobs, 110 regression files, 46,650 audited declarations); 363 Python regressions PASS. 87 exact source controls; 7 retained NT reception references (118 exact reused tokens). Named restitution and custody cases, two-sided impartiality, obligations to enemies, protection of vulnerable persons, sojourner nephesh, distinct Sabbath benefits, commissioned messenger and name-bearing role, and covenant ratification order. Hebrew 22:1–30 / Swete 22:2–31 and edition-specific 23:22 repetition and 24:10–11 perception descriptions preserved. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_RESTITUTION_COVENANT_RATIFICATION.md), [Lean receipt](formal/exodus-ratification-lean-receipt.json), [ledger](evidence/exodus-ratification.json), [candidate](translation/exodus-22-24-candidate.md). Next: Exodus 25–27.


### Checkpoint 064 — Exodus 25–27

98 new draft verses and source-linked decisions; 41 bounded open readings; 50 Lean theorem declarations PASS. Lean v0.82.0 cumulative PASS (742 jobs, 110 regression files, 47,029 audited declarations); 385 Python regressions PASS. 93 exact source controls; 19 retained NT reception references (373 exact reused tokens). Willing contribution, sanctuary dwelling/appearance, shown pattern, kapporet/hilasterion, speech and appointed meeting, explicit sacred-space differentiation, material/count geometry and distinct lamp duties. Native Swete 25:6 absent, 25:34a/35/34b sequence and supplemental repetition retained, along with three grouped alignments and edition-specific direction and height differences. Hebrews 8:5 awaits an exact pinned witness. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_SANCTUARY_DWELLING_PATTERN.md), [Lean receipt](formal/exodus-sanctuary-lean-receipt.json), [ledger](evidence/exodus-sanctuary.json), [candidate](translation/exodus-25-27-candidate.md). Next: Exodus 28–30.


### Checkpoint 065 — Exodus 28–30

127 new draft verses and source-linked decisions; 50 bounded open readings; 58 Lean theorem declarations PASS. Lean v0.83.0 cumulative PASS (744 jobs, 110 regression files, 47,643 audited declarations); 409 Python regressions PASS. 96 exact source controls; 21 retained NT reception references (391 exact reused tokens). Named priesthood, spirit of wisdom, memorial/name/judgment/gift-specific burden, installation and consecration, scoped k-p-r relations (persons, altar, annual blood, census ransom), equal census amount, named service guards, restricted incense and holy oil, dwelling purpose. Four omitted Swete labels and 28:29 reorder preserved; 29:20–21 and 30:26–28 clause grouping retained. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_PRIESTHOOD_CONSECRATION_ATONEMENT.md), [Lean receipt](formal/exodus-priesthood-lean-receipt.json), [ledger](evidence/exodus-priesthood.json), [candidate](translation/exodus-28-30-candidate.md). Next: Exodus 31–33.


### Checkpoint 066 — Exodus 31–33

76 new draft verses and source-linked decisions; 33 bounded open readings; 48 Lean theorem declarations PASS. Lean v0.84.0 cumulative PASS (746 jobs, 110 regression files, 48,174 audited declarations); 434 Python regressions PASS. 74 exact source controls; 19 retained NT reception references (307 exact reused tokens). Named artisan spirit and wisdom, Sabbath sign and commission scope, calf narrative versus Aaron's report, three intercessory appeals, relenting versus continuing accountability, conditional erasure offer and divine response, covenant oath and presence, direct speech versus visual access, and grace/mercy reception in Romans 9. Swete 32:9 absent; grouped altars 31:8–9 and edition-specific requests in 33:13,18 preserved. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_COVENANT_BREACH_INTERCESSION_PRESENCE.md), [Lean receipt](formal/exodus-intercession-lean-receipt.json), [ledger](evidence/exodus-intercession.json), [candidate](translation/exodus-31-33-candidate.md). Next: Exodus 34–36.


### Checkpoint 067 — Exodus 34–36

108 new draft verses and source-linked decisions; 68 bounded open readings; 53 Lean theorem declarations PASS. Lean v0.85.0 cumulative PASS (748 jobs, 110 regression files, 48,623 audited declarations); 464 Python regressions PASS. 95 exact source controls; 31 Hebrew Exodus 26 plan/execution diagnostic pairs and six instruction-only rows in this comparison; five retained exact NT reception verse lines (2 Cor 3:14–18). Covenant renewal, proclaimed mercy with non-clearance, distinct writing promise and command, Sabbath during harvest, radiance/veil chronology, skilled and willing agency, both named teachers, workers' excess report and Moses' stop order, and construction counts. 26 absent Swete native labels, reordered and split/combined clauses retained; exact 2 Cor 3:7–13 remains a reception gap. Isabelle maintained separately; no changes. [Semantic review](docs/EXODUS_COVENANT_RENEWAL_MERCY_CONSTRUCTION.md), [Lean receipt](formal/exodus-renewal-lean-receipt.json), [ledger](evidence/exodus-renewal.json), [candidate](translation/exodus-34-36-candidate.md). Next: Exodus 37–40.

## Checkpoint 068 — sanctuary completion, inspection and presence

[Exodus 37–40 report](docs/EXODUS_SANCTUARY_COMPLETION_INSPECTION_PRESENCE.md), [candidate](translation/exodus-37-40-candidate.md), [evidence ledger](evidence/exodus-completion.json), [Lean receipt](formal/exodus-completion-lean-receipt.json). 141 drafts, 125 native Swete rows, 122 primary pairs, nine grouped continuations, ten unmapped labels, three supplemental rows, 85 exact source controls, 33 plan–execution pairs, 18 retained NT verses and 55 scoped Lean theorems. Cumulative L-Tunnell build PASS (750 jobs, 49,010 audited declarations); 495 cumulative JCS tests PASS. Exodus draft coverage complete; proceed to whole-book reconciliation. Preserve the distinct gold/bronze and court-length readings, women serving/fasting, and the distinct access conditions in the final cloud episode.

## Checkpoint 069 — Exodus reconciliation and Leviticus opening

[Exodus reconciliation](docs/EXODUS_RECONCILIATION.md), [whole-book overlay preview](translation/exodus-reconciliation-preview.md), [reconciliation ledger](evidence/exodus-reconciliation.json). Both complete source parent hashes reproduced, including cross-chapter interleaving; 18 reversible operations across 17 verses, 65 source anchors across 12 groups; 2 Cor 3:7–13 exact witness recovered and prior 14–18 overlaps checked. The earlier draft records remain unchanged.

[Leviticus offerings](docs/LEVITICUS_OFFERING_KINDS.md), [1–3 candidate](translation/leviticus-01-03-candidate.md), [source ledger](evidence/leviticus-offerings.json), [Lean receipt](formal/exodus-reconciliation-leviticus-lean-receipt.json). 50 drafts, 58 source controls, 43 scoped theorems, four NT reception witnesses. L-Tunnell Lean 0.87.0: 752 jobs, 49,353 audited declarations, 110 regression files PASS; 531 cumulative JCS tests PASS. Next: Leviticus 4–6.

## Checkpoint 070 — Leviticus 4–6: purification, reparation and forgiveness

84 drafts, 84 aligned Hebrew/Swete rows, 88 exact source controls, 18 bounded-open readings, 54 scoped Lean theorems, 14 exact Hebrews reception verses. Hebrew 5:20–26 maps to displayed Greek 6:1–7; Hebrew 6:1–23 maps to Greek 6:8–30. Flour offering explicitly names atonement and forgiveness without the offerer's own animal blood; reparation distinguishes repayment and fifth to the priest or actual owner, with ram. Lean v0.88.0 cumulative PASS (754 jobs, 49,720 audited declarations, 110 regression files); 565 JCS tests PASS. [Semantic review](docs/LEVITICUS_PURIFICATION_REPARATION.md), [candidate](translation/leviticus-04-06-candidate.md), [ledger](evidence/leviticus-purification.json), [Lean receipt](formal/leviticus-purification-lean-receipt.json). Next: Leviticus 7–9.


## Checkpoint 071 — Leviticus 7–9: offering dispositions, installation and glory

98 drafts, 98 paired Hebrew/Swete displayed rows, 35 bounded-open readings, 44 exact bilingual controls, 40 scoped Lean theorems and three reused exact Hebrews 7 reception verses. Thanksgiving versus vow/freewill windows, distinct eater/offerer evaluation, designated portions, altar versus priest atonement, seven-day hand-filling and eighth-day service, Hebrew/Swete first beneficiary difference at 9:7, and public glory distinct from priestly entry. Lean v0.89.0 cumulative PASS (756 jobs, 50,032 audited declarations, 110 regression files); 579 JCS tests PASS. [Semantic review](docs/LEVITICUS_CONSECRATION_PRESENCE.md), [candidate](translation/leviticus-07-09-candidate.md), [ledger](evidence/leviticus-consecration.json), [Lean receipt](formal/leviticus-consecration-lean-receipt.json). Isabelle unchanged in this stream. Next: Leviticus 10–12.


## Checkpoint 072 — Leviticus 10–12: authorized service, holiness and purification

75 drafts, 75 paired Hebrew/Swete displayed rows, 27 bounded-open readings, 56 exact bilingual controls, one native written/read variant and one other OSHB note, 53 scoped Lean theorems and 11 exact new Nestle 1904 reception verses. Distinguish authorization, sacred/common and clean/unclean, priestly portions and contextual adjudication, food criteria, contact/carrying and material-specific dispositions, temporary postpartum status and access, means-specific offering and named purification result. Preserve Hebrew/Swete clean versus holy place at 10:14 and purification versus unclean blood at 12:4–5; 11:21 Ketiv and Qere. Lean v0.90.0 cumulative PASS (758 jobs, 50,453 audited declarations, 110 regression files); 597 JCS tests PASS. [Semantic review](docs/LEVITICUS_HOLINESS_DISTINCTION.md), [candidate](translation/leviticus-10-12-candidate.md), [ledger](evidence/leviticus-holiness.json), [Lean receipt](formal/leviticus-holiness-lean-receipt.json). Isabelle unchanged in this stream. Next: Leviticus 13–15.


## Checkpoint 073 — Leviticus 13–15: examination, purification and restoration

149 drafts, 149 paired Hebrew/Swete rows, 39 bounded-open readings, 54 exact bilingual controls, 54 scoped Lean theorems and 26 exact Nestle 1904 reception verses. Examination distinct from healing and restoration; reassessment and material-specific dispositions; Hebrew/Swete confinement, hair-color and house-spread contrasts; staged camp and tent reentry; means-dependent offerings; atonement for a house; distinguish temporary impurity, discharge and sanctuary defilement. Lean v0.91.0 cumulative PASS (760 jobs, 50,730 audited declarations, 110 regression files); 617 JCS tests PASS. [Semantic review](docs/LEVITICUS_EXAMINATION_RESTORATION.md), [candidate](translation/leviticus-13-15-candidate.md), [ledger](evidence/leviticus-examination.json), [Lean receipt](formal/leviticus-examination-lean-receipt.json). Isabelle unchanged in this stream. Next: Leviticus 16–18.


## Checkpoint 074 — Leviticus 16–18: atonement, blood, life and covenant conduct

80 drafts, 80 paired Hebrew/Swete rows, 32 bounded-open readings, 68 exact bilingual controls, 55 scoped Lean theorems, 43 exact Nestle 1904 reception verses and four prior hash-pinned context verses. Distinguish authorized entry, atonement targets, two goat dispositions, cleansing/sanctifying and confession/removal. Preserve Azazel, Hebrew/Swete blood-life formulation in 17:11, written/read hands in 16:21, displayed omission of the tenth day in 16:29. The flour purification offering and house atonement constrain universal claims. 18:5 recovered in Pauline reception; 18:24–29 warns Israel as prior nations. Lean v0.92.0 cumulative PASS (762 jobs, 51,184 audited declarations, 110 regression files); 639 JCS tests PASS. [Semantic review](docs/LEVITICUS_ATONEMENT_BLOOD_LIFE.md), [candidate](translation/leviticus-16-18-candidate.md), [ledger](evidence/leviticus-atonement.json), [Lean receipt](formal/leviticus-atonement-lean-receipt.json). Isabelle unchanged in this stream. Next: Leviticus 19–21.


## Checkpoint 075 — Leviticus 19–21: holiness, justice and priestly accountability

88 drafts, 88 aligned Hebrew/Swete rows, 41 bounded-open readings, 72 exact bilingual controls, 55 scoped Lean theorems and 48 selected Nestle 1904 reception verses. Provision for poor and sojourner distinguished from impartial adjudication; love of neighbor and resident sojourner, correction without hatred or vengeance, just wages and measures, concealment and divine accountability, ordinary versus high-priest exceptions, restricted ritual service with retained holy food. Preserve reception and edition differences, including 19:5, 19:26, 20:21 and 21:4–5. Lean v0.93.0 cumulative PASS (764 jobs, 51,669 audited declarations, 110 regression files); 661 JCS tests PASS. [Semantic review](docs/LEVITICUS_HOLINESS_JUSTICE_PRIESTHOOD.md), [candidate](translation/leviticus-19-21-candidate.md), [ledger](evidence/leviticus-holiness-justice.json), [Lean receipt](formal/leviticus-holiness-justice-lean-receipt.json). Isabelle unchanged in this stream. Next: Leviticus 22–24.


## Checkpoint 076 — Leviticus 22–24: acceptable offerings, appointed times and equitable law

100 drafts, 100 aligned Hebrew/Swete rows, 38 bounded-open readings, 76 exact bilingual controls, 54 scoped Lean theorems and 34 selected Nestle 1904 reception verses. Distinguish temporary impurity and entitlement, household conditions, restitution plus fifth, offering and age criteria, vow versus voluntary offering, appointed convocations and work restrictions, the fifty-day count and evening boundary, sanctuary bread, custody pending divine clarification and one rule for native and sojourner. Preserve 22:23, 23:11, 24:7 and 24:21 witness differences. Lean v0.94.0 cumulative PASS (766 jobs, 52,198 audited declarations, 110 regression files); 685 JCS tests PASS. [Semantic review](docs/LEVITICUS_APPOINTED_TIMES_EQUITABLE_LAW.md), [candidate](translation/leviticus-22-24-candidate.md), [ledger](evidence/leviticus-appointed-times.json), [Lean receipt](formal/leviticus-appointed-times-lean-receipt.json). Isabelle unchanged in this stream. Next: Leviticus 25–27.


## Checkpoint 077 — Leviticus 25–27: Jubilee, covenant and valuation

135 drafts, 135 aligned Hebrew/Swete rows, 32 bounded-open readings, 102 exact bilingual controls, 57 scoped Lean theorems and 31 selected Nestle 1904 reception verses. Distinguish land rest from eating, ancestral field from walled house, Levite exception, Israelite debt-service holder cases, explicit ancient acquisition asymmetry, conditional discipline from covenant annulment, vow valuations from intrinsic worth, ancestral versus purchased dedicated field, and produce versus herd tithe. Preserve 25:28, 25:30, 26:11, 26:41, 27:5, 27:19 and 27:23 witness differences. Lean v0.95.0 cumulative PASS (768 jobs, 52,728 audited declarations, 110 regression files); 712 JCS tests PASS. [Semantic review](docs/LEVITICUS_JUBILEE_COVENANT_VALUATION.md), [candidate](translation/leviticus-25-27-candidate.md), [ledger](evidence/leviticus-jubilee-covenant.json), [Lean receipt](formal/leviticus-jubilee-covenant-lean-receipt.json), [Leviticus coverage](evidence/leviticus-coverage-077.json). Isabelle unchanged in this stream. Next: Leviticus semantic reconciliation, then Numbers 1–3.


## Checkpoint 078 — Reconcile Leviticus and Numbers 1–3: census, camp and Levite substitution

Leviticus reconciliation: all 859 verse elements replayed against pinned full OSHB parent, 44 source files rehashed, 279 bounded-open rows preserved, 20 reversible terminology overlays, 10 semantic families, 74 exact anchors and 11 cross-module Lean theorems. Numbers: 139 candidates, 45 bounded-open rows, 81 exact bilingual controls, 51 scoped Lean theorems and 14 selected Nestle 1904 reception verses. Preserve chapter 1 Greek tribal content order, component aggregate mismatch 603,650 versus 603,550; chapter 2 offsetting subtotal mismatches; chapter 3 clan sums 22,300 Hebrew and 22,150 Greek versus stated 22,000. Named redemption arithmetic reconciles 273 × 5 = 1,365 against stated totals. Lean v0.96.0 PASS (772 jobs, 53,130 audited declarations, 110 regression files); 744 JCS tests PASS. [Review](docs/LEVITICUS_RECONCILIATION_NUMBERS_CENSUS.md), [Leviticus overlay](evidence/leviticus-reconciliation.json), [Leviticus preview](translation/leviticus-reconciliation-preview.md), [Numbers candidate](translation/numbers-1-3-candidate.md), [Numbers ledger](evidence/numbers-census-camp-levites.json), [Lean receipt](formal/reconciliation-numbers-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 4–6.


## Checkpoint 079 — Numbers 4–6: sanctuary service, restitution, Nazirite separation and blessing

107 candidates, 49 bounded-open rows, 91 exact bilingual source controls, 59 scoped Lean theorems, and 17 selected Nestle 1904 reception verses. Preserve thirty versus twenty-five lower service age, Hebrew subtotal 8,580 versus Greek 8,080 with common stated total 8,580, distinct priestly covering and individually assigned Kohathite carrying, principal plus fifth and separate ram, alternative states in jealousy referral (not proof of validity of ordeal), water-mention placement, Nazirite interruption and restoration versus completion, and speakers of blessing versus YHWH as giver. Lean v0.97.0 PASS (774 jobs, 53,634 audited declarations, 110 regression files); 771 JCS tests PASS. [Review](docs/NUMBERS_SANCTUARY_RESTITUTION_NAZIRITE.md), [candidate](translation/numbers-4-6-candidate.md), [ledger](evidence/numbers-sanctuary-restitution-nazirite.json), [Lean receipt](formal/numbers-sanctuary-restitution-nazirite-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 7–9.


## Checkpoint 080 — Numbers 7–9: dedication, consecration and guidance

138 candidates, 33 bounded-open rows, 187 exact bilingual source controls, 62 scoped Lean theorems, and 18 selected Nestle 1904 reception verses. Task-specific wagons and cattle, twelve dedication days, Hebrew aggregate silver 2,400 and gold 120, Greek explicit well-being goat subtotal 50 versus stated 60 (omissions in 7:29 and 7:41), Levite consecration and distinct census/service age predicates, Passover second-month exception, and cloud-state direction independent of elapsed time. Lean v0.98.0 PASS (776 jobs, 53,985 audited declarations, 110 regression files); 802 JCS tests PASS. [Review](docs/NUMBERS_DEDICATION_CONSECRATION_GUIDANCE.md), [candidate](translation/numbers-7-9-candidate.md), [ledger](evidence/numbers-dedication-consecration-guidance.json), [Lean receipt](formal/numbers-dedication-consecration-guidance-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 10–12.


## Checkpoint 081 — Numbers 10–12: signals, spirit and prophecy

87 candidates, 31 bounded-open rows, 81 exact bilingual source controls, 48 scoped Lean theorems, 17 selected Nestle 1904 reception verses. Preserve Hebrew two alarm clauses vs Swete four, refinement of camp ordering, collective burden-sharing, six ruach tokens across five verses, same lexical key with distinct contextual effect, Eldad and Medad prophesying away from the tent, open count and duration, Moses mouth-to-mouth and form/glory contrast, and Miriam readmission condition. Lean v0.99.0 PASS (778 jobs, 54,390 audited declarations, 110 regression files); 834 JCS tests PASS. [Review](docs/NUMBERS_SIGNALS_SPIRIT_PROPHECY.md), [candidate](translation/numbers-10-12-candidate.md), [ledger](evidence/numbers-signals-spirit-prophecy.json), [Lean receipt](formal/numbers-signals-spirit-prophecy-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 13–15.


## Checkpoint 082 — Numbers 13–15: witness, intercession, accountability

119 candidates, 43 bounded-open rows, 94 exact bilingual source controls, 56 scoped Lean theorems, 30 selected Nestle 1904 reception verses. Observation/feasibility counterexample, Genesis 6:4 Nephilim comparison, differentiation of attributed estimates, pardon with consequence, Caleb ruach, scoped adult denial and child entry, rescinded ascent, offering quantities and Greek omissions, inadvertent/high-handed distinction, awaiting ruling and remembrance sequence with tur exploration link. Lean v0.100.0 PASS (780 jobs, 54,773 audited declarations, 110 regression files); 870 JCS tests PASS. One intentional-unused-parameter lint warning recorded in receipt. [Review](docs/NUMBERS_WITNESS_INTERCESSION_ACCOUNTABILITY.md), [candidate](translation/numbers-13-15-candidate.md), [ledger](evidence/numbers-witness-intercession-accountability.json), [Lean receipt](formal/numbers-witness-intercession-accountability-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 16–18.


## Checkpoint 083 — Numbers 16–18: authority, mediation, inheritance

95 candidates, 33 bounded-open rows, 84 exact bilingual source controls, 45 scoped Lean theorems, 19 selected Nestle 1904 reception verses. Hebrew/Swete displayed numbering reconciled without erasing clause shifts. Assembly holiness assertion vs priestly assignment, sacred objects vs assigned mediation, ruach in relation to all flesh, Aaron staff sign, sanctuary liability vs Swete firstfruits, differentiated portions/redemption, distinct inheritance and tenth of tenth. Lean v0.101.0 PASS (782 jobs, 55,008 audited declarations, 110 regression files); 904 JCS tests PASS. Focused module warning-free. [Review](docs/NUMBERS_AUTHORITY_MEDIATION_INHERITANCE.md), [candidate](translation/numbers-16-18-candidate.md), [ledger](evidence/numbers-authority-mediation-inheritance.json), [Lean receipt](formal/numbers-authority-mediation-inheritance-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 19–21.


## Checkpoint 084 — Numbers 19–21: purification, Meribah, serpent

86 candidates, 37 bounded-open rows, 77 exact bilingual source controls, 48 scoped Lean theorems, 18 selected Nestle 1904 reception verses. Named purity-agent transitions, two-day/ evening boundary, nephesh contextual roles, Lev.14 materials comparison, Horeb strike vs Meribah speak command and water-output non-factorization, malakh referent distinction, vestment transfer, passage cases, seraph/bronze and John 3 lifting reception. Lean v0.102.0 PASS (784 jobs, 55,368 audited declarations, 110 regression files); 940 JCS tests PASS. Focused module warning-free. [Review](docs/NUMBERS_PURIFICATION_MERIBAH_SERPENT.md), [candidate](translation/numbers-19-21-candidate.md), [ledger](evidence/numbers-purification-meribah-serpent.json), [Lean receipt](formal/numbers-purification-meribah-serpent-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 22–24.


## Checkpoint 085 — Numbers 22–24: Balaam, blessing, oracles

96 candidates, 37 bounded-open rows, 86 exact bilingual source controls, 43 scoped Lean theorems, 15 selected Nestle 1904 reception verses. Conditional travel vs speech restriction, anger retained, satan adversarial role, observer-specific sight reports, reward-independent word authorization, three blessing rounds, Swete spirit addition, nephesh death, ruach upon/in, omen vs serpent annotations, Genesis 6 relenting and Genesis 12/27/49 blessing and royal motifs, Agag/Gog and sceptre/man witness divergence. Lean v0.103.0 PASS (786 jobs, 55,756 audited declarations, 110 regression files); 980 JCS tests PASS. Focused module warning-free. [Review](docs/NUMBERS_BALAAM_BLESSING_ORACLES.md), [candidate](translation/numbers-22-24-candidate.md), [ledger](evidence/numbers-balaam-blessing-oracles.json), [Lean receipt](formal/numbers-balaam-blessing-oracles-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 25–27.


## Checkpoint 086 — Numbers 25–27: Peor, census, succession

107 candidates, 31 bounded-open rows, 90 exact bilingual source controls, 48 scoped Lean theorems, 15 selected Nestle 1904 reception verses. Shared Swete 26:1 and reordered tribal blocks; 601,730 stated in both with a 30,800 Swete component shortfall. Separate Levites, named exceptions, Korah sons spared, covenant of peace and priesthood, atonement, conditional inheritance fallback, petition adjudication, ruach and succession, priestly inquiry distinction. Reception count kept separate. Lean v0.104.0 PASS (788 jobs, 55,910 audited declarations, 110 regression files); 1018 JCS tests PASS. Focused module warning-free. [Review](docs/NUMBERS_PEOR_CENSUS_SUCCESSION.md), [candidate](translation/numbers-25-27-candidate.md), [ledger](evidence/numbers-peor-census-succession.json), [Lean receipt](formal/numbers-peor-census-succession-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 28–30.


## Checkpoint 087 — Numbers 28–30: appointed offerings, vows

87 candidates, 23 bounded-open rows, 101 exact bilingual source controls, 45 scoped Lean theorems, 21 selected Nestle 1904 reception verses. Native verse boundary shift at Hebrew 30:1 vs Swete 29:40; additive daily, Sabbath, monthly and feast offerings; seven-day descending bull counts and separate eighth assembly; explicit and computed calendar dates; links to Exodus 29, Leviticus 16 and 23, Numbers 6 and 15; afflicting and binding nephesh; spoken obligations, hearing-day silence and annulment, later liability divergence. Lean v0.105.0 PASS (790 jobs, 56,147 audited declarations, 110 regression files); 1063 JCS tests PASS. Focused module warning-free. [Review](docs/NUMBERS_APPOINTED_OFFERINGS_VOWS.md), [candidate](translation/numbers-28-30-candidate.md), [ledger](evidence/numbers-appointed-offerings-vows.json), [Lean receipt](formal/numbers-appointed-offerings-vows-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 31–33.


## Checkpoint 088 — Numbers 31–33: accountability, inheritance, journey

152 candidates, 59 bounded-open rows, 119 exact bilingual source controls, 46 scoped Lean theorems, 28 selected Nestle 1904 reception verses. Explicit later Balaam–Peor attribution, purification and nephesh/kipper, two inventory levies, divergent Swete sheep subtotal, named priest/Levite recipients, conditional eastern grant and fallback, spoken obligation and discouragement lemma, prior generation accountability, itinerary occurrence counts and extra Greek transition, Aaron chronology, relative size and lot. Lean v0.106.0 PASS (792 jobs, 56,332 audited declarations, 110 regression files); 1110 JCS tests PASS. Focused module warning-free. [Review](docs/NUMBERS_ACCOUNTABILITY_INHERITANCE_JOURNEY.md), [candidate](translation/numbers-31-33-candidate.md), [ledger](evidence/numbers-accountability-inheritance-journey.json), [Lean receipt](formal/numbers-accountability-inheritance-journey-lean-receipt.json). Isabelle unchanged in this stream. Next: Numbers 34–36 and book reconciliation.


## Checkpoint 089 — Numbers complete and reconciled

Numbers 34–36: 76 candidates, 32 bounded-open, 48 bilingual controls and 50 scoped Lean theorems. Whole book: 1,289 candidates, 1,288 distinct displayed Greek rows, 453 bounded-open decisions, 1,139 controls, 601 segment theorems and 20 reconciliation theorems, 177 distinct NT reception verses, 27 reversible terminology refinements. All 12 ledgers and 60 source files rehashed; independent parent Hebrew source structure verified. Lean v0.107.0 PASS (796 jobs, 56,608 audited declarations, 110 regression files); 1122 JCS tests PASS. [Closing chapters](docs/NUMBERS_BOUNDARIES_REFUGE_INHERITANCE.md), [book reconciliation](docs/NUMBERS_BOOK_RECONCILIATION.md), [book preview](translation/numbers-reconciliation-preview.md), [book evidence](evidence/numbers-reconciliation.json), [Lean receipt](formal/numbers-boundaries-refuge-inheritance-lean-receipt.json). Next: Deuteronomy 1–3.
