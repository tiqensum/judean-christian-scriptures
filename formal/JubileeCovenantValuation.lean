import Std

namespace ScriptureLean.Studies.Leviticus.JubileeCovenantValuation

def sabbaticalCount (cycles : Nat) : Nat := cycles * 7
def jubileeOrdinal (cycles : Nat) : Nat := sabbaticalCount cycles + 1
theorem seven_cycles_forty_nine : sabbaticalCount 7 = 49 := rfl
theorem fiftieth_jubilee : jubileeOrdinal 7 = 50 := rfl
theorem jubilee_follows_count (c : Nat) : jubileeOrdinal c = sabbaticalCount c + 1 := rfl

inductive LandYear where
  | ordinary | sabbatical | jubilee
  deriving DecidableEq, Repr
def sowingPermitted : LandYear → Bool
  | .ordinary => true
  | _ => false
def ordinaryReapingPermitted : LandYear → Bool
  | .ordinary => true
  | _ => false
def produceForFood (_ : LandYear) : Bool := true
theorem seventh_year_no_sowing : sowingPermitted .sabbatical = false := rfl
theorem jubilee_no_sowing : sowingPermitted .jubilee = false := rfl
theorem sabbatical_no_ordinary_reaping : ordinaryReapingPermitted .sabbatical = false := rfl
theorem jubilee_no_ordinary_reaping : ordinaryReapingPermitted .jubilee = false := rfl
theorem sabbatical_still_food : produceForFood .sabbatical = true := rfl
theorem jubilee_still_food : produceForFood .jubilee = true := rfl
theorem no_ordinary_reaping_distinct_from_eating :
    ordinaryReapingPermitted .jubilee = false ∧ produceForFood .jubilee = true := by decide

-- Illustrative constant positive per-harvest unit, not a reconstructed price formula.
def illustrativeValue (harvests rate : Nat) : Nat := harvests * rate
theorem fewer_harvests_not_more_value (a b rate : Nat) (h : a ≤ b) :
    illustrativeValue a rate ≤ illustrativeValue b rate := by
  exact Nat.mul_le_mul_right rate h
theorem more_harvests_strictly_more_if_positive (a b rate : Nat) (h : a < b) (r : 0 < rate) :
    illustrativeValue a rate < illustrativeValue b rate := by
  exact Nat.mul_lt_mul_of_pos_right h r

inductive Property where
  | ancestralField | walledHouse | unwalledHouse | leviteHouse | levitePasture
  deriving DecidableEq, Repr
inductive Redemption where
  | continuing | withinOneYear | notSaleCase
  deriving DecidableEq, Repr
inductive JubileeDisposition where
  | returns | retainedIfUnredeemed | notSaleCase
  deriving DecidableEq, Repr
def redemption : Property → Redemption
  | .walledHouse => .withinOneYear
  | .levitePasture => .notSaleCase
  | _ => .continuing
def jubileeDisposition : Property → JubileeDisposition
  | .walledHouse => .retainedIfUnredeemed
  | .levitePasture => .notSaleCase
  | _ => .returns
theorem ancestral_field_redeemable : redemption .ancestralField = .continuing := rfl
theorem ancestral_field_returns : jubileeDisposition .ancestralField = .returns := rfl
theorem walled_house_one_year : redemption .walledHouse = .withinOneYear := rfl
theorem unredeemed_walled_house_not_returned : jubileeDisposition .walledHouse = .retainedIfUnredeemed := rfl
theorem unwalled_house_returns : jubileeDisposition .unwalledHouse = .returns := rfl
theorem levite_house_continuing_redemption : redemption .leviteHouse = .continuing := rfl
theorem levite_house_returns : jubileeDisposition .leviteHouse = .returns := rfl
theorem levite_pasture_not_sale_case : redemption .levitePasture = .notSaleCase := rfl
theorem field_and_walled_house_differ : jubileeDisposition .ancestralField ≠ jubileeDisposition .walledHouse := by decide

inductive Edition where
  | hebrew | swete
  deriving DecidableEq, Repr
inductive FieldReleaseReading where
  | jubileeYear | sixthYearOfRelease
  deriving DecidableEq, Repr
def fieldReleaseReading : Edition → FieldReleaseReading
  | .hebrew => .jubileeYear
  | .swete => .sixthYearOfRelease
theorem hebrew_field_release : fieldReleaseReading .hebrew = .jubileeYear := rfl
theorem swete_field_release : fieldReleaseReading .swete = .sixthYearOfRelease := rfl
theorem field_release_witness_diverges : fieldReleaseReading .hebrew ≠ fieldReleaseReading .swete := by decide

-- 25:39–43,47–55 specify Israelite kin in the named debt-service cases.
inductive Holder where
  | israelite | resident
  deriving DecidableEq, Repr
def debtServantReleased (_ : Holder) (jubilee : Bool) : Bool := jubilee
def harshRuleAllowed (_ : Holder) : Bool := false
theorem Israelite_holder_releases_at_jubilee : debtServantReleased .israelite true = true := rfl
theorem resident_holder_releases_at_jubilee : debtServantReleased .resident true = true := rfl
theorem holder_independent_release (j : Bool) :
    debtServantReleased .israelite j = debtServantReleased .resident j := rfl
theorem no_harsh_rule_Israelite_holder : harshRuleAllowed .israelite = false := rfl
theorem no_harsh_rule_resident_holder : harshRuleAllowed .resident = false := rfl

inductive DisciplineStage where
  | first | second | third | fourth | fifth
  deriving DecidableEq, Repr
