import Init
/-! Conditional discriminators: no scriptural interpretation is a kernel axiom.
Actual state, modality, time/scope, title, identity and accountable choice are distinct. -/
namespace SonshipAdversary
def mortalityAllowed (sin death deathless necessary : Bool) : Bool :=
  !(deathless && death) && !(sin && necessary && !death)
def historyAllowed (_nowObeys pastSin alwaysImpeccable : Bool) : Bool :=
  !(pastSin && alwaysImpeccable)
def comparisonAllowed (sameDeathlessness sameNonmarriage _sameImpeccability _sameSpecies : Bool) : Bool :=
  sameDeathlessness && sameNonmarriage
def marriageAllowed (rule married absolute sameScope : Bool) : Bool :=
  !(rule && married && absolute && sameScope)
def identityAllowed (sharedWord sameIndividual bridge : Bool) : Bool :=
  sharedWord && (!bridge || sameIndividual)
def accountabilityAllowed (_external desire culpableChoice : Bool) : Bool :=
  desire && culpableChoice
def ceilingAllowed (hardCeiling applies exceeds : Bool) : Bool :=
  !(hardCeiling && applies && exceeds)
theorem deathless_and_sin_without_penalty_bridge : mortalityAllowed true false true false = true := by decide
theorem universal_own_death_bridge_conflict (d : Bool) :
    mortalityAllowed true d true true = false := by cases d <;> decide
theorem obedience_does_not_exclude_past_sin : historyAllowed true true false = true := by decide
theorem past_sin_conflicts_with_always_impeccable (n : Bool) :
    historyAllowed n true true = false := by cases n <;> decide
theorem equal_resurrection_state_different_species : comparisonAllowed true true false false = true := by decide
theorem equal_resurrection_state_equal_moral_modality : comparisonAllowed true true true false = true := by decide
theorem normative_nonmarriage_violation_trial : marriageAllowed true true false true = true := by decide
theorem different_scope_nonmarriage_trial : marriageAllowed true true true false = true := by decide
theorem absolute_same_scope_nonmarriage_conflict : marriageAllowed true true true true = false := by decide
theorem shared_title_distinct_agent_trial : identityAllowed true false false = true := by decide
theorem explicit_identity_bridge_blocks_distinction : identityAllowed true false true = false := by decide
theorem temptation_and_culpability_compatible : accountabilityAllowed true true true = true := by decide
theorem culpability_without_external_temptation_trial : accountabilityAllowed false true true = true := by decide
theorem universal_immediate_ceiling_conflicts_with_exceedance : ceilingAllowed true true true = false := by decide
theorem nonapplication_ceiling_countermodel : ceilingAllowed true false true = true := by decide
end SonshipAdversary
