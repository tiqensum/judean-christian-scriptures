import Init
namespace NoahCovenant
-- Preserve distinct predicates and scope, rather than equating them by definition.
inductive Judgment where | flood | other deriving DecidableEq
def floodPledge (occurs : Judgment → Prop) : Prop := ¬ occurs .flood
def altJudgment : Judgment → Prop := fun j => j = .other
theorem later_judgment_consistent : floodPledge altJudgment ∧ altJudgment .other := by
  constructor
  · intro h; cases h
  · rfl
theorem repeated_flood_conflicts (occurs : Judgment → Prop) :
    floodPledge occurs → occurs .flood → False := fun h e => h e
theorem no_flood_not_no_judgment :
    ¬ (∀ occurs : Judgment → Prop, floodPledge occurs → ∀ j, ¬ occurs j) := by
  intro h
  exact h altJudgment later_judgment_consistent.1 .other later_judgment_consistent.2

inductive Creature where | noah | animal deriving DecidableEq
def protectedByPledge (_ : Creature) : Prop := True
def redeemed (c : Creature) : Prop := c = .noah
theorem scope_does_not_distribute_redemption :
    (∀ c, protectedByPledge c) ∧ ¬ (∀ c, redeemed c) := by
  constructor
  · intro _; trivial
  · intro h; have e := h .animal; cases e
theorem sign_not_sufficient_for_redemption :
    ¬ (∀ sign salvation : Prop, sign → salvation) := by
  intro h; exact h True False trivial

inductive Food where | fleshWithoutBlood | fleshWithBlood deriving DecidableEq
def eligible (_ : Food) : Prop := True
def prohibited (f : Food) : Prop := f = .fleshWithBlood
def permitted (f : Food) : Prop := eligible f ∧ ¬ prohibited f
theorem qualified_food_grant : permitted .fleshWithoutBlood := by
  constructor
  · trivial
  · intro h; cases h
theorem blood_exception_not_overridden : ¬ permitted .fleshWithBlood :=
  fun h => h.2 rfl
theorem eligibility_not_unqualified_permission :
    ¬ (∀ f, eligible f → permitted f) :=
  fun h => blood_exception_not_overridden (h .fleshWithBlood trivial)

structure WorldState where
  acceptedOffering : Bool
  humanInclinationToEvil : Bool
  humanityBearsImage : Bool
  noahMortal : Bool
def postFlood : WorldState := ⟨true, true, true, true⟩
theorem offering_and_inclination_compatible :
    postFlood.acceptedOffering = true ∧ postFlood.humanInclinationToEvil = true := by decide
theorem image_and_inclination_compatible :
    postFlood.humanityBearsImage = true ∧ postFlood.humanInclinationToEvil = true := by decide
theorem preservation_not_immortality :
    postFlood.acceptedOffering = true ∧ postFlood.noahMortal = true := by decide
theorem acceptance_not_eradication :
    ¬ (∀ s : WorldState, s.acceptedOffering = true → s.humanInclinationToEvil = false) := by
  intro h; have e := h postFlood rfl; cases e

-- An accountable response to unlawful killing does not entail every private actor
-- is authorized to avenge. The actor and authorization remain distinct.
theorem accountability_not_private_permission :
    ¬ (∀ accountability privatePermission : Prop, accountability → privatePermission) := by
  intro h; exact h True False trivial
end NoahCovenant
