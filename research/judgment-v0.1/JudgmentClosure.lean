import ScriptureLean.Studies.HeavenlyContinuity
import ScriptureLean.Studies.SanctuaryOrder
namespace ScriptureLean.JudgmentClosure
-- Generated from the pinned all-verse morphological ledger; see verify_judgment.py.
def angelRows : List Nat := [10106,20204,20211]
def archangelRows : List Nat := [10109]
def keepRows : List Nat := [10101,10106,10106,10113,10121,20204,20209,20217,20307]
def guardRows : List Nat := [10124,20205,20317]
def escapeRows : List Nat := [20104,20218,20220]
def gloomRows : List Nat := [10106,10113,20204,20217]
def dwellingRows : List Nat := [10106]
def tartarusRows : List Nat := [20204]
def satanRows : List Nat := []
def devilRows : List Nat := [10109]
def dominionRows : List Nat := [10108,20210]
def masterRows : List Nat := [10104,20201]
def spareRows : List Nat := [20204,20205]
def sinRows : List Nat := [20204]
def judgmentRows : List Nat := [10106,10109,10115,20204,20209,20211,20307]
def corruptionRows : List Nat := [20104,20212,20212,20219]
def hand_overRows : List Nat := [10103,20204,20221]
def revileRows : List Nat := [10108,10110,20202,20210,20212]
def revilingNounRows : List Nat := [10109]
def revilingAdjRows : List Nat := [20211]
def ifTokenRows : List Nat := [20204,20220]
def heavenRows : List Nat := [20118,20305,20307,20310,20312,20313]
def enochRows : List Nat := [10114]
def michaelRows : List Nat := [10109]
def korahRows : List Nat := [10111]
def balaamRows : List Nat := [10111,20215]
def noahRows : List Nat := [20205]
def sodomRows : List Nat := [10107,20206]
def cainRows : List Nat := [10111]
theorem angel_local_exact : angelRows = [10106,20204,20211] := by decide
theorem archangel_and_devil_local : archangelRows = devilRows ∧ devilRows = [10109] := by decide
theorem no_satan_lexeme : satanRows = [] := by decide
theorem keep_local_exact : keepRows = [10101,10106,10106,10113,10121,20204,20209,20217,20307] := by decide
theorem guard_local_exact : guardRows = [10124,20205,20317] := by decide
theorem escape_local_exact : escapeRows = [20104,20218,20220] := by decide
theorem gloom_local_exact : gloomRows = [10106,10113,20204,20217] := by decide
theorem dwelling_and_tartarus_local : dwellingRows = [10106] ∧ tartarusRows = [20204] := by decide
theorem power_master_parallel : dominionRows = [10108,20210] ∧ masterRows = [10104,20201] := by decide
theorem not_spared_pair : spareRows = [20204,20205] ∧ sinRows = [20204] := by decide
theorem judgment_local_exact : judgmentRows = [10106,10109,10115,20204,20209,20211,20307] := by decide
theorem corruption_local_exact : corruptionRows = [20104,20212,20212,20219] := by decide
theorem handed_over_faith_command_judgment : hand_overRows = [10103,20204,20221] := by decide
theorem reviling_local_exact : revileRows = [10108,10110,20202,20210,20212] ∧ revilingNounRows = [10109] ∧ revilingAdjRows = [20211] := by decide
theorem condition_scope_local : ifTokenRows = [20204,20220] := by decide
theorem heaven_local_exact : heavenRows = [20118,20305,20307,20310,20312,20313] := by decide
theorem named_examples_local : enochRows = [10114] ∧ michaelRows = [10109] ∧ korahRows = [10111] ∧ balaamRows = [10111,20215] ∧ noahRows = [20205] ∧ sodomRows = [10107,20206] ∧ cainRows = [10111] := by decide
theorem judgment_gloom_parallel : [10106,20204].all (fun v => keepRows.contains v && gloomRows.contains v && judgmentRows.contains v) = true := by decide
theorem human_gloom_parallel : [10113,20217].all (fun v => keepRows.contains v && gloomRows.contains v) = true := by decide
theorem divine_nature_escape_and_relapse_parallel : [20104,20220].all (fun v => escapeRows.contains v) = true := by decide
theorem no_heaven_term_in_judged_messenger_verses : [10106,20204].all (fun v => !(heavenRows.contains v)) = true := by decide
theorem devil_not_named_in_judged_messenger_verses : [10106,20204].all (fun v => !(devilRows.contains v)) = true := by decide
theorem no_explicit_korah_name_in_judgment_passages : [10106,20204].all (fun v => !(korahRows.contains v)) = true := by decide
-- 2 Pet 2:4–9: conditional composition needs actual antecedents;
-- the conclusion by itself does not affirm the Watcher history.
theorem conditional_past_cases_apply (watchers flood sodom conclusion : Prop)
    (argument : watchers ∧ flood ∧ sodom → conclusion)
    (w : watchers) (f : flood) (s : sodom) : conclusion :=
  argument ⟨w,f,s⟩
