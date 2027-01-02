import ScriptureLean.Studies.Numbers.BalaamBlessingOracles
namespace ScriptureLean.Studies.Numbers.PeorCensusSuccession
open ScriptureLean.Studies.Numbers.CensusCampLevites
-- Named census projections, preserving both witnesses without repairing their totals.
def secondCensus (w : Witness) : Tribe → Nat
 | .reuben => 43730 | .simeon => 22200 | .gad => if w = .hebrew then 40500 else 44500
 | .judah => 76500 | .issachar => 64300 | .zebulun => 60500
 | .manasseh => 52700 | .ephraim => 32500
 | .benjamin => if w = .hebrew then 45600 else 35500
 | .dan => if w = .hebrew then 64400 else 64600
 | .asher => if w = .hebrew then 53400 else 43600
 | .naphtali => if w = .hebrew then 45400 else 30300
 | .levi => 0
def secondOrder : Witness → List Tribe
 | .hebrew => [.reuben,.simeon,.gad,.judah,.issachar,.zebulun,.manasseh,.ephraim,.benjamin,.dan,.asher,.naphtali]
 | .swete => [.reuben,.simeon,.judah,.issachar,.zebulun,.gad,.asher,.manasseh,.ephraim,.benjamin,.dan,.naphtali]
def statedSecondTotal (_ : Witness) : Nat := 601730
def componentTotal (w : Witness) := sumBy (secondCensus w) (secondOrder w)
theorem second_twelve_hebrew : (secondOrder .hebrew).length = 12 := rfl
theorem second_twelve_swete : (secondOrder .swete).length = 12 := rfl
theorem second_orders_differ : secondOrder .hebrew ≠ secondOrder .swete := by decide
theorem second_hebrew_same_tribes : ∀ t, t ∈ secondOrder .hebrew ↔ t ∈ countedTribes := by intro t; cases t <;> decide
theorem second_swete_same_tribes : ∀ t, t ∈ secondOrder .swete ↔ t ∈ countedTribes := by intro t; cases t <;> decide
theorem second_hebrew_sum : componentTotal .hebrew = statedSecondTotal .hebrew := by decide
theorem second_swete_sum : componentTotal .swete = 570930 := by decide
theorem second_stated_totals_equal : statedSecondTotal .hebrew = statedSecondTotal .swete := rfl
theorem second_swete_mismatch : componentTotal .swete ≠ statedSecondTotal .swete := by decide
theorem second_swete_shortfall : statedSecondTotal .swete - componentTotal .swete = 30800 := by decide
theorem second_gad_diff : secondCensus .hebrew .gad ≠ secondCensus .swete .gad := by decide
theorem second_benjamin_diff : secondCensus .hebrew .benjamin ≠ secondCensus .swete .benjamin := by decide
theorem second_dan_diff : secondCensus .hebrew .dan ≠ secondCensus .swete .dan := by decide
theorem second_asher_diff : secondCensus .hebrew .asher ≠ secondCensus .swete .asher := by decide
theorem second_naphtali_diff : secondCensus .hebrew .naphtali ≠ secondCensus .swete .naphtali := by decide
theorem second_reuben_equal : secondCensus .hebrew .reuben = secondCensus .swete .reuben := rfl
theorem second_manasseh_equal : secondCensus .hebrew .manasseh = secondCensus .swete .manasseh := rfl
theorem hebrew_first_to_second_difference : statedMilitaryTotal .hebrew - statedSecondTotal .hebrew = 1820 := by decide
theorem simeon_decrease : censusOne .hebrew .simeon - secondCensus .hebrew .simeon = 37100 := by decide
theorem manasseh_increase : secondCensus .hebrew .manasseh - censusOne .hebrew .manasseh = 20500 := by decide
def statedSecondLevites (_ : Witness) : Nat := 23000
theorem second_levites_separate : Tribe.levi ∉ secondOrder .hebrew ∧ Tribe.levi ∉ secondOrder .swete := by decide
theorem levites_second_delta : statedSecondLevites .hebrew - statedLevites .hebrew = 1000 := by decide
theorem second_levite_month_gate : leviteCountEligible true true 1 = true := by decide
theorem second_military_year_gate : militaryEligible true true true 20 = true := by decide
def landByNumberNamed := true
def landByLotNamed := true
theorem both_allocation_constraints : landByNumberNamed = true ∧ landByLotNamed = true := by decide
-- Counts are not complete individual registers; the stated exception is scoped to the first counted class.
inductive FirstCountSurvivor where | caleb | joshua deriving DecidableEq, Repr
def namedExceptions : List FirstCountSurvivor := [.caleb,.joshua]
theorem two_named_exceptions : namedExceptions.length = 2 := rfl
theorem caleb_named_exception : FirstCountSurvivor.caleb ∈ namedExceptions := by decide
theorem joshua_named_exception : FirstCountSurvivor.joshua ∈ namedExceptions := by decide
def korahSonsDiedReported := false
theorem korah_sons_explicitly_spared : korahSonsDiedReported = false := rfl
-- Peor narrative attribution, not a general license to act.
def phinehasAtonementReported := true
def covenantPeaceStated := true
def priesthoodCovenantStated := true
theorem zeal_atonement_stated : phinehasAtonementReported = true := rfl
theorem peace_covenant_stated : covenantPeaceStated = true := rfl
theorem priesthood_covenant_stated : priesthoodCovenantStated = true := rfl
theorem peace_and_priesthood_distinguished : covenantPeaceStated = true ∧ priesthoodCovenantStated = true := by decide
-- Named fallback statute, beginning when no son exists. No general rule on a son is inferred from this passage alone.
inductive Recipient where | daughter | brother | fathersBrother | nearestKin deriving DecidableEq, Repr
def inheritanceFallback (son daughter brother fathersBrother kin : Bool) : Option Recipient :=
 if son then none else if daughter then some .daughter else if brother then some .brother
 else if fathersBrother then some .fathersBrother else if kin then some .nearestKin else none
