import Std

namespace ScriptureLean.Studies.Leviticus.HolinessJusticePriesthood

inductive Resident where
  | native | sojourner
  deriving DecidableEq, Repr
inductive Status where
  | poor | powerful | other
  deriving DecidableEq, Repr
inductive Verdict where
  | supported | unsupported
  deriving DecidableEq, Repr

-- A two-outcome evidence model for 19:15, not a full court system.
def judge (_ : Status) (evidenceSupports : Bool) : Verdict :=
  if evidenceSupports then .supported else .unsupported
theorem no_poverty_bias (b : Bool) : judge .poor b = judge .other b := rfl
theorem no_power_bias (b : Bool) : judge .powerful b = judge .other b := rfl
theorem justice_invariant_under_status (a b : Status) (e : Bool) :
    judge a e = judge b e := rfl
theorem evidence_changes_verdict (a : Status) :
    judge a true ≠ judge a false := by cases a <;> decide

inductive CropPart where
  | fieldEdge | fallenHarvest | vineyardRemnant | fallenGrape | remainder
  deriving DecidableEq, Repr

def mustLeave : CropPart → Bool
  | .fieldEdge | .fallenHarvest | .vineyardRemnant | .fallenGrape => true
  | .remainder => false

def beneficiary (s : Status) (r : Resident) : Bool :=
  s == .poor || r == .sojourner

theorem field_edge_left : mustLeave .fieldEdge = true := rfl
theorem fallen_harvest_left : mustLeave .fallenHarvest = true := rfl
theorem vineyard_remnant_left : mustLeave .vineyardRemnant = true := rfl
theorem fallen_grape_left : mustLeave .fallenGrape = true := rfl
theorem poor_native_beneficiary : beneficiary .poor .native = true := rfl
theorem sojourner_beneficiary (s : Status) : beneficiary s .sojourner = true := by
  cases s <;> decide
theorem provision_not_judicial_preference :
    beneficiary .poor .native = true ∧ judge .poor false = judge .powerful false := by decide

def wageViolation (retainedOvernight : Bool) : Bool := retainedOvernight
def measureValid (actual represented : Nat) : Bool := actual == represented
theorem retained_wage_prohibited : wageViolation true = true := rfl
theorem honest_measure_valid (n : Nat) : measureValid n n = true := by simp [measureValid]
theorem unequal_measure_invalid (a b : Nat) (h : a ≠ b) : measureValid a b = false := by
  simp [measureValid, h]

-- Model only the listed imperatives, not every condition of holiness.
structure NeighborConduct where
  hates : Bool
  rebukes : Bool
  avenges : Bool
  retainsGrudge : Bool
  loves : Bool
  deriving DecidableEq, Repr

def neighborConforms (c : NeighborConduct) : Bool :=
  !c.hates && c.rebukes && !c.avenges && !c.retainsGrudge && c.loves

theorem love_with_rebuke_possible :
    neighborConforms ⟨false,true,false,false,true⟩ = true := rfl
theorem love_not_license_for_hatred :
    neighborConforms ⟨true,true,false,false,true⟩ = false := rfl
theorem love_not_license_for_vengeance :
    neighborConforms ⟨false,true,true,false,true⟩ = false := rfl
theorem love_not_license_for_grudge :
    neighborConforms ⟨false,true,false,true,true⟩ = false := rfl
theorem omission_of_rebuke_not_all_listed_obligations :
    neighborConforms ⟨false,false,false,false,true⟩ = false := rfl
def loveRequired (_ : Resident) : Bool := true
def oppressProhibited (_ : Resident) : Bool := true
theorem love_native : loveRequired .native = true := rfl
theorem love_sojourner : loveRequired .sojourner = true := rfl
theorem love_scope_equal : loveRequired .native = loveRequired .sojourner := rfl
theorem sojourner_oppression_prohibited : oppressProhibited .sojourner = true := rfl

inductive TreeFruit where
  | notEaten | holyPraise | eaten | unspecified
  deriving DecidableEq, Repr
def fruitRule (year : Nat) : TreeFruit :=
  if year == 0 then .unspecified else if year ≤ 3 then .notEaten
  else if year == 4 then .holyPraise else .eaten
theorem first_year_not_eaten : fruitRule 1 = .notEaten := rfl
theorem second_year_not_eaten : fruitRule 2 = .notEaten := rfl
theorem third_year_not_eaten : fruitRule 3 = .notEaten := rfl
theorem fourth_year_holy : fruitRule 4 = .holyPraise := rfl
theorem fifth_year_eaten : fruitRule 5 = .eaten := rfl

inductive Edition where
  | hebrew | swete
  deriving DecidableEq, Repr
inductive EatingReading where
  | overBlood | onMountains
  deriving DecidableEq, Repr
def eatingReading : Edition → EatingReading
  | .hebrew => .overBlood
  | .swete => .onMountains
