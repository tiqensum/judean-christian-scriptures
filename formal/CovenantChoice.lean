import Std
namespace ScriptureLean.CovenantChoice
-- The complete 1533-verse OSHB ledger is separately checked from the pinned XML.
-- Verse keys = 100*chapter+verse; rows filtered to contain both 7200 and 2896.
def seeGoodRows : List (Nat × List Nat) := [(104,[7200, 2896]),(110,[7200, 2896]),(112,[7200, 2896]),(118,[7200, 2896]),(121,[7200, 2896]),(125,[7200, 2896]),(131,[7200, 2896]),(306,[7200, 2896, 3947]),(602,[7200, 2896, 3947, 977]),(4016,[7200, 2896]),(4122,[7200, 2896]),(4915,[7200, 2896])]
def chooseVerses : List Nat := [602, 1311]
def birthVerses : List Nat := [504, 507, 510, 513, 516, 519, 522, 526, 530, 1111, 1113, 1115, 1117, 1119, 1121, 1123, 1125]
def seeEvilVerses : List Nat := [605, 2808, 4434, 5015]
def subseq : List Nat → List Nat → Bool
  | [], _ => true
  | _ :: _, [] => false
  | x :: xs, y :: ys => if x == y then subseq xs ys else subseq (x :: xs) ys
def seeGoodTake := (seeGoodRows.filter (fun p => subseq [7200,2896,3947] p.2)).map Prod.fst
def prefloodBirth := birthVerses.filter (· < 600)
theorem see_good_twelve : seeGoodRows.length = 12 := by decide
theorem god_sees_good_seven_genesis_one :
    (seeGoodRows.filter (fun p => p.1 < 200)).map Prod.fst = [104,110,112,118,121,125,131] := by decide
theorem see_good_take_exact : seeGoodTake = [306,602] := by decide
theorem choose_only_two : chooseVerses = [602,1311] := by decide
theorem choice_and_taking_overlap :
    seeGoodTake.filter (fun x => chooseVerses.contains x) = [602] := by decide
theorem birth_pair_preflood_nine :
    prefloodBirth = [504,507,510,513,516,519,522,526,530] := by decide
theorem birth_pair_postflood_eight :
    birthVerses.filter (fun x => x ≥ 600) = [1111,1113,1115,1117,1119,1121,1123,1125] := by decide
theorem see_evil_four : seeEvilVerses = [605,2808,4434,5015] := by decide

-- Cain and Abel: same biological father, different moral relation.
-- The abstract relation is applied to this witness; no universal ethnic rule.
theorem father_does_not_determine_moral_relation {A B : Type}
    (father : A → B) (righteous : A → Prop) (a b : A)
    (same : father a = father b) (ra : righteous a) (rb : ¬ righteous b) :
    ¬ ∃ f : B → Prop, ∀ x, righteous x ↔ f (father x) := by
  intro ⟨f,h⟩
  exact rb ((h b).mpr (same ▸ (h a).mp ra))

-- If the daughters of humanity are all human daughters, the term cannot
-- itself exclude the human daughters in the Seth household.
theorem human_daughters_include_seth_line {A : Type}
    (humanDaughter sethDaughter namedDaughter : A → Prop)
    (sub : ∀ x, sethDaughter x → humanDaughter x)
    (scope : ∀ x, humanDaughter x → namedDaughter x) :
    ∀ x, sethDaughter x → namedDaughter x :=
  fun x hs => scope x (sub x hs)
theorem cain_only_requires_narrowing {A : Type}
    (humanDaughter cainDaughter sethDaughter : A → Prop)
    (w : ∃ a, sethDaughter a)
    (sub : ∀ x, sethDaughter x → humanDaughter x)
    (disjoint : ∀ x, sethDaughter x → ¬ cainDaughter x) :
    ¬ (∀ x, humanDaughter x → cainDaughter x) := by
  intro h
  obtain ⟨a,ha⟩ := w
  exact disjoint a ha (h a (sub a ha))

-- A human can bear a religious kinship title (Mal 2:11, Rom 9:8).
theorem kinship_title_not_species {A : Type}
    (human divineKinship nonhuman : A → Prop) (a : A)
    (h : human a) (k : divineKinship a) (exclusion : ∀ x, human x → ¬ nonhuman x) :
    ¬ (∀ x, divineKinship x → nonhuman x) :=
  fun all => exclusion a h (all a k)
-- Malachi 2:7–11 connects messenger and covenant violation in one discourse,
-- but the direct priest and Judah addressees must not be conflated.
theorem role_and_household_failures_can_share_covenant {A C : Type}
    (covenant : A → C) (messengerBreak marriageBreak : A → Prop)
    (p j : A) (same : covenant p = covenant j)
    (mp : messengerBreak p) (mj : marriageBreak j) :
    ∃ c, (∃ a, covenant a = c ∧ messengerBreak a) ∧
          (∃ b, covenant b = c ∧ marriageBreak b) :=
  ⟨covenant j, ⟨p,same,mp⟩, ⟨j,rfl,mj⟩⟩
-- Ruth and 1 Cor 7: holy association is not blood descent nor an automatic
-- claim of the spouse's interior conversion.
theorem covenant_membership_not_ethnicity {A : Type}
    (foreign faithful : A → Prop) (a : A)
    (f : foreign a) (b : faithful a) :
    ¬ (∀ x, foreign x → ¬ faithful x) := fun h => h a f b
theorem relational_holiness_not_automatic_belief {A : Type}
    (sanctified believer : A → Prop) (a : A)
    (s : sanctified a) (u : ¬ believer a) :
    ¬ (∀ x, sanctified x → believer x) := fun h => u (h a s)
-- Numbers 25,31; Revelation 2:14: an explicit link from Balaam's counsel to
-- idolatry and sexual transgression among human covenant members.
theorem counsel_can_link_both_failures {A : Type}
    (counsel idolatry illicitUnion : A → Prop)
    (w : ∃ a, counsel a ∧ idolatry a ∧ illicitUnion a) :
    (∃ a, counsel a ∧ idolatry a) ∧ (∃ a, counsel a ∧ illicitUnion a) := by
  obtain ⟨a,c,i,u⟩ := w
  exact ⟨⟨a,c,i⟩,⟨a,c,u⟩⟩
-- 2 Pet 2:4,9: keeping for judgment also applies to unrighteous persons.
theorem kept_for_judgment_not_species {A : Type}
    (kept human heavenly : A → Prop) (a : A)
    (k : kept a) (h : human a) (exclusion : ∀ x, human x → ¬ heavenly x) :
    ¬ (∀ x, kept x → heavenly x) := fun all => exclusion a h (all a k)
-- Shared acts and judgment are a valid moral analogy. Reference equality
-- requires an additional identity bridge.
theorem common_covenant_failure_not_necessary_identity {A : Type}
    (failure : A → Prop) (a b : A)
    (fa : failure a) (fb : failure b) (distinct : a ≠ b) :
    failure a ∧ failure b ∧ a ≠ b := ⟨fa,fb,distinct⟩
#print axioms see_good_take_exact
#print axioms father_does_not_determine_moral_relation
#print axioms cain_only_requires_narrowing
#print axioms role_and_household_failures_can_share_covenant
end ScriptureLean.CovenantChoice
