import Std

namespace ScriptureLean.Studies.Leviticus.ExaminationRestoration

inductive Verdict where
  | clean | unclean | observe
  deriving DecidableEq, Repr

inductive Edition where
  | hebrew | swete
  deriving DecidableEq, Repr

-- Restricted to the specified examination cases; no diagnosis of modern disease.
-- The 13:4 observation branch assumes the white-spot context.
-- Mixed signs are left undefined rather than inferred from a missing condition.
def initial (whiteHair deepSurface : Bool) : Option Verdict :=
  if whiteHair && deepSurface then some .unclean
  else if !whiteHair && !deepSurface then some .observe else none

def reassess (spread faded second : Bool) : Verdict :=
  if spread then .unclean else if faded && second then .clean else .observe

def fullWhiteCase (rawFlesh : Bool) : Verdict :=
  if rawFlesh then .unclean else .clean

def chronicConfinement : Edition → Bool
  | .hebrew => false
  | .swete => true

def scalpObserve (edition : Edition) (deep blackHair yellowHair : Bool) : Bool :=
  !deep && (match edition with | .hebrew => !blackHair | .swete => !yellowHair)

def bald (redWhiteAffliction : Bool) : Verdict :=
  if redWhiteAffliction then .unclean else .clean

theorem initial_deep_white_hair : initial true true = some .unclean := rfl
theorem white_hair_alone_unresolved : initial true false = none := rfl
theorem depth_alone_unresolved : initial false true = none := rfl
theorem reassessment_spread : reassess true false false = .unclean := rfl
theorem first_stable_observed : reassess false true false = .observe := rfl
theorem second_faded_stable_clean : reassess false true true = .clean := rfl
theorem second_spread_precludes_clean : reassess true true true ≠ .clean := by decide
theorem all_white_clean : fullWhiteCase false = .clean := rfl
theorem raw_flesh_unclean : fullWhiteCase true = .unclean := rfl
theorem raw_flesh_reversal : fullWhiteCase true ≠ fullWhiteCase false := by decide
theorem hebrew_chronic_no_confinement : chronicConfinement .hebrew = false := rfl
theorem swete_chronic_confinement : chronicConfinement .swete = true := rfl
theorem edition_confinement_diverges : chronicConfinement .hebrew ≠ chronicConfinement .swete := by decide
theorem hebrew_scalp_black_absent : scalpObserve .hebrew false false true = true := rfl
theorem swete_scalp_yellow_present : scalpObserve .swete false false true = false := rfl
theorem scalp_edition_diverges : scalpObserve .hebrew false true false ≠ scalpObserve .swete false true false := by decide
theorem baldness_alone_clean : bald false = .clean := rfl
theorem bald_with_affliction_unclean : bald true = .unclean := rfl

inductive MaterialAction where
  | observe | wash | burn | tearOut | clean
  deriving DecidableEq, Repr

def materialAfterSeven (spread : Bool) : MaterialAction :=
  if spread then .burn else .wash

def materialAfterWash (sameAppearance faded : Bool) : MaterialAction :=
  if sameAppearance then .burn else if faded then .tearOut else .observe

def materialRecurrence (recurs : Bool) : MaterialAction :=
  if recurs then .burn else .wash

theorem material_spread_burn : materialAfterSeven true = .burn := rfl
theorem material_stable_wash : materialAfterSeven false = .wash := rfl
theorem material_persistence_burn : materialAfterWash true false = .burn := rfl
theorem material_faded_removal : materialAfterWash false true = .tearOut := rfl
theorem material_recurrence_burn : materialRecurrence true = .burn := rfl
theorem material_disappearance_second_wash : materialRecurrence false = .wash := rfl

inductive HouseStage where
  | reported | emptied | inspected | closed | repaired | dismantled | cleared
  deriving DecidableEq, Repr

-- The Boolean is stage-local: inspected signs at inspection, Hebrew spread
-- after closure, and recurrent spreading affliction after repair.
-- For the repaired false branch, assume the nonspread/healing case of 14:48.
def houseNext : HouseStage → Bool → HouseStage
  | .reported, _ => .emptied
  | .emptied, _ => .inspected
  | .inspected, true => .closed
  | .inspected, false => .inspected
  | .closed, true => .repaired
  | .closed, false => .closed
  | .repaired, true => .dismantled
  | .repaired, false => .cleared
  | s, _ => s

