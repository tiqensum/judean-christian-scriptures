import ScriptureLean.Studies.Numbers.SanctuaryRestitutionNazirite
namespace ScriptureLean.Studies.Numbers.DedicationConsecrationGuidance
open ScriptureLean.Studies.Numbers.CensusCampLevites
open ScriptureLean.Studies.Numbers.SanctuaryRestitutionNazirite
-- 7:3–9: task-specific allocation, not unrestricted access.
def wagons : Clan → Nat | .kohath => 0 | .gershon => 2 | .merari => 4
def oxen : Clan → Nat | .kohath => 0 | .gershon => 4 | .merari => 8
theorem six_wagons : wagons .kohath + wagons .gershon + wagons .merari = 6 := by decide
theorem twelve_oxen : oxen .kohath + oxen .gershon + oxen .merari = 12 := by decide
theorem two_oxen_per_wagon (c : Clan) : oxen c = 2 * wagons c := by cases c <;> decide
theorem one_wagon_per_two_leaders : 2 * 6 = 12 := by decide
theorem kohath_no_wagon : wagons .kohath = 0 := rfl
theorem kohath_no_oxen : oxen .kohath = 0 := rfl
theorem merari_twice_gershon : wagons .merari = 2 * wagons .gershon := by decide
theorem holy_transport_distinct : duty .kohath ≠ duty .merari := by decide
-- 7:12–83: one leader on each of twelve distinct days.
inductive Leader where
  | judah | issachar | zebulun | reuben | simeon | gad
  | ephraim | manasseh | benjamin | dan | asher | naphtali
  deriving DecidableEq, Repr
def day : Leader → Nat
  | .judah => 1 | .issachar => 2 | .zebulun => 3 | .reuben => 4
  | .simeon => 5 | .gad => 6 | .ephraim => 7 | .manasseh => 8
  | .benjamin => 9 | .dan => 10 | .asher => 11 | .naphtali => 12
theorem dedication_days_distinct (a b : Leader) (h : day a = day b) : a = b := by cases a <;> cases b <;> simp_all [day]
theorem dedication_day_range (a : Leader) : 1 ≤ day a ∧ day a ≤ 12 := by cases a <;> decide
theorem judah_first : day .judah = 1 := rfl
theorem naphtali_last : day .naphtali = 12 := rfl
inductive Item where
  | dish | basin | spoon | silverWeight | goldWeight | ascendingBull | ascendingRam
  | ascendingLamb | purificationGoat | wellBeingBull | wellBeingRam | wellBeingGoat | wellBeingLamb
  deriving DecidableEq, Repr
def perLeader : Item → Nat
  | .dish | .basin | .spoon | .ascendingBull | .ascendingRam | .ascendingLamb | .purificationGoat => 1
  | .silverWeight => 130 + 70 | .goldWeight => 10 | .wellBeingBull => 2
  | .wellBeingRam | .wellBeingGoat | .wellBeingLamb => 5
-- Hebrew per-leader schedule; Swete omits the five-goat clause for two leaders.
def contribution (_ : Leader) (i : Item) := perLeader i
def aggregate (i : Item) := 12 * perLeader i
theorem hebrew_same_item_quantity (a b : Leader) (i : Item) : contribution a i = contribution b i := rfl
theorem dishes_total : aggregate .dish = 12 := by decide
theorem basins_total : aggregate .basin = 12 := by decide
theorem spoons_total : aggregate .spoon = 12 := by decide
theorem silver_total : aggregate .silverWeight = 2400 := by decide
theorem gold_total : aggregate .goldWeight = 120 := by decide
theorem ascending_bulls : aggregate .ascendingBull = 12 := by decide
theorem ascending_rams : aggregate .ascendingRam = 12 := by decide
theorem ascending_lambs : aggregate .ascendingLamb = 12 := by decide
theorem purification_goats : aggregate .purificationGoat = 12 := by decide
theorem wellbeing_bulls : aggregate .wellBeingBull = 24 := by decide
theorem wellbeing_rams : aggregate .wellBeingRam = 60 := by decide
theorem wellbeing_goats : aggregate .wellBeingGoat = 60 := by decide
theorem wellbeing_lambs : aggregate .wellBeingLamb = 60 := by decide
def sweteGoats (l : Leader) : Nat := if l = .zebulun ∨ l = .simeon then 0 else 5
def leaders : List Leader := [.judah,.issachar,.zebulun,.reuben,.simeon,.gad,.ephraim,.manasseh,.benjamin,.dan,.asher,.naphtali]
def sweteExplicitGoatSum : Nat := (leaders.map sweteGoats).sum
theorem swete_zebulun_goats_omitted : sweteGoats .zebulun = 0 := by decide
theorem swete_simeon_goats_omitted : sweteGoats .simeon = 0 := by decide
theorem swete_explicit_goat_sum : sweteExplicitGoatSum = 50 := by decide
theorem swete_goat_stated_total_mismatch : sweteExplicitGoatSum ≠ aggregate .wellBeingGoat := by decide
theorem swete_goat_gap : aggregate .wellBeingGoat - sweteExplicitGoatSum = 10 := by decide
-- Zero means no explicit count in displayed clause, not a historical assertion of zero goats.
-- 8:6–22: distinct participants and acts in the consecration sequence.
inductive Act where | purification | congregationHands | presentation | bullOfferings | service deriving DecidableEq, Repr
def stage : Act → Nat | .purification => 1 | .congregationHands => 2 | .presentation => 3 | .bullOfferings => 4 | .service => 5
theorem cleansing_before_service : stage .purification < stage .service := by decide
theorem hands_before_service : stage .congregationHands < stage .service := by decide
theorem offerings_before_service : stage .bullOfferings < stage .service := by decide
theorem presentation_distinct_from_bull_offerings : Act.presentation ≠ Act.bullOfferings := by decide
-- 8:24–26: operational half-open interval; chapter 4 census has separate scope.
def laborEligible (age : Nat) : Bool := decide (25 ≤ age ∧ age < 50)
def retirementAge (age : Nat) : Bool := decide (50 ≤ age)
theorem chapter8_age24 : laborEligible 24 = false := by decide
theorem chapter8_age25 : laborEligible 25 = true := by decide
theorem chapter8_age49 : laborEligible 49 = true := by decide
theorem chapter8_age50 : laborEligible 50 = false := by decide
theorem chapter8_age50_charge : retirementAge 50 = true := by decide
theorem not_both_labor_and_retired (age : Nat) (h : laborEligible age = true) : retirementAge age = false := by
  unfold laborEligible at h
  unfold retirementAge
  have hp := of_decide_eq_true h
  exact decide_eq_false (Nat.not_le_of_gt hp.2)