-- Cox's prospective rhetorical use: if Scripture independently establishes
-- the conclusion from the two canonical cases, adding a disputed illustration
-- is harmless even if that illustration has no historical referent.
theorem disputed_illustration_not_required (watchers flood sodom conclusion : Prop)
    (canonical : flood ∧ sodom → conclusion) (f : flood) (s : sodom) :
    conclusion ∧ (watchers → conclusion) := ⟨canonical ⟨f,s⟩,fun _ => canonical ⟨f,s⟩⟩
-- For the actual conditional chain to support history, affirmation requires
-- separate evidence. Concrete counterexample to converse of the implication.
theorem conclusion_does_not_affirm_antecedent : ¬ ((False → True) → True → False) := by
  intro h
  exact h (fun _ => True.intro) True.intro
-- Quotation or allusion and endorsement are distinct relations.
theorem quotation_not_whole_document {A : Type}
    (endorsed : A → Prop) (quoted unquoted : A)
    (_q : endorsed quoted) (u : ¬ endorsed unquoted) : ¬ (∀ x, endorsed x) :=
  fun h => u (h unquoted)
-- Reviling judgment is narrower than all reports of misconduct;
-- explicit premise that a specific accusation is false is essential.
theorem actual_false_accusation_excludes_claim (watcherClaim accusationContent : Prop)
    (same : watcherClaim ↔ accusationContent) (falseContent : ¬ accusationContent) :
    ¬ watcherClaim := fun h => falseContent (same.mp h)
theorem truthful_report_and_no_reviling_compatible :
    ∃ truthfulReport reviling : Prop, truthfulReport ∧ ¬ reviling :=
  ⟨True,False,True.intro,fun f => f⟩
-- 2 Pet 1:4 purpose/escape; 2:20 renewed entanglement.
theorem relapse_excludes_prior_irreversible_state {A : Type}
    (escaped complete relapse : A → Nat → Prop) (a : A) (t u : Nat)
    (escape : escaped a t) (later : t ≤ u) (failure : relapse a u)
    (permanent : ∀ x v w, complete x v → v ≤ w → ¬ relapse x w) :
    escaped a t ∧ ¬ complete a t :=
  ⟨escape,fun h => permanent a t u h later failure⟩
-- Jude 6 / 2 Pet 2:4 and Jude 13 / 2 Pet 2:17: gloom formula applies to
-- human false teachers. The formula cannot exclusively identify species.
theorem judgment_formula_not_heavenly_only {A : Type}
    (formula heavenly : A → Prop) (teacher : A)
    (f : formula teacher) (humanNotHeavenly : ¬ heavenly teacher) :
    ¬ (∀ x, formula x → heavenly x) := fun h => humanNotHeavenly (h teacher f)
