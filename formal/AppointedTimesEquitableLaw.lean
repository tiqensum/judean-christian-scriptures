import Std

namespace ScriptureLean.Studies.Leviticus.AppointedTimesEquitableLaw

-- The specified sunset/bathing case refers to a priest already entitled to food.
def contactRestored (bathed sunset : Bool) : Bool := bathed && sunset
theorem bathed_before_sunset_not_restored : contactRestored true false = false := rfl
theorem sunset_without_bath_not_restored : contactRestored false true = false := rfl
theorem bath_and_sunset_restore : contactRestored true true = true := rfl
theorem restoration_requires_both (b s : Bool) (h : contactRestored b s = true) :
    b = true ∧ s = true := by simpa [contactRestored] using h

inductive HouseholdStatus where
  | outsider | guest | hired | acquired | bornHouse | daughterMarriedOut
  | daughterReturnedChildless | daughterOther
  deriving DecidableEq, Repr
inductive Permission where
  | allowed | barred | undetermined
  deriving DecidableEq, Repr
-- Ancient food entitlement in the enumerated circumstances; not sanction of slavery.
def foodEntitlement : HouseholdStatus → Permission
  | .outsider | .guest | .hired | .daughterMarriedOut => .barred
  | .acquired | .bornHouse | .daughterReturnedChildless => .allowed
  | .daughterOther => .undetermined
theorem outsider_not_entitled : foodEntitlement .outsider = .barred := rfl
theorem guest_not_entitled : foodEntitlement .guest = .barred := rfl
theorem hired_not_entitled : foodEntitlement .hired = .barred := rfl
theorem acquired_household_food : foodEntitlement .acquired = .allowed := rfl
theorem born_household_food : foodEntitlement .bornHouse = .allowed := rfl
theorem daughter_married_out_barred : foodEntitlement .daughterMarriedOut = .barred := rfl
theorem daughter_returned_childless_entitled : foodEntitlement .daughterReturnedChildless = .allowed := rfl
theorem other_daughter_case_unresolved : foodEntitlement .daughterOther = .undetermined := rfl
theorem entitlement_can_change : foodEntitlement .daughterMarriedOut ≠ foodEntitlement .daughterReturnedChildless := by decide

-- A scaled 5-part value expresses the restored amount plus one fifth exactly.
def restitutionFifths (originalFifths : Nat) : Nat := originalFifths * 6
theorem restitution_six_for_five (u : Nat) :
    restitutionFifths u = u * 5 + u := by simp [restitutionFifths, Nat.mul_succ]
theorem nonzero_restitution_exceeds_principal (u : Nat) (h : 0 < u) :
    u * 5 < restitutionFifths u := by
  rw [restitution_six_for_five]
  omega

inductive Edition where
  | hebrew | swete
  deriving DecidableEq, Repr
inductive OfferingKind where
  | vow | freewill
  deriving DecidableEq, Repr
inductive OfferingCondition where
  | sound | specified22_23 | otherwiseProhibited
  deriving DecidableEq, Repr
inductive Disposition where
  | acceptableOnThisCriterion | notAccepted | selfSlaughterReading
  deriving DecidableEq, Repr
-- Acceptance on specified condition only; other eligibility criteria are separate.
def offeringDisposition (e : Edition) (k : OfferingKind) (c : OfferingCondition) : Disposition :=
  match c with
  | .sound => .acceptableOnThisCriterion
  | .otherwiseProhibited => .notAccepted
  | .specified22_23 =>
      match k,e with
      | .vow,_ => .notAccepted
      | .freewill,.hebrew => .acceptableOnThisCriterion
      | .freewill,.swete => .selfSlaughterReading
theorem ordinary_sound_vow : offeringDisposition .hebrew .vow .sound = .acceptableOnThisCriterion := rfl
theorem ordinary_unsound_vow : offeringDisposition .hebrew .vow .otherwiseProhibited = .notAccepted := rfl
theorem hebrew_specified_freewill_exception : offeringDisposition .hebrew .freewill .specified22_23 = .acceptableOnThisCriterion := rfl
theorem hebrew_specified_vow_rejected : offeringDisposition .hebrew .vow .specified22_23 = .notAccepted := rfl
theorem swete_specified_vow_rejected : offeringDisposition .swete .vow .specified22_23 = .notAccepted := rfl
theorem swete_self_slaughter_reading : offeringDisposition .swete .freewill .specified22_23 = .selfSlaughterReading := rfl
theorem edition_specific_exception : offeringDisposition .hebrew .freewill .specified22_23 ≠ offeringDisposition .swete .freewill .specified22_23 := by decide

def ageCriterion (day : Nat) : Bool := 8 ≤ day
theorem seventh_day_not_yet : ageCriterion 7 = false := rfl
theorem eighth_day_eligible_on_age : ageCriterion 8 = true := rfl
theorem age_criterion_monotone (a b : Nat) (h : a ≤ b) (ha : ageCriterion a = true) :
    ageCriterion b = true := by
  simp [ageCriterion] at *
  omega
def parentYoungSameDayProhibited (sameDay : Bool) : Bool := sameDay
theorem parent_young_same_day_prohibited : parentYoungSameDayProhibited true = true := rfl

inductive WorkRule where
  | allWorkBarred | serviceWorkBarred | notSpecifiedHere
  deriving DecidableEq, Repr