def nextIfContinued (s : DisciplineStage) (persists : Bool) : Option DisciplineStage :=
  if !persists then none else
  match s with
  | .first => some .second
  | .second => some .third
  | .third => some .fourth
  | .fourth => some .fifth
  | .fifth => none
theorem nonpersistence_no_modeled_escalation (s : DisciplineStage) :
    nextIfContinued s false = none := rfl
theorem first_to_second_if_persists : nextIfContinued .first true = some .second := rfl
theorem second_to_third_if_persists : nextIfContinued .second true = some .third := rfl
theorem third_to_fourth_if_persists : nextIfContinued .third true = some .fourth := rfl
theorem fourth_to_fifth_if_persists : nextIfContinued .fourth true = some .fifth := rfl
theorem no_further_named_stage : nextIfContinued .fifth true = none := rfl
theorem escalation_requires_persistence (s t : DisciplineStage) (b : Bool)
    (h : nextIfContinued s b = some t) : b = true := by
  cases b <;> simp_all [nextIfContinued]

inductive CovenantRelation where
  | disobedience | discipline | confession | humbledHeart | remembersCovenant
  deriving DecidableEq, Repr
-- Named links rather than claiming an exhaustive causal system.
def explicitlyLinked : CovenantRelation → CovenantRelation → Bool
  | .disobedience, .discipline => true
  | .confession, .humbledHeart => true
  | .humbledHeart, .remembersCovenant => true
  | _,_ => false
theorem disobedience_discipline_link : explicitlyLinked .disobedience .discipline = true := rfl
theorem confession_humbled_link : explicitlyLinked .confession .humbledHeart = true := rfl
theorem humbled_remembrance_link : explicitlyLinked .humbledHeart .remembersCovenant = true := rfl
def covenantAnnulledInExile : Bool := false
theorem exile_not_annulment : covenantAnnulledInExile = false := rfl

-- Named age bands deliberately leave shared endpoint interpretation to review.
inductive Band where
  | monthToFive | fiveToTwenty | twentyToSixty | sixtyPlus
  deriving DecidableEq, Repr
inductive Sex where
  | male | female
  deriving DecidableEq, Repr
def scheduledValuation (e : Edition) (s : Sex) (b : Band) : Nat :=
  match s,b with
  | .male,.monthToFive => 5
  | .female,.monthToFive => 3
  | .male,.fiveToTwenty => 20
  | .female,.fiveToTwenty => if e == .hebrew then 10 else 14
  | .male,.twentyToSixty => 50
  | .female,.twentyToSixty => 30
  | .male,.sixtyPlus => 15
  | .female,.sixtyPlus => 10
theorem adult_male_schedule : scheduledValuation .hebrew .male .twentyToSixty = 50 := rfl
theorem adult_female_schedule : scheduledValuation .hebrew .female .twentyToSixty = 30 := rfl
theorem male_young_schedule : scheduledValuation .hebrew .male .fiveToTwenty = 20 := rfl
theorem hebrew_female_young_schedule : scheduledValuation .hebrew .female .fiveToTwenty = 10 := rfl
theorem swete_female_young_schedule : scheduledValuation .swete .female .fiveToTwenty = 14 := rfl
theorem valuation_disagreement : scheduledValuation .hebrew .female .fiveToTwenty ≠ scheduledValuation .swete .female .fiveToTwenty := by decide
theorem infant_male_female_schedules : scheduledValuation .hebrew .male .monthToFive = 5 ∧ scheduledValuation .hebrew .female .monthToFive = 3 := by decide
theorem elder_male_female_schedules : scheduledValuation .hebrew .male .sixtyPlus = 15 ∧ scheduledValuation .hebrew .female .sixtyPlus = 10 := by decide

inductive ValuationBasis where
  | scheduled | priestAccordingToMeans
  deriving DecidableEq, Repr
def valuationBasis (poorRelativeToSchedule : Bool) : ValuationBasis :=
  if poorRelativeToSchedule then .priestAccordingToMeans else .scheduled
theorem poor_means_adjusted : valuationBasis true = .priestAccordingToMeans := rfl
theorem schedule_not_human_worth : valuationBasis true ≠ valuationBasis false := by decide
-- u represents one fifth of the assessed value.
def redemptionWithFifth (u : Nat) : Nat := u * 6
theorem added_fifth_exact (u : Nat) : redemptionWithFifth u = u * 5 + u := by
  simp [redemptionWithFifth, Nat.mul_succ]

inductive DedicatedField where
  | ancestralSoldWithoutRedemption | purchased
  deriving DecidableEq, Repr
inductive FieldRecipient where
  | priest | originalPossessor
  deriving DecidableEq, Repr
def fieldRecipient : DedicatedField → FieldRecipient
  | .ancestralSoldWithoutRedemption => .priest
  | .purchased => .originalPossessor
theorem dedicated_ancestral_case_priest : fieldRecipient .ancestralSoldWithoutRedemption = .priest := rfl
theorem dedicated_purchased_field_returns : fieldRecipient .purchased = .originalPossessor := rfl
theorem dedicated_field_cases_differ : fieldRecipient .ancestralSoldWithoutRedemption ≠ fieldRecipient .purchased := by decide

inductive TitheKind where
  | produce | herd
  deriving DecidableEq, Repr
def titheRedeemable : TitheKind → Bool
  | .produce => true
  | .herd => false
theorem produce_tithe_redeemable : titheRedeemable .produce = true := rfl
theorem herd_tithe_not_redeemable : titheRedeemable .herd = false := rfl
theorem tithe_redemption_depends_on_kind : titheRedeemable .produce ≠ titheRedeemable .herd := by decide

end ScriptureLean.Studies.Leviticus.JubileeCovenantValuation
