namespace ScriptureLean.Studies.Leviticus.ConsecrationPresence

/-- Scoped model of Lev 7:15–18. Days are counted from presentation, day 0. -/
inductive WellBeingKind where
  | thanksgiving | vow | freewill
  deriving DecidableEq, Repr

def allowedDay (k : WellBeingKind) (day : Nat) : Prop :=
  match k with
  | .thanksgiving => day = 0
  | .vow | .freewill => day ≤ 1

def eatEligible (k : WellBeingKind) (day : Nat) (foodClean eaterClean : Prop) : Prop :=
  allowedDay k day ∧ foodClean ∧ eaterClean

theorem thanksgiving_day_zero : allowedDay .thanksgiving 0 := rfl
theorem thanksgiving_next_day_not_allowed : ¬ allowedDay .thanksgiving 1 := by simp [allowedDay]
theorem vow_next_day_allowed : allowedDay .vow 1 := by simp [allowedDay]
theorem freewill_next_day_allowed : allowedDay .freewill 1 := by simp [allowedDay]
theorem third_day_thanksgiving_not_allowed : ¬ allowedDay .thanksgiving 2 := by simp [allowedDay]
theorem third_day_vow_not_allowed : ¬ allowedDay .vow 2 := by simp [allowedDay]
theorem third_day_freewill_not_allowed : ¬ allowedDay .freewill 2 := by simp [allowedDay]
theorem clean_food_required {k d f e} (h : eatEligible k d f e) : f := h.2.1
theorem clean_eater_required {k d f e} (h : eatEligible k d f e) : e := h.2.2
theorem time_permission_not_sufficient : ¬ eatEligible .vow 0 False True := by
  intro h; exact h.2.1
theorem clean_food_not_sufficient : ¬ eatEligible .vow 0 True False := by
  intro h; exact h.2.2

/-- Lev 7:18–21 describes distinct evaluations for offerer and eater.
    The model does not settle the mode of being cut off. -/
structure Evaluation where
  creditedToOfferer : Prop
  eaterBearsIniquity : Prop

def thirdDayEating (e : Evaluation) : Prop :=
  ¬ e.creditedToOfferer ∧ e.eaterBearsIniquity

theorem third_day_not_credited {e} (h : thirdDayEating e) : ¬ e.creditedToOfferer := h.1
theorem third_day_eater_liability {e} (h : thirdDayEating e) : e.eaterBearsIniquity := h.2
theorem offerer_and_eater_evaluations_distinct :
    ∃ e : Evaluation, e.creditedToOfferer ∧ e.eaterBearsIniquity :=
  ⟨⟨True, True⟩, trivial, trivial⟩

/-- Named dispositions (Lev 7:7–10, 24, 31–34; 8:29).
    This finite model records entitlements only for the instances described. -/
inductive Portion where
  | preparedGrain | mixedOrDryGrain | skin | breast | rightLimb | installationBreast
  deriving DecidableEq, Repr
inductive Recipient where
  | presentingPriest | allSons | aaronAndSons | officiatingSon | moses
  deriving DecidableEq, Repr
def assigned : Portion → Recipient
  | .preparedGrain => .presentingPriest
  | .mixedOrDryGrain => .allSons
  | .skin => .presentingPriest
  | .breast => .aaronAndSons
  | .rightLimb => .officiatingSon
  | .installationBreast => .moses

theorem prepared_grain_assignment : assigned .preparedGrain = .presentingPriest := rfl
theorem mixed_grain_assignment : assigned .mixedOrDryGrain = .allSons := rfl
theorem skin_assignment : assigned .skin = .presentingPriest := rfl
theorem breast_assignment : assigned .breast = .aaronAndSons := rfl
theorem limb_assignment : assigned .rightLimb = .officiatingSon := rfl
theorem installation_breast_assignment : assigned .installationBreast = .moses := rfl
theorem installation_not_general_breast : assigned .installationBreast ≠ assigned .breast := by decide

structure FatDisposition where
  workPermitted : Prop
  foodPermitted : Prop
def carcassFat : FatDisposition := ⟨True, False⟩
theorem carcass_fat_work_allowed : carcassFat.workPermitted := trivial
theorem carcass_fat_food_not_allowed : ¬ carcassFat.foodPermitted := by intro h; exact h

/-- Consecration and atonement referents; models named scopes, not ontology. -/
inductive Referent where
  | dwelling | altar | garments | priest | people
  deriving DecidableEq, Repr
def isPerson : Referent → Bool
  | .priest | .people => true
  | _ => false
def altarPurified : Referent := .altar
theorem altar_is_distinct_from_priest : altarPurified ≠ .priest := by decide
theorem altar_is_not_a_person : isPerson altarPurified = false := rfl
theorem named_priest_is_person : isPerson .priest = true := rfl

/-- Hebrew and Swete preserve different first subsidiary beneficiaries at Lev 9:7.
    Both witnesses prescribe an additional people's offering. -/
inductive Witness where | hebrew | swete
inductive Beneficiary where | self | people | household
  deriving DecidableEq
def firstSubsidiary : Witness → Beneficiary
  | .hebrew => .people
  | .swete => .household
def laterBeneficiary (_ : Witness) : Beneficiary := .people
theorem hebrew_first_people : firstSubsidiary .hebrew = .people := rfl
theorem swete_first_household : firstSubsidiary .swete = .household := rfl
theorem first_beneficiary_difference : firstSubsidiary .hebrew ≠ firstSubsidiary .swete := by decide
theorem later_people_shared (w : Witness) : laterBeneficiary w = .people := rfl

/-- Named stages in Lev 8:33–36 and 9:1, 7–24, not universal ritual causality. -/
def installationDays : Nat := 7
def inauguralDay : Nat := 8
theorem installation_seven_days : installationDays = 7 := rfl
theorem inaugural_eighth_day : inauguralDay = 8 := rfl
theorem installation_precedes_inauguration : installationDays < inauguralDay := by decide

inductive Stage where
  | ownOffering | peoplesOffering | firstBlessing | tentEntry | exitAndBlessing | publicGlory | fireAndResponse
  deriving DecidableEq
def stageIndex : Stage → Nat
  | .ownOffering => 0
  | .peoplesOffering => 1
  | .firstBlessing => 2
  | .tentEntry => 3
  | .exitAndBlessing => 4
  | .publicGlory => 5
  | .fireAndResponse => 6

theorem own_before_people : stageIndex .ownOffering < stageIndex .peoplesOffering := by decide
theorem people_before_blessing : stageIndex .peoplesOffering < stageIndex .firstBlessing := by decide
theorem blessing_before_entry : stageIndex .firstBlessing < stageIndex .tentEntry := by decide
theorem entry_before_exit : stageIndex .tentEntry < stageIndex .exitAndBlessing := by decide
theorem exit_before_glory : stageIndex .exitAndBlessing < stageIndex .publicGlory := by decide
theorem glory_before_fire_response : stageIndex .publicGlory < stageIndex .fireAndResponse := by decide
theorem entry_is_not_public_glory : Stage.tentEntry ≠ .publicGlory := by decide

end ScriptureLean.Studies.Leviticus.ConsecrationPresence
