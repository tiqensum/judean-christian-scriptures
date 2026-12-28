# Evidence governance

## SILO application boundary
This adapter applies the project-specific model → probe → repair → verify loop to translation hypotheses. It is not the SILO production runtime or an assertion of formal verification.

- MODEL: capture the proposed reading, pinned source blob, verse and source token identifiers, and competing readings.
- PROBE: choose discriminating tests (morphology, syntax, parallel usage, contrastive sense, textual witness).
- REPAIR: revise candidate wording if the test undermines it. Do not overwrite the competing hypothesis or hide the reason.
- VERIFY: require fresh source-level evidence, a completed variant review, independent human linguistic review, and specific approval for the exact candidate revision. If any condition is absent, remain draft or blocked.

## Evidence rules
A source anchor says exactly where the Hebrew is. It does not establish that a semantic claim has been confirmed. Morphological labels are unverified annotations; models, repeated quotations and summaries are not independent witnesses. Distinguish an ancient primary witness, digital transcription, derived annotation and interpretation. Independence and coverage must be assessed by reviewers.

## State transitions
Draft → linguistic_review → variant_review → approved. Disputed readings can remain unresolved. A revision after approval invalidates review receipts for that candidate. Reports cannot promote themselves. This bootstrap includes a mechanical gate and schema, not a cryptographic identity system or access-controlled workflow. Human review receipts are administrative records and must be verified externally before publication.

## Release gate
Validate coverage and exact source identity; require an approved record for every verse in declared release scope, independent human review, explicit variant-review completion including witnesses and reasoning, and an approval bound to the candidate hash. A machine gate passing is necessary, not sufficient. The entire pilot remains open to correction.

## Seedbed dependency control
Maintain source-bound seed IDs with competing hypotheses, falsifiers, contextual occurrence coverage, reception relationships, candidate hashes and explicit limits. A scoped preferred draft is not a doctrinal or release verdict. Reopen dependent decisions when a seed changes; do not silently propagate lexical uniformity. Preserve private research provenance outside this public repo; publish independently inspectable source evidence and its derivation. See [method](docs/GENESIS_SEEDBED.md).

## Structural promise dependencies
The [promise structure graph](evidence/promise-structure.json) establishes Abrahamic and Davidic source-bound axes alongside the Genesis life/death seed. Review affected downstream nodes when a seed changes; distinguish direct Hebrew source, explicit Greek reception, scope distinctions and hypothesis bridges. Never enforce a proposed theological conclusion against materially contrary wording or conflate fulfillment, heirship and personal receipt.

## Flood and covenant dependency control

[GEN-FLOOD-005](docs/FLOOD_COVENANT.md) records contextual breath/life, identity, timing, blood, covenant and family-oracle controls. The Noahic covenant is structurally related to but distinct from Abrahamic and Davidic promises. Preserve witness-specific differences and reopen dependent candidate hashes when new evidence changes a reading.

## Cross-project seedbed handoff

The [shared seedbed dossier](docs/SHARED_SEEDBED.md) assigns stable observation and premise IDs and binds the current draft hashes to exact source locators. Reuse the same evidence packet across independent proof assistants, but keep their proof receipts, semantic review and editorial review separate. A source edit or changed candidate invalidates dependent receipts; unresolved conditional bridges cannot promote a translation or prove that a hypothesis is true.
