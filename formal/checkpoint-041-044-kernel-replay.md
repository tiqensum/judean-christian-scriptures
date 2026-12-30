# Checkpoints 041–044 — focused dual-kernel replay

**2026-12-30T21:41:41Z–21:42:26Z. FOCUSED BOTH PASS. Translation release remains BLOCKED.**

Input revision: `93ecdced6b30208ccd4655d39039826e2f9c7537`. All eight original proof sources matched their pinned SHA-256 checksums. All 49 matched obligation names were checked for presence. This is a fresh focused replay of four independent modules/theories, not a new cumulative project reconstruction, semantic equivalence proof, philological approval, or human translation approval.

| Checkpoint | Paired obligations | Lean | Isabelle |
|---|---:|---|---|
| 41 | 13 | PASS | PASS |
| 42 | 12 | PASS | PASS |
| 43 | 12 | PASS | PASS |
| 44 | 12 | PASS | PASS |

Lean 4.36.0 (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`): `lean -E hasSorry` on each of the four unchanged source files; all exit 0. Isabelle2026: four theories importing Main in one fresh HOL session, `isabelle build -v -o quick_and_dirty=false -o threads=1 -D .`; exit 0, 30 seconds reported elapsed. No proof admission was introduced.

## Repair history

Initial replay passed Lean and failed Isabelle. Babel passed unchanged; Noah had a parser conflict because `judgment` is an Isabelle keyword, and three record countermodel obligations failed to instantiate. Later attempts isolated the cause: Isabelle record selectors admit extensible record schemes unless the type is fixed. Lean quantifies over closed structures.

- Noah: rename local datatype to `judgment_kind`, explicitly instantiate counterexample witnesses and specify `world_state` in `acceptance_not_eradication`.
- Abraham: specify the closed `genealogy` type in `no_record_not_no_parents`; instantiate the documented counterexample explicitly.
- Hagar: specify the closed `response` type in `sign_does_not_entail_heart`; instantiate the documented counterexample explicitly.

These scope repairs align Isabelle with the existing Lean propositions rather than asserting a wider extensible-record generalization. Definitions, named countermodels, intended logical relations and Lean sources are retained. No textual/translation changes.

## Source checksums

| Source | Original SHA-256 | Verified final SHA-256 |
|---|---|---|
| `formal/NoahCovenant.lean` | `d00390aede430d9bb7bba9ae9d2ff71a36e72fe04a7fea8c2370346014b24385` | `d00390aede430d9bb7bba9ae9d2ff71a36e72fe04a7fea8c2370346014b24385` |
| `formal/Noah_Covenant.thy` | `2894c61f4b09962d5c95c1efe8f76aba4a016c856fc858fe4b60509d1ba60fc1` | `34e90d7ec8b2be966cd432eaf425ff3a326de0d75fe4a15c1e293b4ec688780b` |
| `formal/BabelNations.lean` | `2798266fa550cc1c822b10574484750ea62eeb39b0f6c351bc5f24f046f89cfd` | `2798266fa550cc1c822b10574484750ea62eeb39b0f6c351bc5f24f046f89cfd` |
| `formal/Babel_Nations.thy` | `f3652e1b56428769c6c987b49933445d58882ede054caa7f65db75cbc8df44fa` | `f3652e1b56428769c6c987b49933445d58882ede054caa7f65db75cbc8df44fa` |
| `formal/AbrahamInheritancePriesthood.lean` | `4daf8fd9bfffa2bc44055c50eecad40a72b4c5c39eee062b8b54176d9d124d3c` | `4daf8fd9bfffa2bc44055c50eecad40a72b4c5c39eee062b8b54176d9d124d3c` |
| `formal/Abraham_Inheritance_Priesthood.thy` | `98809bdc7ee3845b82686797eabbf4ece14cceb7ee32063bfc2322100861fe17` | `30b8137c179b8f24be114c11ccdfed4570b51a3a9b7be60ac833ee36140a4c22` |
| `formal/HagarAgencyElection.lean` | `0b57b3910317af441b0e90be1a71612fd98e47950f5b943ea92aba4149895227` | `0b57b3910317af441b0e90be1a71612fd98e47950f5b943ea92aba4149895227` |
| `formal/Hagar_Agency_Election.thy` | `6d0a64ab5900dc41bf2d6d9eeaa09ac2ee767ec90c32bde03067bfa12e536616` | `f79fb481bccb402f949f0ca7f600f7e2d937dae5d60adccc6716fbae9146e171` |

## Observed replay end

```
MATCHED NoahCovenant.lean Noah_Covenant.thy 13
MATCHED BabelNations.lean Babel_Nations.thy 12
MATCHED AbrahamInheritancePriesthood.lean Abraham_Inheritance_Priesthood.thy 12
MATCHED HagarAgencyElection.lean Hagar_Agency_Election.thy 12
PAIRED_OBLIGATIONS 49
LEAN_PASS NoahCovenant.lean
LEAN_PASS BabelNations.lean
LEAN_PASS AbrahamInheritancePriesthood.lean
LEAN_PASS HagarAgencyElection.lean
Finished JCS_Checkpoint_041_044
ISABELLE_EXIT=0
LEAN_EXIT=0
DUAL_KERNEL_FOCUSED_PASS
```

Reproduce from the repaired pinned sources with Lean 4.36.0 and Isabelle2026. In a fresh session directory copy the four `.thy` files and create a ROOT with session `JCS_Checkpoint_041_044 = HOL +`, options `[quick_and_dirty = false]`, and theories Noah_Covenant, Babel_Nations, Abraham_Inheritance_Priesthood, Hagar_Agency_Election. Run the commands above. The local raw replay logs and repair scripts are retained on the verification machine.

**Remaining gates:** cumulative project rebuild/import integration, broader semantic concordance, human review and manuscript-variant verification. Focused proofs establish only their formalized relations, conditional on the encoded interpretation/model.