theorem hebrew_over_blood : eatingReading .hebrew = .overBlood := rfl
theorem swete_on_mountains : eatingReading .swete = .onMountains := rfl
theorem eating_witness_difference : eatingReading .hebrew ≠ eatingReading .swete := by decide

-- 19:20–22: this case explicitly describes the unfreed woman and noncapital
-- outcome followed by the man's reparation offering; the converse is not inferred.
inductive CaseOutcome where
  | specifiedNoncapitalReparation | unspecified
  deriving DecidableEq, Repr
def restrictedCase (unfreed designated : Bool) : CaseOutcome :=
  if unfreed && designated then .specifiedNoncapitalReparation else .unspecified
theorem specified_unfreed_case_noncapital_reparation : restrictedCase true true = .specifiedNoncapitalReparation := rfl
theorem freed_case_not_decided_here : restrictedCase false true = .unspecified := rfl
theorem undesignated_case_not_decided_here : restrictedCase true false = .unspecified := rfl

-- 20:2–5: stated divine response is not nullified by human concealment.
structure MolechResponse where
  divineOpposition : Bool
  implicatedAssociates : Bool
  deriving DecidableEq, Repr
def response (specifiedAct concealment : Bool) : MolechResponse :=
  ⟨specifiedAct, specifiedAct && concealment⟩
theorem divine_opposition_without_concealment : (response true false).divineOpposition = true := rfl
theorem divine_opposition_with_concealment : (response true true).divineOpposition = true := rfl
theorem concealment_does_not_negate_divine_response (b : Bool) :
    (response true b).divineOpposition = true := rfl
theorem concealment_named_associates : (response true true).implicatedAssociates = true := rfl
theorem no_response_inferred_without_act (b : Bool) :
    (response false b).divineOpposition = false := rfl

-- Role and kinship-specific corpse-contact restrictions in 21:1–3,11.
inductive Role where
  | ordinaryPriest | highPriest
  deriving DecidableEq, Repr
inductive DeadKin where
  | mother | father | son | daughter | brother | unmarriedVirginSister | other
  deriving DecidableEq, Repr
def contactException : Role → DeadKin → Bool
  | .highPriest, _ => false
  | .ordinaryPriest, .other => false
  | .ordinaryPriest, _ => true
theorem ordinary_mother_exception : contactException .ordinaryPriest .mother = true := rfl
theorem ordinary_father_exception : contactException .ordinaryPriest .father = true := rfl
theorem ordinary_child_exception : contactException .ordinaryPriest .son = true ∧ contactException .ordinaryPriest .daughter = true := by decide
theorem ordinary_sibling_exception : contactException .ordinaryPriest .brother = true ∧ contactException .ordinaryPriest .unmarriedVirginSister = true := by decide
theorem unspecified_other_not_named_exception : contactException .ordinaryPriest .other = false := rfl
theorem high_priest_mother_no_exception : contactException .highPriest .mother = false := rfl
theorem high_priest_father_no_exception : contactException .highPriest .father = false := rfl
theorem high_priest_no_corpse_exception (k : DeadKin) : contactException .highPriest k = false := rfl
theorem role_matters_for_parent : contactException .ordinaryPriest .father ≠ contactException .highPriest .father := by decide

-- 21:17–23: eligibility under specified condition only; no deduction of
-- unrestricted access if condition is absent; food entitlement explicitly retained.
inductive RitualActivity where
  | presentOfferings | approachAltar | approachCurtain | eatHoly | eatMostHoly
  deriving DecidableEq, Repr
inductive StatusReading where
  | allowed | barred | notDetermined
  deriving DecidableEq, Repr
def priestlyEligibility (specifiedCondition : Bool) (a : RitualActivity) : StatusReading :=
  if !specifiedCondition then .notDetermined else
    match a with
    | .presentOfferings | .approachAltar | .approachCurtain => .barred
    | .eatHoly | .eatMostHoly => .allowed
theorem specified_condition_offering_barred : priestlyEligibility true .presentOfferings = .barred := rfl
theorem specified_condition_altar_barred : priestlyEligibility true .approachAltar = .barred := rfl
theorem specified_condition_curtain_barred : priestlyEligibility true .approachCurtain = .barred := rfl
theorem specified_condition_holy_food_retained : priestlyEligibility true .eatHoly = .allowed := rfl
theorem specified_condition_most_holy_food_retained : priestlyEligibility true .eatMostHoly = .allowed := rfl
theorem service_restriction_not_food_exclusion :
    priestlyEligibility true .presentOfferings = .barred ∧
    priestlyEligibility true .eatMostHoly = .allowed := by decide
theorem absence_of_condition_not_full_authorization (a : RitualActivity) :
    priestlyEligibility false a = .notDetermined := rfl

end ScriptureLean.Studies.Leviticus.HolinessJusticePriesthood