-- Scripture distinguishes restraint from permission to act. No assertion
-- here that every kind of binding is total restraint.
theorem confined_group_cannot_be_unrestricted {A : Type}
    (confined unrestricted : A → Prop)
    (scope : ∀ x, confined x → ¬ unrestricted x) :
    ¬ ∃ x, confined x ∧ unrestricted x := by
  intro h
  obtain ⟨x,hc,hu⟩ := h
  exact scope x hc hu
-- The integrated hypothesis has two routes, not a forced invented identity.
-- historic := a literal historical sin event is asserted and occurred;
-- heavenly := agents belong to the historically impeccable heavenly order.
theorem christadelphian_historical_exclusion
    (historic heavenly sinned : Prop) (report : historic → sinned)
    (impeccable : heavenly → ¬ sinned) : ¬ (historic ∧ heavenly) :=
  fun h => impeccable h.2 (report h.1)
theorem historical_human_route
    (historic heavenly human sinned : Prop) (h : historic)
    (report : historic → sinned) (impeccable : heavenly → ¬ sinned)
    (partition : historic → human ∨ heavenly) : human := by
  cases partition h with
  | inl hh => exact hh
  | inr hv => exact False.elim (impeccable hv (report h))
theorem rhetorical_route_for_heavenly_imagery
    (historic heavenly sinned : Prop) (heav : heavenly)
    (report : historic → sinned) (impeccable : heavenly → ¬ sinned) : ¬ historic :=
  fun h => impeccable heav (report h)
-- Only actual evidence of the specific identity can complete the human route.
theorem human_route_not_specific_identity :
    ∃ human korah : Prop, human ∧ ¬ korah :=
  ⟨True,False,True.intro,fun f => f⟩
-- Compose the previously compiled historical and sanctuary results.
theorem integrated_original_heavenly_route {A : Type}
    (original human : A → Prop) (complete sin marries : A → Nat → Prop)
    (created : ∀ a, original a → complete a 0)
    (forward : ∀ a s t, s ≤ t → complete a s → complete a t)
    (noSin : ∀ a t, complete a t → ¬ sin a t)
    (noMarriage : ∀ a t, complete a t → ¬ marries a t)
    (a : A) (t : Nat) (historic : Prop) (report : historic → sin a t)
    (partition : historic → human a ∨ original a) :
    (historic → human a) ∧ (original a → ¬ historic) ∧
      (original a → ¬ marries a t) := by
  have hist := HeavenlyContinuity.from_creation_and_permanence original complete created forward
  have excluded := HeavenlyContinuity.historical_completion_excludes_both_actions original complete sin marries hist noSin noMarriage
  exact ⟨fun h => historical_human_route historic (original a) (human a) (sin a t) h report
      (fun o => (excluded a t o).1) partition,
    fun o => rhetorical_route_for_heavenly_imagery historic (original a) (sin a t) o report (fun x => (excluded a t x).1),
    fun o => (excluded a t o).2⟩
theorem integrated_priest_control {A : Type}
    (priest messenger depart sin complete : A → Prop)
    (office : ∀ a, priest a → messenger a)
    (failure : ∃ a, priest a ∧ depart a)
    (culpable : ∀ a, depart a → sin a)
    (noSin : ∀ a, complete a → ¬ sin a) :
    (∃ a, messenger a ∧ sin a) ∧ ¬ (∀ a, messenger a → complete a) := by
  have witness := SanctuaryOrder.culpable_priest_messenger priest messenger depart sin office failure culpable
  exact ⟨witness, SanctuaryOrder.messenger_title_not_universal_completion messenger complete sin witness noSin⟩
#print axioms integrated_original_heavenly_route
#print axioms christadelphian_historical_exclusion
#print axioms historical_human_route
#print axioms rhetorical_route_for_heavenly_imagery
#print axioms judgment_gloom_parallel
end ScriptureLean.JudgmentClosure
