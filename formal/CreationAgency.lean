import Init
/-! Conditional creation and agency discriminators. These are models of
explicit interpretive bridges, not proofs that any bridge is biblical.
Scope: roles, commissioning, attribution, independent source, participant,
literal/distinct personal action, figurative attribution, and prior existence.
-/
namespace CreationAgency
def roleAllowed (_same _nature roles commission attr : Bool) : Bool :=
  roles && commission && attr
def personalSendingAllowed (same nature roles commission attr : Bool) : Bool :=
  roleAllowed same nature roles commission attr && !same
def creationAllowed (one independent mediated ban : Bool) : Bool :=
  !(one && independent) && !(mediated && ban)
def spiritAllowed (spoken literal attributed inert : Bool) : Bool :=
  spoken && (literal || attributed) && (!inert || attributed) && !(literal && inert)
def priorAllowed (actual prospective existsPrior : Bool) : Bool :=
  (actual || prospective) && (!actual || existsPrior)
theorem role_same_person_countermodel : roleAllowed true false true true true = true := by decide
theorem role_distinct_person_countermodel : roleAllowed false false true true true = true := by decide
theorem sending_distinct_shared_nature : personalSendingAllowed false true true true true = true := by decide
theorem sending_distinct_different_nature : personalSendingAllowed false false true true true = true := by decide
theorem irreflexive_sending_blocks_same (n r c a : Bool) :
    personalSendingAllowed true n r c a = false := by cases n <;> cases r <;> cases c <;> cases a <;> decide
theorem exclusive_source_blocks_rival (m b : Bool) :
    creationAllowed true true m b = false := by cases m <;> cases b <;> decide
theorem source_mediation_countermodel : creationAllowed true false true false = true := by decide
theorem strict_participation_ban_conflict (o i : Bool) :
    creationAllowed o i true true = false := by cases o <;> cases i <;> decide
theorem literal_spirit_trial : spiritAllowed true true false false = true := by decide
theorem attributed_spirit_trial : spiritAllowed true false true false = true := by decide
theorem inert_without_attribution_conflict (l : Bool) :
    spiritAllowed true l false true = false := by cases l <;> decide
theorem prospective_without_prior_trial : priorAllowed false true false = true := by decide
theorem actual_prior_possession_requires_existence (p : Bool) :
    priorAllowed true p false = false := by cases p <;> decide
end CreationAgency
