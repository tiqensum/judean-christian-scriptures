import Std
namespace ScriptureLean.Leviticus.PurificationReparation
inductive Actor where | priest | assembly | ruler | individual deriving DecidableEq
inductive Animal where | bull | maleGoat | femaleGoat | ewe | ram deriving DecidableEq
def listedAnimal : Actor → Animal → Bool
 | .priest, .bull | .assembly, .bull | .ruler, .maleGoat
 | .individual, .femaleGoat | .individual, .ewe => true
 | _, _ => false
def eligible (a : Actor) (m : Animal) (sound : Bool) := listedAnimal a m && sound
theorem priest_bull : listedAnimal .priest .bull = true := rfl
theorem assembly_bull : listedAnimal .assembly .bull = true := rfl
theorem ruler_male_goat : listedAnimal .ruler .maleGoat = true := rfl
theorem individual_female_goat : listedAnimal .individual .femaleGoat = true := rfl
theorem individual_ewe : listedAnimal .individual .ewe = true := rfl
theorem roles_not_interchangeable : listedAnimal .ruler .femaleGoat = false ∧ listedAnimal .individual .maleGoat = false := ⟨rfl,rfl⟩
theorem blemish_excluded (a : Actor) (m : Animal) : eligible a m false = false := by simp [eligible]
theorem eligibility_requires_listed (a : Actor) (m : Animal) (s : Bool) (h : eligible a m s = true) : listedAnimal a m = true := by
  cases s <;> simp_all [eligible]
inductive Route where | innerHorns | outerHorns | outerWall | noOfferedBlood deriving DecidableEq
def route : Actor → Route
 | .priest | .assembly => .innerHorns
 | .ruler | .individual => .outerHorns
def veilSprinkles : Actor → Nat
 | .priest | .assembly => 7
 | _ => 0
theorem priest_inner : route .priest = .innerHorns := rfl
theorem assembly_inner : route .assembly = .innerHorns := rfl
theorem ruler_outer : route .ruler = .outerHorns := rfl
theorem individual_outer : route .individual = .outerHorns := rfl
theorem routes_distinct : route .assembly ≠ route .ruler := by decide
theorem inner_seven (a : Actor) (h : route a = .innerHorns) : veilSprinkles a = 7 := by
  cases a <;> simp_all [route,veilSprinkles]
theorem outer_not_inner_sprinkle (a : Actor) (h : route a = .outerHorns) : veilSprinkles a = 0 := by
  cases a <;> simp_all [route,veilSprinkles]
inductive Means where | flock | birds | flour deriving DecidableEq
def choose (affordFlock affordBirds : Bool) : Means :=
 if affordFlock then .flock else if affordBirds then .birds else .flour
theorem flock_if_affordable (b : Bool) : choose true b = .flock := rfl
theorem birds_if_flock_unaffordable : choose false true = .birds := rfl
theorem flour_if_birds_unaffordable : choose false false = .flour := rfl
theorem flour_requires_two_limits (a b : Bool) (h : choose a b = .flour) : a = false ∧ b = false := by
  cases a <;> cases b <;> simp_all [choose]
def offeredBlood : Means → Bool
 | .flour => false
 | _ => true
def explicitAtonement : Means → Bool
 | .flock | .birds | .flour => true
/-- Hebrew 5:6 states atonement but not a separate forgiveness clause; 5:10,13 state both. -/
def explicitForgiveness : Means → Bool
 | .flock => false
 | .birds | .flour => true
theorem birds_own_blood : offeredBlood .birds = true := rfl
theorem flour_no_own_blood : offeredBlood .flour = false := rfl
theorem flour_atonement : explicitAtonement .flour = true := rfl
theorem flour_forgiveness : explicitForgiveness .flour = true := rfl
theorem own_blood_not_universal_for_named_forgiveness :
 ∃ m : Means, offeredBlood m = false ∧ explicitAtonement m = true ∧ explicitForgiveness m = true :=
 ⟨.flour,rfl,rfl,rfl⟩
