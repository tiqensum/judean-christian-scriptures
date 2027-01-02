import ScriptureLean.Studies.Numbers.AuthorityMediationInheritance
namespace ScriptureLean.Studies.Numbers.PurificationMeribahSerpent
-- Narrative and statute projections; no medical or metaphysical generalization.
inductive PurityPhase where | before | untilEvening | afterEvening deriving DecidableEq, Repr
inductive AshAgent where | priest | burner | collector deriving DecidableEq, Repr
def initiallyCleanRequired : AshAgent → Bool | .collector => true | _ => false
def agentImpureUntilEvening : AshAgent → Bool | _ => true
def agentWashesClothes : AshAgent → Bool | _ => true
def agentBathesBody : AshAgent → Bool | .priest | .burner => true | .collector => false
theorem collector_initial_clean : initiallyCleanRequired .collector = true := rfl
theorem collector_becomes_unclean : agentImpureUntilEvening .collector = true := rfl
theorem clean_preparation_not_persistent_clean : initiallyCleanRequired .collector = true ∧ agentImpureUntilEvening .collector = true := by decide
theorem ash_agents_wash_clothes (a : AshAgent) : agentWashesClothes a = true := by cases a <;> rfl
theorem ash_agents_until_evening (a : AshAgent) : agentImpureUntilEvening a = true := by cases a <;> rfl
theorem priest_body_wash : agentBathesBody .priest = true := rfl
theorem burner_body_wash : agentBathesBody .burner = true := rfl
-- False here means not explicitly reported, not prohibited.
theorem collector_body_wash_not_reported : agentBathesBody .collector = false := rfl
inductive Exposure where | corpse | bone | grave | slain | tentEntrant | secondaryTouch | waterTouch deriving DecidableEq, Repr
inductive Duration where | sevenDays | untilEvening deriving DecidableEq, Repr
def namedDuration : Exposure → Duration
 | .corpse | .bone | .grave | .slain | .tentEntrant => .sevenDays
 | .secondaryTouch | .waterTouch => .untilEvening
theorem corpse_seven_days : namedDuration .corpse = .sevenDays := rfl
theorem bone_seven_days : namedDuration .bone = .sevenDays := rfl
theorem grave_seven_days : namedDuration .grave = .sevenDays := rfl
theorem tent_seven_days : namedDuration .tentEntrant = .sevenDays := rfl
theorem secondary_evening : namedDuration .secondaryTouch = .untilEvening := rfl
theorem water_contact_evening : namedDuration .waterTouch = .untilEvening := rfl
theorem exposure_durations_not_uniform : namedDuration .corpse ≠ namedDuration .secondaryTouch := by decide
def namedOpenVesselRule (openVessel boundCover : Bool) := openVessel && !boundCover
theorem open_unbound_rule : namedOpenVesselRule true false = true := rfl
theorem bound_not_named_open_rule : namedOpenVesselRule true true = false := rfl
def purificationGate (day3 day7 washClothes bathe evening : Bool) := day3 && day7 && washClothes && bathe && evening
theorem all_named_conditions : purificationGate true true true true true = true := rfl
theorem missing_day_three : purificationGate false true true true true = false := rfl
theorem missing_day_seven : purificationGate true false true true true = false := rfl
theorem missing_wash : purificationGate true true false true true = false := rfl
theorem missing_bathe : purificationGate true true true false true = false := rfl
theorem before_evening : purificationGate true true true true false = false := rfl
theorem successful_gate_requires_days (d3 d7 w b e : Bool) :
 purificationGate d3 d7 w b e = true → d3 = true ∧ d7 = true := by
 cases d3 <;> cases d7 <;> cases w <;> cases b <;> cases e <;> decide
inductive Resident where | israelite | residentSojourner deriving DecidableEq, Repr
def ashStatute (_ : Resident) := true
theorem same_named_statute : ashStatute .israelite = ashStatute .residentSojourner := rfl
inductive RockEpisode where | horeb | meribah deriving DecidableEq, Repr
inductive RockAction where | strike | speak deriving DecidableEq, Repr
def commandedRockAction : RockEpisode → RockAction | .horeb => .strike | .meribah => .speak
def reportedRockAction (_ : RockEpisode) := RockAction.strike
def producedWater (_ : RockEpisode) := true
def actionMatches (e : RockEpisode) := decide (commandedRockAction e = reportedRockAction e)
theorem horeb_strike_command : commandedRockAction .horeb = .strike := rfl
theorem meribah_speak_command : commandedRockAction .meribah = .speak := rfl
theorem different_commands : commandedRockAction .horeb ≠ commandedRockAction .meribah := by decide
theorem same_reported_action : reportedRockAction .horeb = reportedRockAction .meribah := rfl
theorem horeb_action_matches : actionMatches .horeb = true := by decide
theorem meribah_action_mismatch : actionMatches .meribah = false := by decide
theorem both_produced_water : producedWater .horeb = true ∧ producedWater .meribah = true := by decide
theorem output_not_compliance : producedWater .meribah = true ∧ actionMatches .meribah = false := by decide
theorem no_water_only_compliance (f : Bool → Bool) :
 ¬ (∀ e, f (producedWater e) = actionMatches e) := by
 intro h
 have a := h .horeb
 have b := h .meribah
 simp [producedWater, actionMatches, commandedRockAction, reportedRockAction] at a b
 rw [a] at b
 contradiction
inductive Leader where | moses | aaron | eleazar deriving DecidableEq, Repr
def namedEntryDenial : Leader → Bool | .moses | .aaron => true | .eleazar => false
theorem moses_entry_denied : namedEntryDenial .moses = true := rfl
theorem aaron_entry_denied : namedEntryDenial .aaron = true := rfl
-- A false denial flag is only absence in this named pair, not guaranteed entry.
theorem eleazar_not_named_in_denial : namedEntryDenial .eleazar = false := rfl
def vestmentHolder (afterTransfer : Bool) : Leader := if afterTransfer then .eleazar else .aaron
theorem garments_before : vestmentHolder false = .aaron := rfl
theorem garments_after : vestmentHolder true = .eleazar := rfl
theorem named_holder_changes : vestmentHolder false ≠ vestmentHolder true := by decide
inductive PassageCase where | edom | sihon deriving DecidableEq, Repr
def requestPassage (_ : PassageCase) := true
def permissionGiven (_ : PassageCase) := false
def withdrawalReported : PassageCase → Bool | .edom => true | .sihon => false
theorem both_requests : requestPassage .edom = requestPassage .sihon := rfl
theorem both_refusals : permissionGiven .edom = permissionGiven .sihon := rfl
theorem distinct_responses : withdrawalReported .edom ≠ withdrawalReported .sihon := by decide
-- Conditional sign within the narrated episode, not an independent material power.
def namedSerpentPromise (bitten looked : Bool) := bitten && looked
theorem bitten_and_look : namedSerpentPromise true true = true := rfl
theorem bitten_without_look_not_named : namedSerpentPromise true false = false := rfl
theorem unbitten_not_named : namedSerpentPromise false true = false := rfl
theorem named_promise_requires_look (b l : Bool) : namedSerpentPromise b l = true → l = true := by cases b <;> cases l <;> decide
inductive ReceptionCondition where | bittenLooks | believes deriving DecidableEq, Repr
def numbersCondition := ReceptionCondition.bittenLooks
def johnCondition := ReceptionCondition.believes
theorem reception_condition_distinct : numbersCondition ≠ johnCondition := by decide
end ScriptureLean.Studies.Numbers.PurificationMeribahSerpent
