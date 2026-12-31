import Std

namespace ScriptureLean.Exodus.RestitutionCovenantRatification

/-- Named restitution patterns in Ex 21:37 and 22:3 (Hebrew numbering).
    Amount measures livestock units in the stated patterns only. -/
inductive Animal where | ox | sheep | donkey deriving DecidableEq
def aliveRecovered (_ : Animal) : Nat := 2
def soldOrSlaughtered : Animal → Option Nat
  | .ox => some 5 | .sheep => some 4 | .donkey => none
theorem alive_ox_double : aliveRecovered .ox = 2 := rfl
theorem alive_sheep_double : aliveRecovered .sheep = 2 := rfl
theorem alive_donkey_double : aliveRecovered .donkey = 2 := rfl
theorem sold_ox_five : soldOrSlaughtered .ox = some 5 := rfl
theorem sold_sheep_four : soldOrSlaughtered .sheep = some 4 := rfl
theorem no_sold_donkey_amount_given : soldOrSlaughtered .donkey = none := rfl

/-- Ex 22:6–14. Cases are intentionally only the named fact patterns.
    No general acquittal from lack of evidence is inferred. -/
inductive CustodyCase where
  | identifiedThief | unidentifiedThief | unwitnessedLossAcceptedOath
  | stolenFromKeeper | tornEvidence | borrowedOwnerAbsent | borrowedOwnerPresent | hired
  deriving DecidableEq
inductive Remedy where | doubleByThief | adjudicate | noRepayment | repay | hirePayment
  deriving DecidableEq
def remedy : CustodyCase → Remedy
  | .identifiedThief => .doubleByThief
  | .unidentifiedThief => .adjudicate
  | .unwitnessedLossAcceptedOath => .noRepayment
  | .stolenFromKeeper => .repay
  | .tornEvidence => .noRepayment
  | .borrowedOwnerAbsent => .repay
  | .borrowedOwnerPresent => .noRepayment
  | .hired => .hirePayment
theorem identified_thief_double : remedy .identifiedThief = .doubleByThief := rfl
theorem unidentified_thief_review : remedy .unidentifiedThief = .adjudicate := rfl
theorem accepted_oath_not_payment : remedy .unwitnessedLossAcceptedOath = .noRepayment := rfl
theorem theft_from_keeper_repayment : remedy .stolenFromKeeper = .repay := rfl
theorem torn_evidence_no_payment : remedy .tornEvidence = .noRepayment := rfl
theorem presence_changes_borrower_case :
  remedy .borrowedOwnerAbsent ≠ remedy .borrowedOwnerPresent := by decide
theorem hired_distinct_from_borrowed :
  remedy .hired ≠ remedy .borrowedOwnerAbsent ∧ remedy .hired ≠ remedy .borrowedOwnerPresent := by decide

/-- Ex 23:1–3,6–8: abstract impartiality guard, not a claim of sufficient
    proof that any particular verdict is correct. -/
structure Adjudication where
  falseReport : Bool
  crowdDistortion : Bool
  poorFavoritism : Bool
  poorDisadvantage : Bool
  bribe : Bool
  deriving DecidableEq
def admissible (c : Adjudication) :=
  !(c.falseReport || c.crowdDistortion || c.poorFavoritism || c.poorDisadvantage || c.bribe)
theorem no_false_report (c : Adjudication) (h : c.falseReport = true) :
    admissible c = false := by simp [admissible,h]
theorem no_crowd_distortion (c : Adjudication) (h : c.crowdDistortion = true) :
    admissible c = false := by simp [admissible,h]
theorem no_poor_favoritism (c : Adjudication) (h : c.poorFavoritism = true) :
    admissible c = false := by simp [admissible,h]
theorem no_poor_disadvantage (c : Adjudication) (h : c.poorDisadvantage = true) :
    admissible c = false := by simp [admissible,h]
theorem no_bribe (c : Adjudication) (h : c.bribe = true) :
    admissible c = false := by simp [admissible,h]
theorem impartial_guard_all_clear : admissible ⟨false,false,false,false,false⟩ = true := rfl

