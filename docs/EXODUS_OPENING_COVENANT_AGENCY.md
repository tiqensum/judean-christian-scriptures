# Checkpoint 056 — Exodus 1–3: covenant, oppression, rescue and commission

## Scope and continuity

Genesis 055 is preserved without rerunning semantic analyses. This checkpoint extends the Hebrew-primary JCS candidate through 69 Hebrew-native Exodus verses. All 69 have an explicit source-linked decision; 22 are marked open. Genesis seedbed witnesses (1:28; 15:13–16; 17:7–8; 26:3–4; 28:13–15; 46:1–7; 47:27; 50:24–25) supply contextual constraints, not new axioms.

Source strings are the exact chapter projection of the existing ScriptureLean v0.73.0 OSHB, Swete and Nestle 1904 corpus; the registry records parent and selection hashes. This is a new translation and decision ledger from the already retained editions, not an independent manuscript collation. Hebrew and Swete native verse labels for these three chapters align; wording differences remain separate.

## Semantic transitions

* Genesis 47:27 → Exodus 1:7: multiplication continues across Joseph's death. Pharaoh's reported threat assessment (1:9–10) is separate from independently demonstrated Israelite intentions. Coercive labor fails to prevent multiplication in this narrative. No universal law about oppression follows.
* Exodus 1:17–21: fear of God governs the midwives' refusal to carry out the king's order. Narration of their explanation is not independent verification of it. Preserve Hebrew house-making actor and Swete's different actor.
* Exodus 2:3–10: tevah connects the child's vessel lexically with Noah's vessel but does not collapse their size, purpose or events. Compassion crosses group identity; nurturance, adoption and ancestry remain distinguishable.
* Exodus 2:14 → 3:10 → Acts 7:35: earlier challenged authority and later divine commission are temporally distinct. Acts explicitly calls Moses ruler and deliverer; the Hebrew account retains its own wording. The Midian rescue does not independently establish a national commission.
* Genesis 50:24–25 → Exodus 2:24 and 3:16: remembrance of covenant, attendance/visitation (paqad) and concrete deliverance carry Abrahamic inheritance forward. The remembered covenant is identified by the patriarchs. Remembering does not independently establish that God previously forgot.
* Exodus 3:2–6: messenger appears, YHWH sees and God speaks; source preserves speaker labels and Acts' angel/voice reception. Agency roles do not identify ontology uniquely. Preserve sacred-ground constraint and Moses' hineni.
* Exodus 3:12–15: ehyeh in the promise of presence constrains 3:14. Working choice “I will be what I will be”; present and prospective alternatives explicitly open. Swete's ego eimi ho on is a differentiated Greek rendering. John 8:58 shares ego eimi vocabulary but does not reproduce ho on. Gospel resurrection argument cites 3:6; preserve the argument separately from the Hebrew text.
* Exodus 3:8, 10, 12, 17: deliverance from Egypt, entry into promised land, and service of God are distinct stages. The common Hebrew root avad spans enforced labor and service to God with different agent/object relations.
* Exodus 3:19–22: prediction of royal refusal and subsequent striking are separately scoped. Preserve the contested strong-hand construal, favor, requesting goods, and final transfer without supplying an unstated legal rationale.

## Formal scope

The existing `ScriptureLean.Studies.Exodus.ExodusOpeningReception` module already checks Hebrew, Swete and Nestle clause anchors and scoped relations for Acts 7, Hebrews 11, the Gospel resurrection citations, John 8:58 and later Exodus 4. Reuse that module unchanged. `OpeningCovenantAgency.lean` adds finite models and non-identification obligations for the opening three chapters. These are logical compatibility/underdetermination checks within declared model types; they do not prove the historical truth of the events or select theological conclusions. The formal receipt reports the actual build.

## Evidence layout

* `sources/exodus-opening/decisions.tsv` — candidate and contextual basis per verse.
* `evidence/exodus-opening.json` — parallel native labels, exact source strings, hashes and bounded alternatives.
* `translation/exodus-01-03-candidate.md` — complete working draft.
* `tools/exodus_opening.py` and `tests/test_exodus_opening.py` — reproducibility and fail-closed checks.

Isabelle remains paused. Next scope: Exodus 4–6, including return, firstborn sonship, covenant name, Pharaoh's response and the hardening sequence as it develops.
