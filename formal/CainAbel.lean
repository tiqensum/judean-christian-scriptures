import Init
namespace CainAbel
def warningAllowed (warned _desire resisted acted : Bool) : Bool :=
  warned && !(resisted && acted)
def sacrificeAllowed (offered blood accepted bloodRequired : Bool) : Bool :=
  offered && (!bloodRequired || !accepted || blood)
def regardAllowed (offered accepted goodRequired good : Bool) : Bool :=
  offered && (!accepted || !goodRequired || good)
def judgmentAllowed (currentlyUnremitted _punished _protected absolved : Bool) : Bool :=
  !(currentlyUnremitted && absolved)
def witnessAllowed (sameTerm sameForce forceRequired : Bool) : Bool :=
  sameTerm && (!forceRequired || sameForce)
def responseAllowed (rejected offeredReform choiceReform priorRejectedRequiresPersistentRejection : Bool) : Bool :=
  rejected && offeredReform && (!priorRejectedRequiresPersistentRejection || !choiceReform)
theorem desire_and_resistance_compatible : warningAllowed true true true false = true := by decide
theorem warning_does_not_entail_compliance : warningAllowed true true false true = true := by decide
theorem resistance_and_act_same_scope_conflict : warningAllowed true true true true = false := by decide
theorem bloodless_accepted_under_nonuniversal_requirement : sacrificeAllowed true false true false = true := by decide
theorem local_blood_required_conflict : sacrificeAllowed true false true true = false := by decide
theorem blood_offering_not_sufficient : sacrificeAllowed true true false true = true := by decide
theorem offering_not_sufficient_for_regard : regardAllowed true false true false = true := by decide
theorem guilty_can_be_judged_and_protected : judgmentAllowed true true true false = true := by decide
theorem protection_does_not_entail_absolution : judgmentAllowed true false true false = true := by decide
theorem same_lexeme_different_context_force : witnessAllowed true false false = true := by decide
theorem forced_same_force_conflict : witnessAllowed true false true = false := by decide
theorem warning_after_rejection_can_offer_reform : responseAllowed true true true false = true := by decide
theorem forced_persistent_rejection_conflicts_with_reform : responseAllowed true true true true = false := by decide
theorem necessity_not_sufficiency : (False → True) ∧ True ∧ ¬ False := ⟨fun h => False.elim h, trivial, id⟩
end CainAbel
