import Std
namespace ScriptureLean.SanctuaryOrder
-- Source projections: Hebrew Strong lemma identifiers for the stones.
-- Greek normalized lexical IDs, not modern mineral identifications.
def hebExodus : List Nat := [124,6357,1304,5306,5601,3095,3958,7618,306,8658,7718,3471]
def hebTyre : List Nat := [124,6357,3095,8658,7718,3471,5601,5306,1304]
def greekExodus : List Nat := [1,2,3,4,5,6,7,8,9,10,11,12]
def greekTyreWithMetals : List Nat := [1,2,3,4,5,6,13,14,7,8,9,10,11,12]
def greekTyre := greekTyreWithMetals.filter (fun a => a != 13 && a != 14)
def greekCity : List Nat := [6,5,15,3,16,1,10,17,2,18,19,9]
def mineralFamily (a : Nat) : Nat := if a == 17 then 11 else a
def intersect (a b : List Nat) := a.filter (fun x => b.contains x)
def missing (a b : List Nat) := a.filter (fun x => !(b.contains x))
theorem hebrew_tyre_nine : hebTyre.length = 9 := by decide
theorem hebrew_tyre_all_in_breastpiece : intersect hebTyre hebExodus = hebTyre := by decide
theorem hebrew_missing_third_row : missing hebExodus hebTyre = [3958,7618,306] := by decide
theorem hebrew_order_not_same : hebTyre ≠ hebExodus := by decide
theorem greek_twelve_same_order : greekTyre = greekExodus := by decide
theorem greek_metals_distinct : missing greekTyreWithMetals greekTyre = [13,14] := by decide
theorem city_exact_lexeme_overlap : intersect greekCity greekExodus = [6,5,3,1,10,2,9] := by decide
theorem city_family_overlap : intersect (greekCity.map mineralFamily) greekExodus = [6,5,3,1,10,11,2,9] := by decide
theorem city_not_same_order : greekCity.map mineralFamily ≠ greekExodus := by decide
-- Hebrew source lemmas in Gen 2:15, 3:24 and Num 3:7–8.
def adamDuties : List Nat := [5647,8104]
def guardianDuties : List Nat := [8104]
def leviteDuties : List Nat := [8104,5647]
theorem guard_duty_shared : intersect adamDuties guardianDuties = [8104] := by decide
theorem eden_levite_both_roots : intersect adamDuties leviteDuties = adamDuties := by decide

-- Mal 2:1,7,8 — explicit priest/messenger predicate plus departure of priests.
-- The premise expresses the contextual office predicate, not all senses of malak.
theorem culpable_priest_messenger {A : Type} (priest messenger depart sin : A → Prop)
    (office : ∀ a, priest a → messenger a)
    (failure : ∃ a, priest a ∧ depart a)
    (culpable : ∀ a, depart a → sin a) :
    ∃ a, messenger a ∧ sin a := by
  obtain ⟨a,hp,hd⟩ := failure
  exact ⟨a,office a hp,culpable a hd⟩

theorem messenger_title_not_universal_completion {A : Type}
    (messenger complete sin : A → Prop)
    (failure : ∃ a, messenger a ∧ sin a)
    (nonsin : ∀ a, complete a → ¬ sin a) :
    ¬ (∀ a, messenger a → complete a) := by
  intro claim
  obtain ⟨a,hm,hs⟩ := failure
  exact nonsin a (claim a hm) hs

theorem consecrated_office_can_lack_completion {A : Type}
    (holyOffice complete sin : A → Prop) (a : A)
    (holy : holyOffice a) (fault : sin a)
    (nonsin : ∀ x, complete x → ¬ sin x) :
    holyOffice a ∧ ¬ complete a := ⟨holy,fun h => nonsin a h fault⟩

-- Keep the reported and known identity distinct. Malachi/Numbers is a pattern,
-- not the proof that Jude 6 names a particular historical priest.
inductive Agent where | priest | guardian | king | anotherPriest deriving DecidableEq, Repr
def messenger (x : Agent) : Bool := x == .priest || x == .anotherPriest || x == .guardian
def failDuty (x : Agent) : Bool := x == .priest || x == .anotherPriest
def complete (x : Agent) : Bool := x == .guardian
theorem human_office_witness :
  messenger .priest = true ∧ failDuty .priest = true ∧ complete .priest = false := by decide
theorem same_failed_office_pattern_not_identity :
  messenger .priest = messenger .anotherPriest ∧
  failDuty .priest = failDuty .anotherPriest ∧ Agent.priest ≠ Agent.anotherPriest := by decide
theorem faithful_guardian_distinct_from_failed_messenger :
  messenger .guardian = messenger .priest ∧
  failDuty .guardian ≠ failDuty .priest := by decide

-- Ezekiel 28: separate referential level from symbolic representation.
-- Hebrew identification-as-image and Greek distinct-actor reading are witnesses;
-- the Hebrew syntax has alternate construals; not exhaustive textual history.
structure Scene where
  addressedKingHuman : Bool
  cherubImageOfKing : Bool
  cherubDistinctActor : Bool
  priorBlameless : Bool
  laterSin : Bool
  deriving DecidableEq, Repr
def mtImage : Scene := ⟨true,true,false,true,true⟩
def ogDistinct : Scene := ⟨true,false,true,true,true⟩
theorem human_king_reading_in_both :
  mtImage.addressedKingHuman = true ∧ ogDistinct.addressedKingHuman = true := by decide
theorem editions_not_identical_actor_relation :
  mtImage.cherubImageOfKing ≠ ogDistinct.cherubImageOfKing ∧
  mtImage.cherubDistinctActor ≠ ogDistinct.cherubDistinctActor := by decide
theorem prior_blameless_not_immutable_completion :
  mtImage.priorBlameless = true ∧ mtImage.laterSin = true := by decide

-- The historically scoped condition is still necessary. A shared title or
-- service at Eden does not transport every guardian into the same event.
theorem historical_angel_sin_excluded_if_completed {A : Type}
    (heavenly complete sin : A → Nat → Prop)
    (hist : ∀ a t, heavenly a t → complete a t)
    (nonsin : ∀ a t, complete a t → ¬ sin a t) :
    ∀ a t, sin a t → ¬ heavenly a t :=
  fun a t hs hh => nonsin a t (hist a t hh) hs
theorem historical_angel_marriage_excluded_if_completed {A : Type}
    (heavenly complete marries : A → Nat → Prop)
    (hist : ∀ a t, heavenly a t → complete a t)
    (nomarriage : ∀ a t, complete a t → ¬ marries a t) :
    ∀ a t, marries a t → ¬ heavenly a t :=
  fun a t hm hh => nomarriage a t (hist a t hh) hm

#print axioms greek_twelve_same_order
#print axioms culpable_priest_messenger
#print axioms messenger_title_not_universal_completion
#print axioms historical_angel_sin_excluded_if_completed
end ScriptureLean.SanctuaryOrder