theorem flock_hebrew_clause_distinct : explicitAtonement .flock = true ∧ explicitForgiveness .flock = false := ⟨rfl,rfl⟩
theorem birds_atonement_forgiveness : explicitAtonement .birds = true ∧ explicitForgiveness .birds = true := ⟨rfl,rfl⟩
def flourPreparation (oil incense : Bool) := !oil && !incense
theorem flour_no_oil_incense : flourPreparation false false = true := rfl
theorem flour_rejects_oil (i : Bool) : flourPreparation true i = false := rfl
theorem flour_rejects_incense (o : Bool) : flourPreparation o true = false := by cases o <;> rfl
theorem flour_requires_both_absent (o i : Bool) (h : flourPreparation o i = true) : o = false ∧ i = false := by
 cases o <;> cases i <;> simp_all [flourPreparation]
inductive BirdAction where | purification | ascending deriving DecidableEq
def birdOrder : List BirdAction := [.purification,.ascending]
theorem birds_purification_first : birdOrder.head? = some .purification := rfl
theorem birds_ascending_second : birdOrder[1]? = some .ascending := rfl
inductive Case where | holyLoss | unknownWrong | neighborLoss deriving DecidableEq
inductive Recipient where | priest | owner deriving DecidableEq
def repayTo : Case → Option Recipient
 | .holyLoss => some .priest
 | .neighborLoss => some .owner
 | .unknownWrong => none
/-- In units of one fifth of the principal unit: exact ratio without integer rounding. -/
def principalFifths (n : Nat) := 5*n
def additionalFifths (n : Nat) := n
def totalFifths (n : Nat) := principalFifths n + additionalFifths n
theorem holy_repayment_priest : repayTo .holyLoss = some .priest := rfl
theorem neighbor_repayment_owner : repayTo .neighborLoss = some .owner := rfl
theorem unknown_repayment_not_stated : repayTo .unknownWrong = none := rfl
theorem recipients_distinct : repayTo .holyLoss ≠ repayTo .neighborLoss := by decide
theorem restitution_ratio (n : Nat) : totalFifths n = 6*n := by simp [totalFifths,principalFifths,additionalFifths,Nat.succ_mul]
theorem restitution_exceeds_principal (n : Nat) (h : n > 0) : totalFifths n > principalFifths n := by
 simp [totalFifths,additionalFifths]; omega
def repaired (c : Case) (returned extra ram : Bool) :=
 ram && (if (repayTo c).isSome then returned && extra else true)
theorem holy_ram_not_enough : repaired .holyLoss false false true = false := rfl
theorem neighbor_ram_not_enough : repaired .neighborLoss false false true = false := rfl
theorem neighbor_principal_not_enough : repaired .neighborLoss true false true = false := rfl
theorem neighbor_complete : repaired .neighborLoss true true true = true := rfl
theorem unknown_ram_listed : repaired .unknownWrong false false true = true := rfl
theorem restitution_not_substitute_for_ram (c : Case) (p e : Bool) : repaired c p e false = false := rfl
def liability (wrong _known : Bool) := wrong
theorem ignorance_not_automatic_exculpation : liability true false = true := rfl
inductive Remainder where | grain | priestGrain | outerPurification | innerPurification deriving DecidableEq
def edible : Remainder → Bool
 | .grain | .outerPurification => true
 | _ => false
theorem ordinary_grain_edible : edible .grain = true := rfl
theorem priest_grain_not_edible : edible .priestGrain = false := rfl
theorem outer_purification_edible : edible .outerPurification = true := rfl
theorem inner_purification_not_edible : edible .innerPurification = false := rfl
theorem priest_and_ordinary_grain_distinct : edible .grain ≠ edible .priestGrain := by decide
theorem inner_outer_consumption_distinct : edible .innerPurification ≠ edible .outerPurification := by decide
inductive Vessel where | clay | bronze deriving DecidableEq
inductive Treatment where | break | scourRinse deriving DecidableEq
def treatment : Vessel → Treatment
 | .clay => .break
 | .bronze => .scourRinse
theorem clay_broken : treatment .clay = .break := rfl
theorem bronze_scoured_rinsed : treatment .bronze = .scourRinse := rfl
theorem vessels_treatment_distinct : treatment .clay ≠ treatment .bronze := by decide
end ScriptureLean.Leviticus.PurificationReparation
