# Genesis 13–15: inheritance, covenant, priesthood and reckoning
**Working candidate v0.9 — not approved.** This increment follows the existing Hebrew-first Genesis seedbed and Abraham/David structural promise dossier. Genesis 13–15 adds 63 verse candidates with source token IDs, candidate hashes, ambiguity notes and alternatives. Language and textual readings remain open to correction.

## Consequential constraints
| Anchor | Observation and candidate consequence | Discriminating test / remaining question |
|---|---|---|
| 13:11,14–17 | Lot chooses; after separation YHWH gives the promise to Abram. 13:15 names the addressee AND his offspring, while 13:17 WLC repeats the personal grant. Collective dust comparison in 13:16. | Swete 13:17 adds offspring and duration; preserve witnesses separately. Joshua 21:43–45 and Acts 7:5 distinguish historical national realization and personal receipt; the future-receipt and restored-life inference remains conditional. |
| 14:18–22 | Melchizedek is king of Salem and priest of El Elyon. Blessing and tenth are separate clauses; 14:20 is pronominal. 14:22 Hebrew identifies YHWH with the title used in the blessing. | Hebrews 7:2,4 names Abraham as giver; 7:3 uses likeness wording and genealogical descriptions. Genesis does not itself specify Melchizedek's genealogy, prior state or identity with Jesus. Probe Ps 110:4 and Heb 5–7 as reception instead of inserting them into the Hebrew. Qnh (possess/acquire/create) and Swete's ktizo remain a semantic comparison. |
| 14:16,21 | Nephesh is a collective contrasted with goods: the people who were taken and returned. This extends the prior 12:5 persons/12:13 life controls. | Compare 46:26–27 and the broader nephesh dossier. It constrains local sense but does not independently settle consciousness after death. |
| 15:4–6 | Heir from Abram's own body; stars reinforce collective offspring. The Hebrew reckoning verb is active 3ms with feminine object suffix and pronominal recipient. | The default contextual reading is YHWH reckoning Abram's trust as righteousness, but Hebrew subject is not explicitly named. Swete and Rom 4:3, Gal 3:6, Jas 2:23 use passive reckoning. Preserve active clause, note alternative parses and later reception. Do not infer an entire doctrine from the passive. |
| 15:13–16 | 400-year description, Abram’s personal burial, and a fourth-generation return are distinct reports. | Acts 7:6 retains 400; Gal 3:17 describes 430 from ratified covenant to Law; compare Exod 12:40 witness-specific durations. No automatic endpoint equality or 100-year generation. Burial idiom alone does not prove an intermediate-state ontology. |
| 15:18–21 | Covenant-making and Hebrew first-person completed-form grant are narrated; Swete has future grant. | Preserve the source aspect and separate grant, possession and eventual receipt. A geographic identification and textual variant study is still required; no modern political boundaries are derived. |

## Three working accounts
- A: all grant language is exhausted in historical descendants' possession. Predicts explicit evidence that personal promise is fulfilled through them alone; challenged by 13:15, 17 and Acts 7:5.
- B: historical realization is real and personal receipt remains outstanding, requiring life for the deceased recipient if future receipt is established. Predicts continuing personal/heir language even after national possession; probe Heb 11:13–16,39–40 and resurrection texts. Do not turn the model into an axiom.
- C: grant is a legal/relational status distinct from both possession and future personal occupation. Predicts grant language can be used truthfully while possession is absent, without alone fixing how or when a personal recipient receives it. This remains compatible with the Hebrew qatal and Acts 7:5, and requires a separate contextual probe of inheritance/possession.
Current disposition: retain all explicitly named recipients, original grant wording, historical realization and later reception as distinct data. Do not settle the global fulfillment question solely by translating a Hebrew verb.

## Cross-engine interface
The same packet binds candidate hashes to exact OSHB source IDs, selected 15 ordered token vectors (15 paired obligations), and 12 exact Greek phrase-presence checks. Five paired finite-model obligations exhibit non-entailment or compatibility in explicitly small domains: grant vs receipt, collective member vs representative, unspecified pronominal assignments, duration vs endpoint, burial vs later receipt. Their witnesses test logical inferences, not linguistic truth; the lexical and narrative premises remain separately sourced. Neither kernel can authenticate a manuscript or approve a translation.

- [Candidate/source bridge](../evidence/genesis-13-15-bridge.json)
- [Lean](../formal/GenesisPromiseBridge.lean) • [Isabelle](../formal/Genesis_Promise_Bridge.thy) • [verifier](../tools/genesis_promise_bridge.py)
- Upstream Lean candidate: modules AbramPromiseHebrew, AbramPromiseReception, AbramPromiseTiming; Isabelle candidate: Promise_Restoration, Canonical_Spine, Covenant_Choice and Faith_Law_Spirit. This is an integration slice, not a replacement of the cumulative candidates.
- Review the release-gate result separately. No human, variant or publication approval has been granted.

Next: Genesis 16–17 requires differentiating household status, bodily descent, named covenant line, circumcision, duration of covenant, and the inheritance of the land. Retain distinct treatment of Ishmael and Isaac without collapsing either into an imported doctrine.

## Verification receipt — December 28, 2026 (America/Chicago)
- JCS: 382 draft verses across Genesis 1–15, 1,533 pinned source verses; 29/29 tests pass on both local Python and L-TUNNELL. Full source, draft-hash, 15 selected word vectors and 12 Greek reception phrase checks pass. Release check exits 1 as intended: all 382 candidates remain blocked for independent review and variant collation.
- Lean 4.36.0, L-TUNNELL WSL: `lean -E hasSorry formal/GenesisPromiseBridge.lean` PASS. All 20 named obligations compiled; `#print axioms` for each showed only standard Lean axioms (propext; additionally Classical.choice and Quot.sound for the representative/list witness), no project axioms or proof placeholders.
- Isabelle2026, L-TUNNELL WSL: independent HOL session JCS_Abram_Bridge, `quick_and_dirty=false`, PASS, 20 named lemmas; no sorry, oops, axiomatization, or evaluation oracle in this theory.
- Exact tested Lean SHA-256: 49678578a4ea767d1a6169d491c7218d1f9714353db1a207ea0f27ad44da063b. Isabelle SHA-256: a40c1ffc33f05d8f50d47d225d8dd4741efc2decc412586c39cd39c577aca246. Candidate/source packet SHA-256: 8bad201597d65308a1ec57490c89d3ed151811c13f3b2c070e5147b0d4690648.
- These are scoped kernel checks, not independently derived theological propositions or global Lean–HOL equivalence. The cumulative candidates are versioned separately.
