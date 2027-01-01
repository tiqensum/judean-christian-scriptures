import Std

namespace ScriptureLean.Studies.Leviticus.AtonementBloodLife

inductive Target where
  | sanctuary | tent | altar | priest | household | people
  deriving DecidableEq, Repr

inductive GoatLot where
  | forYHWH | forAzazel
  deriving DecidableEq, Repr

inductive GoatDisposition where
  | slaughterForPurification | standAliveAndSend
  deriving DecidableEq, Repr

def disposition : GoatLot → GoatDisposition
  | .forYHWH => .slaughterForPurification
  | .forAzazel => .standAliveAndSend

theorem yhwh_goat_slaughtered : disposition .forYHWH = .slaughterForPurification := rfl
theorem azazel_goat_alive_sent : disposition .forAzazel = .standAliveAndSend := rfl
theorem complementary_lots_distinct : disposition .forYHWH ≠ disposition .forAzazel := by decide

-- Model ordered ritual milestones; not a full description of sanctuary practice.
inductive RiteStage where
  | prepared | priestBull | incenseCover | bullBlood | peopleGoatBlood
  | sanctuaryTent | altar | livePresented | confessed | sent | burntOfferings
  deriving DecidableEq, Repr

def next : RiteStage → Option RiteStage
  | .prepared => some .priestBull
  | .priestBull => some .incenseCover
  | .incenseCover => some .bullBlood
  | .bullBlood => some .peopleGoatBlood
  | .peopleGoatBlood => some .sanctuaryTent
  | .sanctuaryTent => some .altar
  | .altar => some .livePresented
  | .livePresented => some .confessed
  | .confessed => some .sent
  | .sent => some .burntOfferings
  | .burntOfferings => none

-- Cumulative targets named by a milestone, not claims that all ritual duties are finished.
def completedTargets : RiteStage → List Target
  | .prepared => []
  | .priestBull | .incenseCover | .bullBlood | .peopleGoatBlood => [.priest, .household]
  | .sanctuaryTent => [.priest, .household, .sanctuary, .tent, .people]
  | .altar | .livePresented | .confessed | .sent =>
      [.priest, .household, .sanctuary, .tent, .altar, .people]
  | .burntOfferings => [.priest, .household, .sanctuary, .tent, .altar, .people]

def rank : RiteStage → Nat
  | .prepared => 0
  | .priestBull => 1
  | .incenseCover => 2
  | .bullBlood => 3
  | .peopleGoatBlood => 4
  | .sanctuaryTent => 5
  | .altar => 6
  | .livePresented => 7
  | .confessed => 8
  | .sent => 9
  | .burntOfferings => 10

theorem priest_bull_first : next .prepared = some .priestBull := rfl
theorem incense_precedes_bull_blood : next .incenseCover = some .bullBlood := rfl
theorem bull_blood_precedes_goat_blood : next .bullBlood = some .peopleGoatBlood := rfl
theorem goat_blood_precedes_sanctuary_tent : next .peopleGoatBlood = some .sanctuaryTent := rfl
theorem sanctuary_tent_precede_altar : next .sanctuaryTent = some .altar := rfl
theorem altar_precedes_live_presentation : next .altar = some .livePresented := rfl
theorem presentation_precedes_confession : next .livePresented = some .confessed := rfl
theorem confession_precedes_dispatch : next .confessed = some .sent := rfl
theorem dispatch_precedes_burnt_offerings : next .sent = some .burntOfferings := rfl
theorem no_further_modeled_stage : next .burntOfferings = none := rfl
theorem every_step_advances (s t : RiteStage) (h : next s = some t) :
    rank t = rank s + 1 := by
  cases s <;> simp [next] at h <;> subst t <;> rfl
theorem every_step_preserves_completed_targets (s t : RiteStage)
    (h : next s = some t) (x : Target) (hx : x ∈ completedTargets s) :
    x ∈ completedTargets t := by
  cases s <;> simp [next] at h <;> subst t <;> cases x <;> simp_all [completedTargets]
theorem live_presentation_requires_altar_immediately (s : RiteStage)
    (h : next s = some .livePresented) : s = .altar := by
  cases s <;> simp_all [next]
theorem dispatch_requires_confession_immediately (s : RiteStage)
    (h : next s = some .sent) : s = .confessed := by
  cases s <;> simp_all [next]
theorem altar_not_person : Target.altar ≠ Target.people := by decide
theorem sanctuary_not_priest : Target.sanctuary ≠ Target.priest := by decide
theorem at_altar_three_facility_targets :
    Target.sanctuary ∈ completedTargets .altar ∧
    Target.tent ∈ completedTargets .altar ∧
    Target.altar ∈ completedTargets .altar := by simp [completedTargets]
theorem all_targets_at_modeled_completion (x : Target) :
    x ∈ completedTargets .burntOfferings := by cases x <;> simp [completedTargets]

-- Gate describes authorization and linens, not sufficiency for safe entry; incense cover is separate.
def entryGate (authorized appointedTime linen : Bool) : Bool :=
  authorized && appointedTime && linen

def coverRequirement (cloudCovers : Bool) : Bool := cloudCovers

def tentExclusive (otherPersonPresent : Bool) : Bool := !otherPersonPresent

