import ScriptureLean.Studies.Numbers.PeorCensusSuccession
import ScriptureLean.Studies.Leviticus.AppointedTimesEquitableLaw
namespace ScriptureLean.Studies.Numbers.AppointedOfferingsVows
-- Quantities describe the named additional offerings only. No inferred calendar collisions.
structure Animals where
 bulls : Nat
 rams : Nat
 lambs : Nat
 goats : Nat
 deriving DecidableEq, Repr
def plus (a b : Animals) : Animals := ⟨a.bulls+b.bulls,a.rams+b.rams,a.lambs+b.lambs,a.goats+b.goats⟩
def times (n : Nat) (a : Animals) : Animals := ⟨n*a.bulls,n*a.rams,n*a.lambs,n*a.goats⟩
def daily : Animals := ⟨0,0,2,0⟩
def sabbathExtra : Animals := ⟨0,0,2,0⟩
def monthExtra : Animals := ⟨2,1,7,1⟩
def unleavenedExtra : Animals := ⟨2,1,7,1⟩
def firstfruitsExtra : Animals := ⟨2,1,7,1⟩
def signalExtra : Animals := ⟨1,1,7,1⟩
def atonementExtra : Animals := ⟨1,1,7,1⟩
def eighthExtra : Animals := ⟨1,1,7,1⟩
def feastBullCounts : List Nat := [13,12,11,10,9,8,7]
def feastExtra (b : Nat) : Animals := ⟨b,2,14,1⟩
def aggregate (xs : List Animals) : Animals := xs.foldl plus ⟨0,0,0,0⟩
def sevenFeastExtra := aggregate (feastBullCounts.map feastExtra)
def eightFeastExtra := plus sevenFeastExtra eighthExtra
theorem daily_two_lambs : daily.lambs = 2 := rfl
theorem daily_morning_evening : (1 : Nat) + 1 = daily.lambs := rfl
theorem sabbath_additional : (plus daily sabbathExtra).lambs = 4 := rfl
theorem month_composition : monthExtra = ⟨2,1,7,1⟩ := rfl
theorem month_plus_daily : plus daily monthExtra = ⟨2,1,9,1⟩ := rfl
theorem unleavened_seven_days : times 7 unleavenedExtra = ⟨14,7,49,7⟩ := rfl
theorem firstfruits_matching_quantity : firstfruitsExtra = monthExtra := rfl
theorem signal_plus_month_and_daily : plus (plus daily monthExtra) signalExtra = ⟨3,2,16,2⟩ := rfl
theorem atonement_extra_separate : atonementExtra = signalExtra := rfl
theorem feast_days_seven : feastBullCounts.length = 7 := rfl
theorem feast_bulls_descending : feastBullCounts = [13,12,11,10,9,8,7] := rfl
theorem feast_bulls_decrease_one : ∀ i : Fin 6, feastBullCounts[i.val]! = feastBullCounts[i.val+1]! + 1 := by decide
theorem feast_seven_aggregate : sevenFeastExtra = ⟨70,14,98,7⟩ := by decide
theorem feast_eighth_distinct : eighthExtra = ⟨1,1,7,1⟩ := rfl
theorem feast_eight_aggregate : eightFeastExtra = ⟨71,15,105,8⟩ := by decide
theorem feast_daily_plus_only_named : plus eightFeastExtra (times 8 daily) = ⟨71,15,121,8⟩ := by decide
-- Grain units are tenths of an ephah; wine units are twelfths of a hin.
-- These are projections of the explicitly named rates; do not apply a rate to an unmentioned kind.
def grainTenths (a : Animals) := 3*a.bulls+2*a.rams+a.lambs
def wineTwelfths (a : Animals) := 6*a.bulls+4*a.rams+3*a.lambs
theorem daily_grain : grainTenths daily = 2 := rfl
theorem daily_wine : wineTwelfths daily = 6 := rfl
theorem month_grain : grainTenths monthExtra = 15 := rfl
theorem month_wine : wineTwelfths monthExtra = 37 := rfl
theorem seven_feast_grain : grainTenths sevenFeastExtra = 336 := by decide
theorem eight_feast_grain : grainTenths eightFeastExtra = 348 := by decide
theorem seven_feast_wine_if_named_rates : wineTwelfths sevenFeastExtra = 770 := by decide
theorem eight_feast_wine_if_named_rates : wineTwelfths eightFeastExtra = 801 := by decide
inductive CalendarEvent where | passover | unleavenedStart | firstMonthEndFeast | signal | atonement | seventhMonthFeast | eighthAssembly
 deriving DecidableEq, Repr