/-- Ex 23:4–5: hostile relationship does not remove the named duties. -/
inductive Distress where | strayingAnimal | burdenedAnimal deriving DecidableEq
inductive Duty where | returnAnimal | helpWithBurden deriving DecidableEq
def duty : Distress → Duty | .strayingAnimal => .returnAnimal | .burdenedAnimal => .helpWithBurden
theorem enemy_stray_return : duty .strayingAnimal = .returnAnimal := rfl
theorem enemy_burden_help : duty .burdenedAnimal = .helpWithBurden := rfl

/-- Ex 22:20–26 and 23:9–12: scope-specific protections.
    The fallow year and weekly rest are not conflated. -/
inductive Protected where | sojourner | widow | orphan | poorBorrower | pledgedGarment
  deriving DecidableEq
inductive Protection where | noOppression | noAffliction | noInterest | returnBySunset
  deriving DecidableEq
def protection : Protected → Protection
  | .sojourner => .noOppression | .widow | .orphan => .noAffliction
  | .poorBorrower => .noInterest | .pledgedGarment => .returnBySunset
theorem sojourner_protected : protection .sojourner = .noOppression := rfl
theorem widow_orphan_protected : protection .widow = .noAffliction ∧ protection .orphan = .noAffliction := by decide
theorem poor_loan_protected : protection .poorBorrower = .noInterest := rfl
theorem pledged_garment_returned : protection .pledgedGarment = .returnBySunset := rfl
inductive Interval where | seventhYear | seventhDay deriving DecidableEq
inductive Benefit where | poorAndWildlife | livestockAndDependents deriving DecidableEq
def benefit : Interval → Benefit
  | .seventhYear => .poorAndWildlife | .seventhDay => .livestockAndDependents
theorem fallow_and_rest_distinct : benefit .seventhYear ≠ benefit .seventhDay := by decide

/-- Ex 23:20–23: preserve speaker and commissioned agent.
    Name-bearing and hearing are model relations, not identity entailments. -/
inductive Actor where | yhwh | messenger | israel deriving DecidableEq
def sends : Actor × Actor := (.yhwh,.messenger)
def nameWithin : Actor × Actor := (.yhwh,.messenger)
def guard : Actor × Actor := (.messenger,.israel)
theorem sender_sent_distinct : sends.1 ≠ sends.2 := by decide
theorem name_bearer_distinct : nameWithin.1 ≠ nameWithin.2 := by decide
theorem guard_recipient_distinct : guard.1 ≠ guard.2 := by decide
theorem commissioned_guard_same_agent : sends.2 = guard.1 := rfl
def responseCondition (hears does : Bool) := hears && does
theorem hearing_without_doing_fails : responseCondition true false = false := rfl
theorem doing_without_hearing_fails : responseCondition false true = false := rfl
theorem condition_both : responseCondition true true = true := rfl

/-- Ex 24:3–8: the narrative order of ratification. A finite trace
    records observation, not a universal necessary liturgical sequence. -/
inductive Event where | oralReport | pledge | writeWords | altarBlood | readBook | pledgeHear | peopleBlood
  deriving DecidableEq
def ordinal : Event → Nat
  | .oralReport => 0 | .pledge => 1 | .writeWords => 2 | .altarBlood => 3
  | .readBook => 4 | .pledgeHear => 5 | .peopleBlood => 6
theorem report_before_pledge : ordinal .oralReport < ordinal .pledge := by decide
theorem write_before_read : ordinal .writeWords < ordinal .readBook := by decide
theorem altar_before_book : ordinal .altarBlood < ordinal .readBook := by decide
theorem read_before_second_pledge : ordinal .readBook < ordinal .pledgeHear := by decide
theorem second_pledge_before_people_blood : ordinal .pledgeHear < ordinal .peopleBlood := by decide
theorem altar_and_people_blood_distinct_events : ordinal .altarBlood ≠ ordinal .peopleBlood := by decide
def totalBlood (half : Nat) := half + half
theorem two_halves_account (n : Nat) : totalBlood n = 2 * n := by unfold totalBlood; omega

/-- Ex 24:10–11: different objects of the perception descriptions.
    Editions are witnesses, not merged into a single literal claim. -/
inductive Edition where | hebrew | swete deriving DecidableEq
inductive Perception where | sawGod | sawPlaceWhereGodStood deriving DecidableEq
def perception : Edition → Perception
  | .hebrew => .sawGod | .swete => .sawPlaceWhereGodStood
theorem witness_objects_distinct : perception .hebrew ≠ perception .swete := by decide

end ScriptureLean.Exodus.RestitutionCovenantRatification