theorem entry_rejects_unappointed : entryGate true false true = false := rfl
theorem entry_rejects_unauthorized : entryGate false true true = false := rfl
theorem entry_rejects_missing_linen : entryGate true true false = false := rfl
theorem entry_gate_all_three : entryGate true true true = true := rfl
theorem incense_cover_distinct_from_entry : entryGate true true true = true ∧ coverRequirement false = false := by decide
theorem no_other_person_during_inner_rite : tentExclusive true = false := rfl
theorem no_other_person_satisfies_exclusion : tentExclusive false = true := rfl

inductive Resident where
  | native | sojourner
  deriving DecidableEq, Repr

def annualObligation (_ : Resident) (month day : Nat) : Bool :=
  month == 7 && day == 10

theorem native_tenth_seventh : annualObligation .native 7 10 = true := rfl
theorem sojourner_tenth_seventh : annualObligation .sojourner 7 10 = true := rfl
theorem annual_obligation_scope_equal (m d : Nat) :
    annualObligation .native m d = annualObligation .sojourner m d := rfl
theorem annual_other_day_not_this_appointment : annualObligation .native 7 9 = false := rfl

inductive BloodLifeReading where
  | lifeInBlood | lifeIsBlood
  deriving DecidableEq, Repr
inductive AtoningPhrase where
  | byLife | inPlaceOfLife
  deriving DecidableEq, Repr
inductive Edition where
  | hebrew | swete
  deriving DecidableEq, Repr

def lifeReading : Edition → BloodLifeReading
  | .hebrew => .lifeInBlood
  | .swete => .lifeIsBlood
def bloodPhrase : Edition → AtoningPhrase
  | .hebrew => .byLife
  | .swete => .inPlaceOfLife

theorem hebrew_life_in_blood : lifeReading .hebrew = .lifeInBlood := rfl
theorem swete_life_is_blood : lifeReading .swete = .lifeIsBlood := rfl
theorem life_reading_difference : lifeReading .hebrew ≠ lifeReading .swete := by decide
theorem hebrew_by_life_candidate : bloodPhrase .hebrew = .byLife := rfl
theorem swete_in_place_of_life : bloodPhrase .swete = .inPlaceOfLife := rfl
theorem blood_phrase_difference : bloodPhrase .hebrew ≠ bloodPhrase .swete := by decide

inductive BloodUse where
  | altarGiven | food | huntedDrainCover
  deriving DecidableEq, Repr
def useInstruction : BloodUse → Bool
  | .altarGiven | .huntedDrainCover => true
  | .food => false

theorem altar_blood_given_permitted : useInstruction .altarGiven = true := rfl
theorem food_blood_prohibited : useInstruction .food = false := rfl
theorem hunted_blood_drain_cover : useInstruction .huntedDrainCover = true := rfl
theorem permitted_altar_not_food : useInstruction .altarGiven ≠ useInstruction .food := by decide
def bloodProhibited (_ : Resident) : Bool := true
theorem resident_blood_prohibition_equal : bloodProhibited .native = bloodProhibited .sojourner := rfl

-- 17:15–16 distinguishes transient impurity and omission of required cleansing.
inductive CarcassOutcome where
  | cleanAtEvening | bearsIniquity | waitsUntilEvening | unspecified
  deriving DecidableEq, Repr

def carcassOutcome (washed bathed evening : Bool) : CarcassOutcome :=
  if washed && bathed then
    if evening then .cleanAtEvening else .waitsUntilEvening
  else if !washed && !bathed then .bearsIniquity else .unspecified

theorem carcass_wash_bathe_evening : carcassOutcome true true true = .cleanAtEvening := rfl
theorem carcass_wait_until_evening : carcassOutcome true true false = .waitsUntilEvening := rfl
theorem carcass_omission_bears_own_iniquity : carcassOutcome false false true = .bearsIniquity := rfl
theorem carcass_partial_compliance_unresolved : carcassOutcome true false true = .unspecified := rfl

inductive Conduct where
  | specifiedProhibited | unspecified
  deriving DecidableEq, Repr
inductive Nation where
  | predecessor | israel
  deriving DecidableEq, Repr

-- Restricted to the conduct enumerated in 18:6–23 and the stated consequences.
def individualCutoff (_ : Resident) (act : Conduct) : Bool :=
  act == .specifiedProhibited
-- The model reports the stated warning; it does not calculate an empirical threshold.
def landWarning (_ : Nation) (defiles : Bool) : Bool := defiles
def statuteLife (observes : Bool) : Bool := observes

theorem specified_act_native_cutoff : individualCutoff .native .specifiedProhibited = true := rfl
theorem specified_act_sojourner_cutoff : individualCutoff .sojourner .specifiedProhibited = true := rfl
theorem cutoff_independent_of_residency (c : Conduct) :
    individualCutoff .native c = individualCutoff .sojourner c := rfl
theorem no_cutoff_inferred_from_unspecified_act : individualCutoff .native .unspecified = false := rfl
theorem predecessor_land_defilement_warning : landWarning .predecessor true = true := rfl
theorem israel_land_defilement_warning : landWarning .israel true = true := rfl
theorem israel_no_exemption (b : Bool) :
    landWarning .israel b = landWarning .predecessor b := rfl
theorem life_in_observed_statutes : statuteLife true = true := rfl

end ScriptureLean.Studies.Leviticus.AtonementBloodLife