def fixedDate : CalendarEvent → Nat × Nat
 | .passover => (1,14) | .unleavenedStart => (1,15) | .firstMonthEndFeast => (1,21)
 | .signal => (7,1) | .atonement => (7,10) | .seventhMonthFeast => (7,15) | .eighthAssembly => (7,22)
theorem passover_date : fixedDate .passover = (1,14) := rfl
theorem unleavened_start_after_passover : (fixedDate .unleavenedStart).2 = (fixedDate .passover).2+1 := rfl
theorem unleavened_last_calculated : (fixedDate .firstMonthEndFeast).2 = (fixedDate .unleavenedStart).2+6 := rfl
theorem signal_date : fixedDate .signal = (7,1) := rfl
theorem atonement_date : fixedDate .atonement = (7,10) := rfl
theorem seventh_feast_date : fixedDate .seventhMonthFeast = (7,15) := rfl
theorem eighth_assembly_calculated : (fixedDate .eighthAssembly).2 = (fixedDate .seventhMonthFeast).2+7 := rfl
-- Limited models of Numbers 30. Roles are passage-specific, and unknown hearing receives no inferred outcome.
inductive Case where | man | daughterInFathersHouse | married | widow | divorced
 deriving DecidableEq, Repr
inductive Response where | unheard | silenceOnHearingDay | annulOnHearingDay | annulLater
 deriving DecidableEq, Repr
inductive Standing where | stands | annulled | laterActWithLiability | unspecified
 deriving DecidableEq, Repr
def vowStatus (c : Case) (r : Response) : Standing :=
 match c with
 | .man | .widow | .divorced => .stands
 | .daughterInFathersHouse =>
   match r with
   | .silenceOnHearingDay => .stands
   | .annulOnHearingDay => .annulled
   | _ => .unspecified
 | .married =>
   match r with
   | .silenceOnHearingDay => .stands
   | .annulOnHearingDay => .annulled
   | .annulLater => .laterActWithLiability
   | .unheard => .unspecified
theorem male_spoken_obligation : ∀ r, vowStatus .man r = .stands := by intro r; cases r <;> rfl
theorem widow_independent : ∀ r, vowStatus .widow r = .stands := by intro r; cases r <;> rfl
theorem divorced_independent : ∀ r, vowStatus .divorced r = .stands := by intro r; cases r <;> rfl
theorem daughter_silence_stands : vowStatus .daughterInFathersHouse .silenceOnHearingDay = .stands := rfl
theorem daughter_same_day_annulled : vowStatus .daughterInFathersHouse .annulOnHearingDay = .annulled := rfl
theorem daughter_later_unspecified : vowStatus .daughterInFathersHouse .annulLater = .unspecified := rfl
theorem husband_silence_stands : vowStatus .married .silenceOnHearingDay = .stands := rfl
theorem husband_same_day_annulled : vowStatus .married .annulOnHearingDay = .annulled := rfl
theorem husband_later_liability : vowStatus .married .annulLater = .laterActWithLiability := rfl
theorem husband_later_not_same_day : vowStatus .married .annulLater ≠ vowStatus .married .annulOnHearingDay := by decide
theorem hearing_unknown_daughter : vowStatus .daughterInFathersHouse .unheard = .unspecified := rfl
theorem hearing_unknown_married : vowStatus .married .unheard = .unspecified := rfl
theorem annulment_requires_named_day (c : Case) (r : Response) :
 vowStatus c r = .annulled → r = .annulOnHearingDay := by cases c <;> cases r <;> decide
theorem independent_cases_not_annulled (r : Response) :
 vowStatus .man r ≠ .annulled ∧ vowStatus .widow r ≠ .annulled ∧ vowStatus .divorced r ≠ .annulled := by cases r <;> decide
end ScriptureLean.Studies.Numbers.AppointedOfferingsVows