theorem son_present_outside_fallback (d b f k : Bool) : inheritanceFallback true d b f k = none := rfl
theorem daughter_priority (b f k : Bool) : inheritanceFallback false true b f k = some .daughter := rfl
theorem brother_priority (f k : Bool) : inheritanceFallback false false true f k = some .brother := rfl
theorem fathers_brother_priority (k : Bool) : inheritanceFallback false false false true k = some .fathersBrother := rfl
theorem nearest_kin_when_no_others : inheritanceFallback false false false false true = some .nearestKin := rfl
theorem no_supplied_kin_no_named_result : inheritanceFallback false false false false false = none := rfl
theorem daughter_requires_no_son (s d b f k : Bool) :
 inheritanceFallback s d b f k = some .daughter → s = false := by
 cases s <;> cases d <;> cases b <;> cases f <;> cases k <;> decide
theorem daughter_precedes_brother : inheritanceFallback false true true true true = some .daughter := rfl
def namedDaughters : List String := ["Mahlah","Noah","Hoglah","Milcah","Tirzah"]
theorem five_named_daughters : namedDaughters.length = 5 := rfl
def petitionApproved := true
theorem petition_approved : petitionApproved = true := rfl
-- Leadership requested, appointed and publicly commissioned; priestly inquiry remains distinct.
inductive AppointedPerson where | joshua | eleazar deriving DecidableEq, Repr
def publicLeadershipCommission : AppointedPerson → Bool | .joshua => true | .eleazar => false
def priestlyInquiryRole : AppointedPerson → Bool | .eleazar => true | .joshua => false
theorem joshua_commission : publicLeadershipCommission .joshua = true := rfl
theorem eleazar_inquiry_role : priestlyInquiryRole .eleazar = true := rfl
theorem leadership_not_priestly_inquiry : publicLeadershipCommission .joshua = true ∧ priestlyInquiryRole .joshua = false := by decide
theorem inquiry_role_not_joshua_commission : priestlyInquiryRole .eleazar = true ∧ publicLeadershipCommission .eleazar = false := by decide
def joshuaRuachReported := true
def laidHandsReported := true
theorem ruach_and_commission_distinct_reports : joshuaRuachReported = true ∧ laidHandsReported = true := by decide
end ScriptureLean.Studies.Numbers.PeorCensusSuccession
