import Init

/- Checkpoint 038. Conditional discriminators, not scriptural axioms.
   Separate time, identity, scope and modal properties. -/
namespace DivineSonship

def abidingAllowed (born seed sin : Bool) : Bool := !(born && seed && sin)
def absoluteBirthAllowed (born sin : Bool) : Bool := !(born && sin)
def completionAllowed (sinless tempted completed priorSin : Bool) : Bool :=
  !(sinless && priorSin)
def adoptionAllowed (nowAdopted futureRedemption redeemedNow sameStage : Bool) : Bool :=
  nowAdopted && futureRedemption && (!sameStage || redeemedNow)
def lifeAllowed (sourceUnique receivedLife sameMode exclusiveAll : Bool) : Bool :=
  !(sourceUnique && receivedLife && sameMode && exclusiveAll)
def participationAllowed (participates identical differingProperty : Bool) : Bool :=
  participates && !(identical && differingProperty)
def heirAllowed (heir physicalDescent descentNecessary : Bool) : Bool :=
  !heir || !descentNecessary || physicalDescent
def creditAllowed (creditedBefore laterObedience priorRitual ritualNecessary : Bool) : Bool :=
  creditedBefore && laterObedience && (!ritualNecessary || priorRitual)

theorem abiding_same_scope_excludes_sin (B S X : Prop)
    (bridge : B ∧ S → ¬ X) (birth : B) (seed : S) : ¬ X :=
  bridge ⟨birth, seed⟩
theorem blanket_birth_conflict (B X : Prop)
    (blanket : B → ¬ X) (birth : B) (sin : X) : False :=
  blanket birth sin
theorem conditional_abiding_distinct_from_status : abidingAllowed true false true = true := by decide
theorem unconditional_birth_blocks_same_scope_sin : absoluteBirthAllowed true true = false := by decide
theorem sinlessness_and_temptation_compatible : completionAllowed true true false false = true := by decide
theorem later_completion_without_prior_sin : completionAllowed true true true false = true := by decide
theorem sinlessness_conflicts_with_prior_sin : completionAllowed true true true true = false := by decide
theorem present_adoption_before_redemption : adoptionAllowed true true false false = true := by decide
theorem forced_same_stage_conflict : adoptionAllowed true true false true = false := by decide
theorem unique_source_received_life_compatible : lifeAllowed true true false true = true := by decide
theorem same_mode_absolute_exclusion_conflict : lifeAllowed true true true true = false := by decide
theorem participation_without_identity : participationAllowed true false true = true := by decide
theorem identical_subject_differing_property_conflict : participationAllowed true true true = false := by decide
theorem promise_heir_without_physical_descent : heirAllowed true false false = true := by decide
theorem physical_descent_required_conflict : heirAllowed true false true = false := by decide
theorem credit_before_rite_with_later_obedience : creditAllowed true true false false = true := by decide
theorem required_prior_rite_conflicts_with_credit : creditAllowed true true false true = false := by decide
end DivineSonship
