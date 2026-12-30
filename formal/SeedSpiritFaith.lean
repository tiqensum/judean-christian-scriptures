import Init
namespace SeedSpiritFaith
-- Separate the represented collective from its representative.
def seedAllowed (collective represented singleOnly : Bool) : Bool :=
  !(collective && singleOnly) && (represented || collective)
def blowAllowed (sameRoot head heel equalEffects mandatoryEquality : Bool) : Bool :=
  sameRoot && head && heel && (!mandatoryEquality || equalEffects)
def blessingAllowed (invocation bestowed : Bool) : Bool := invocation || bestowed
def creditAllowed (credited beforeRite laterObeys priorRiteRequired : Bool) : Bool :=
  credited && laterObeys && (!priorRiteRequired || !beforeRite)
theorem representative_and_collective : seedAllowed true true false = true := by decide
theorem representative_only_conflict : seedAllowed true true true = false := by decide
theorem same_verb_distinct_effects : blowAllowed true true true false false = true := by decide
theorem forced_same_effect_conflict : blowAllowed true true true false true = false := by decide
theorem countdown_at_flood_implies_announcement_age : 600 - 120 = (480 : Nat) := by decide
theorem countdown_after_genealogy_age_conflict : 500 + 120 ≠ (600 : Nat) := by decide
theorem noah_after_flood_exceeds_cap : 350 > (120 : Nat) := by decide
theorem shem_after_flood_exceeds_cap : 500 > (120 : Nat) := by decide
theorem invocation_and_received_blessing_compatible : blessingAllowed true true = true := by decide
theorem invocation_does_not_entail_bestowal : blessingAllowed true false = true := by decide
theorem bestowed_without_invocation_possible : blessingAllowed false true = true := by decide
theorem earlier_credit_later_obedience : creditAllowed true true true false = true := by decide
theorem earlier_credit_ritual_prerequisite_conflict : creditAllowed true true true true = false := by decide
theorem impossible_prior_requirement {tCredit tRite : Nat}
    (earlier : tCredit < tRite) (required : tRite ≤ tCredit) : False :=
  Nat.not_le_of_gt earlier required
end SeedSpiritFaith