theorem age25_hebrew_census_distinct : laborEligible 25 = true ∧ serviceAgeEligible .hebrew 25 = false := by decide
theorem age25_swete_census_overlap : laborEligible 25 = true ∧ serviceAgeEligible .swete 25 = true := by decide
theorem age50_census_not_labor : serviceAgeEligible .hebrew 50 = true ∧ serviceAgeEligible .swete 50 = true ∧ laborEligible 50 = false := by decide
theorem age30_overlap : laborEligible 30 = true ∧ serviceAgeEligible .hebrew 30 = true ∧ serviceAgeEligible .swete 30 = true := by decide
-- 9:1–14; scope is named impediments, not a complete legal code.
inductive Appointment where | firstMonth | secondMonth deriving DecidableEq, Repr
def appointment (corpse distant : Bool) : Appointment := if corpse || distant then .secondMonth else .firstMonth
def namedFailure (corpse distant omitted : Bool) : Bool := !corpse && !distant && omitted
def passoverDay (_ : Appointment) : Nat := 14
theorem ordinary_appointment : appointment false false = .firstMonth := rfl
theorem corpse_exception (d : Bool) : appointment true d = .secondMonth := rfl
theorem distance_exception (c : Bool) : appointment c true = .secondMonth := by cases c <;> rfl
theorem both_exception : appointment true true = .secondMonth := rfl
theorem no_named_exception_without_either (c d : Bool) (h : appointment c d = .secondMonth) : c = true ∨ d = true := by cases c <;> cases d <;> simp_all [appointment]
theorem appointment_day_same (a b : Appointment) : passoverDay a = passoverDay b := rfl
theorem unexcused_omission : namedFailure false false true = true := rfl
theorem observance_not_omission (c d : Bool) : namedFailure c d false = false := by cases c <;> cases d <;> rfl
theorem corpse_not_named_failure (d o : Bool) : namedFailure true d o = false := rfl
theorem distant_not_named_failure (c o : Bool) : namedFailure c true o = false := by cases c <;> rfl
theorem failure_requires_no_impediments (c d o : Bool) (h : namedFailure c d o = true) : c = false ∧ d = false ∧ o = true := by cases c <;> cases d <;> cases o <;> simp_all [namedFailure]
inductive Residence where | resident | native deriving DecidableEq, Repr
def observanceRule (_ : Residence) := (14, true, true, false, false)
theorem same_passover_rule : observanceRule .resident = observanceRule .native := rfl
-- 9:15–23: conditional direction, independent of elapsed time.
inductive Cloud where | rests | lifted deriving DecidableEq, Repr
inductive Action where | camp | depart deriving DecidableEq, Repr
def direction (cloud : Cloud) (_ : Nat) : Action := match cloud with | .rests => .camp | .lifted => .depart
theorem cloud_rests_camp (days : Nat) : direction .rests days = .camp := rfl
theorem cloud_lifted_depart (days : Nat) : direction .lifted days = .depart := rfl
theorem duration_invariance (c : Cloud) (a b : Nat) : direction c a = direction c b := rfl
theorem departure_requires_lifted (c : Cloud) (d : Nat) (h : direction c d = .depart) : c = .lifted := by cases c <;> simp_all [direction]
theorem same_duration_opposite_actions (d : Nat) : direction .rests d ≠ direction .lifted d := by change Action.camp ≠ Action.depart; decide
end ScriptureLean.Studies.Numbers.DedicationConsecrationGuidance