inductive Appointment where
  | sabbath | passover | unleavenedFirst | unleavenedSeventh
  | countFiftieth | memorial | atonement | boothsFirst | boothsEighth
  deriving DecidableEq, Repr
def workRule : Appointment → WorkRule
  | .sabbath | .atonement => .allWorkBarred
  | .unleavenedFirst | .unleavenedSeventh | .countFiftieth | .memorial
  | .boothsFirst | .boothsEighth => .serviceWorkBarred
  | .passover => .notSpecifiedHere
theorem sabbath_all_work : workRule .sabbath = .allWorkBarred := rfl
theorem atonement_all_work : workRule .atonement = .allWorkBarred := rfl
theorem unleavened_first_service_work : workRule .unleavenedFirst = .serviceWorkBarred := rfl
theorem unleavened_seventh_service_work : workRule .unleavenedSeventh = .serviceWorkBarred := rfl
theorem fiftieth_service_work : workRule .countFiftieth = .serviceWorkBarred := rfl
theorem memorial_service_work : workRule .memorial = .serviceWorkBarred := rfl
theorem booths_first_eighth_same_rule : workRule .boothsFirst = workRule .boothsEighth := rfl
theorem passover_not_assigned_unleavened_rule : workRule .passover = .notSpecifiedHere := rfl
theorem all_work_distinct_from_service_work : workRule .sabbath ≠ workRule .countFiftieth := by decide

inductive CountAnchor where
  | dayAfterSabbath | dayAfterFirst
  deriving DecidableEq, Repr
def waveAnchor : Edition → CountAnchor
  | .hebrew => .dayAfterSabbath
  | .swete => .dayAfterFirst
theorem hebrew_wave_anchor : waveAnchor .hebrew = .dayAfterSabbath := rfl
theorem swete_wave_anchor : waveAnchor .swete = .dayAfterFirst := rfl
theorem anchor_wording_distinct : waveAnchor .hebrew ≠ waveAnchor .swete := by decide
-- Counting the starting day as first: seven complete weeks plus the following day.
def countDay (completedWeeks : Nat) : Nat := completedWeeks * 7 + 1
theorem seven_weeks_following_day : countDay 7 = 50 := rfl
theorem count_interval_independent_of_anchor (a b : CountAnchor) :
    (fun _ : CountAnchor => countDay 7) a = (fun _ : CountAnchor => countDay 7) b := rfl

inductive SeventhMonthDay where
  | first | ninthEvening | tenth | fifteenth | twentySecond
  deriving DecidableEq, Repr
def namedAtonementBoundary : SeventhMonthDay → Bool
  | .ninthEvening | .tenth => true
  | _ => false
theorem atonement_begins_ninth_evening : namedAtonementBoundary .ninthEvening = true := rfl
theorem atonement_tenth_named : namedAtonementBoundary .tenth = true := rfl
theorem memorial_not_atonement : namedAtonementBoundary .first = false := rfl
theorem booths_not_atonement : namedAtonementBoundary .fifteenth = false := rfl
def breadRows : Nat := 2
def breadPerRow : Nat := 6
theorem bread_twelve_total : breadRows * breadPerRow = 12 := rfl
theorem bread_two_tenths_each : breadRows * breadPerRow * 2 = 24 := rfl

-- Narrative order in 24:10–16,23. No inference of modern enforcement.
inductive CaseStage where
  | reported | held | commandReceived | disposition
  deriving DecidableEq, Repr
def nextStage : CaseStage → Option CaseStage
  | .reported => some .held
  | .held => some .commandReceived
  | .commandReceived => some .disposition
  | .disposition => none
theorem held_before_command : nextStage .reported = some .held := rfl
theorem command_before_disposition : nextStage .held = some .commandReceived := rfl
theorem disposition_requires_command_predecessor (s : CaseStage)
    (h : nextStage s = some .disposition) : s = .commandReceived := by
  cases s <;> simp_all [nextStage]

inductive Resident where
  | native | sojourner
  deriving DecidableEq, Repr
inductive CaseKind where
  | humanKilled | animalKilled | injuryInflicted | cursingGod | namedNameCase
  deriving DecidableEq, Repr
inductive AncientOutcome where
  | capitalStated | restitution | correspondingInjury | bearsSin
  deriving DecidableEq, Repr
def statedOutcome (_ : Resident) : CaseKind → AncientOutcome
  | .humanKilled | .namedNameCase => .capitalStated
  | .animalKilled => .restitution
  | .injuryInflicted => .correspondingInjury
  | .cursingGod => .bearsSin
theorem animal_loss_restitution : statedOutcome .native .animalKilled = .restitution := rfl
theorem human_death_different_case : statedOutcome .native .humanKilled ≠ statedOutcome .native .animalKilled := by decide
theorem injury_distinct_from_animal_loss : statedOutcome .native .injuryInflicted ≠ statedOutcome .native .animalKilled := by decide
theorem cursing_clause_distinct_from_name_clause : statedOutcome .native .cursingGod ≠ statedOutcome .native .namedNameCase := by decide
theorem one_rule_for_resident_and_native (c : CaseKind) :
    statedOutcome .native c = statedOutcome .sojourner c := rfl

end ScriptureLean.Studies.Leviticus.AppointedTimesEquitableLaw