theorem house_report_empties_first : houseNext .reported true = .emptied := rfl
theorem house_empty_before_examine : houseNext .emptied false = .inspected := rfl
theorem house_inspection_closure : houseNext .inspected true = .closed := rfl
theorem house_spread_requires_repair : houseNext .closed true = .repaired := rfl
theorem house_recurrence_dismantled : houseNext .repaired true = .dismantled := rfl
theorem house_healed_cleared : houseNext .repaired false = .cleared := rfl
theorem house_report_not_dismantled : houseNext .reported true ≠ .dismantled := by decide

inductive Restoration where
  | outside | inspectedHealed | firstCleansing | campOutsideTent | seventhDay | eighthDay
  deriving DecidableEq, Repr

def restore : Restoration → Bool → Restoration
  | .outside, true => .inspectedHealed
  | .outside, false => .outside
  | .inspectedHealed, true => .firstCleansing
  | .firstCleansing, true => .campOutsideTent
  | .campOutsideTent, true => .seventhDay
  | .seventhDay, true => .eighthDay
  | s, _ => s

def campAdmitted : Restoration → Bool
  | .campOutsideTent | .seventhDay | .eighthDay => true
  | _ => false

def tentWaiting : Restoration → Bool
  | .campOutsideTent => true
  | _ => false

theorem unhealed_waits_outside : restore .outside false = .outside := rfl
theorem healed_exam_precedes_rite : restore .outside true = .inspectedHealed := rfl
theorem inspected_not_camp_admitted : campAdmitted .inspectedHealed = false := rfl
theorem inspection_precedes_cleanse : restore .inspectedHealed true = .firstCleansing := rfl
theorem cleanse_precedes_camp : restore .firstCleansing true = .campOutsideTent := rfl
theorem camp_entry_distinct_tent_wait : campAdmitted .campOutsideTent && tentWaiting .campOutsideTent = true := rfl
theorem seventh_before_eighth : restore .seventhDay true = .eighthDay := rfl

inductive MeansOffering where
  | standard | reduced
  deriving DecidableEq, Repr

def meansChoice (sufficient : Bool) : MeansOffering :=
  if sufficient then .standard else .reduced

theorem standard_means_offering : meansChoice true = .standard := rfl
theorem low_means_reduced_offering : meansChoice false = .reduced := rfl

def contactClean (washed evening : Bool) : Bool := washed && evening
def dischargeOfferingReady (cessation sevenDays : Bool) : Bool := cessation && sevenDays
-- 15:31 names defilement of the dwelling, not mere proximity.
def sanctuaryRisk (unclean defilesDwelling : Bool) : Bool := unclean && defilesDwelling

theorem washed_without_evening_not_clean : contactClean true false = false := rfl
theorem evening_without_wash_not_clean_in_wash_case : contactClean false true = false := rfl
theorem washed_and_evening_clean : contactClean true true = true := rfl
theorem cessation_without_wait_not_ready : dischargeOfferingReady true false = false := rfl
theorem wait_without_cessation_not_ready : dischargeOfferingReady false true = false := rfl
theorem cessation_and_wait_ready : dischargeOfferingReady true true = true := rfl
theorem unclean_defiles_dwelling_risk : sanctuaryRisk true true = true := rfl
theorem unclean_without_defilement_not_this_risk : sanctuaryRisk true false = false := rfl
theorem clean_defilement_not_this_conjunction : sanctuaryRisk false true = false := rfl

-- The display of Swete 14:39 has a negative which cannot be silently harmonized.
def seventhHouseSpreadReading : Edition → Bool
  | .hebrew => true
  | .swete => false

theorem hebrew_house_spread_reading : seventhHouseSpreadReading .hebrew = true := rfl
theorem swete_house_nospread_reading : seventhHouseSpreadReading .swete = false := rfl
theorem house_seventh_day_edition_diverges : seventhHouseSpreadReading .hebrew ≠ seventhHouseSpreadReading .swete := by decide

-- Distinguish repair following observed spread from the separate recurrence plus spread case.
def recurrenceSpread (recurs spread : Bool) : Bool := recurs && spread
theorem recurrence_alone_not_destruction_gate : recurrenceSpread true false = false := rfl
theorem recurrent_and_spreading_destruction_gate : recurrenceSpread true true = true := rfl

end ScriptureLean.Studies.Leviticus.ExaminationRestoration
