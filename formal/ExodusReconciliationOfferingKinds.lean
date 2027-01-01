import Std
namespace ScriptureLean.Leviticus.ExodusReconciliationOfferingKinds
/-- Scoped models for source-distinct offering kinds and the Exodus–Leviticus transition. -/
inductive Kind where | ascending | grain | wellBeing deriving DecidableEq
inductive Material where | herd | flock | bird | grain deriving DecidableEq
inductive Sex where | male | female deriving DecidableEq
def eligibleMaterial : Kind → Material → Bool
 | .ascending, .herd | .ascending, .flock | .ascending, .bird => true
 | .grain, .grain => true
 | .wellBeing, .herd | .wellBeing, .flock => true
 | _, _ => false
/-- Sex rule for herd/flock only; no sex rule invented for birds or grain. -/
def quadrupedSex : Kind → Sex → Bool
 | .ascending, .male => true
 | .wellBeing, _ => true
 | _, _ => false
def quadEligible (k : Kind) (m : Material) (s : Sex) (unblemished : Bool) :=
 (m == .herd || m == .flock) && eligibleMaterial k m && quadrupedSex k s && unblemished
theorem ascending_herd : eligibleMaterial .ascending .herd = true := rfl
theorem ascending_flock : eligibleMaterial .ascending .flock = true := rfl
theorem ascending_bird : eligibleMaterial .ascending .bird = true := rfl
theorem grain_not_animal : eligibleMaterial .grain .herd = false := rfl
theorem grain_eligible : eligibleMaterial .grain .grain = true := rfl
theorem well_being_herd : eligibleMaterial .wellBeing .herd = true := rfl
theorem well_being_flock : eligibleMaterial .wellBeing .flock = true := rfl
theorem well_being_bird_not_listed : eligibleMaterial .wellBeing .bird = false := rfl
theorem grain_not_ascending : eligibleMaterial .ascending .grain = false := rfl
theorem male_ascending_eligible : quadEligible .ascending .herd .male true = true := rfl
theorem female_ascending_rejected : quadEligible .ascending .herd .female true = false := rfl
theorem female_well_being_eligible : quadEligible .wellBeing .herd .female true = true := rfl
theorem male_well_being_eligible : quadEligible .wellBeing .flock .male true = true := rfl
theorem blemished_not_eligible (k : Kind) (m : Material) (s : Sex) :
    quadEligible k m s false = false := by simp [quadEligible]
theorem eligibility_requires_unblemished (k : Kind) (m : Material) (s : Sex) (b : Bool)
    (h : quadEligible k m s b = true) : b = true := by
  cases b <;> simp_all [quadEligible]
theorem not_all_kinds_same_material : eligibleMaterial .ascending ≠ eligibleMaterial .grain := by
  intro h
  have q := congrFun h Material.bird
  simp [eligibleMaterial] at q
inductive Blood where | aroundAltar | altarWall | notSpecified deriving DecidableEq
def bloodRoute : Kind → Material → Blood
 | .ascending, .herd | .ascending, .flock | .wellBeing, .herd | .wellBeing, .flock => .aroundAltar
 | .ascending, .bird => .altarWall
 | _, _ => .notSpecified
theorem herd_blood_around : bloodRoute .ascending .herd = .aroundAltar := rfl
theorem flock_blood_around : bloodRoute .ascending .flock = .aroundAltar := rfl
theorem bird_blood_wall : bloodRoute .ascending .bird = .altarWall := rfl
theorem grain_blood_not_specified : bloodRoute .grain .grain = .notSpecified := rfl
theorem bird_route_distinct : bloodRoute .ascending .bird ≠ bloodRoute .ascending .herd := by decide
/-- This models the listed acceptable grain preparations, with altar restriction on leaven and honey. -/
structure Grain where
 salt : Bool
 leaven : Bool
 honey : Bool
 deriving DecidableEq
def grainAltarEligible (g : Grain) := g.salt && !g.leaven && !g.honey
theorem salted_unleavened_without_honey : grainAltarEligible ⟨true,false,false⟩ = true := rfl
theorem grain_without_salt_rejected (l h : Bool) : grainAltarEligible ⟨false,l,h⟩ = false := rfl
theorem grain_leaven_rejected (s h : Bool) : grainAltarEligible ⟨s,true,h⟩ = false := by simp [grainAltarEligible]
theorem grain_honey_rejected (s l : Bool) : grainAltarEligible ⟨s,l,true⟩ = false := by simp [grainAltarEligible]
theorem altar_eligibility_requires_salt (g : Grain) (h : grainAltarEligible g = true) : g.salt = true := by
  cases g with | mk s l hny => cases s <;> cases l <;> cases hny <;> simp_all [grainAltarEligible]
/-- Lev 2:11–12 explicitly distinguishes bringing first produce from ascending it as sweet aroma. -/
structure FirstProduce where
 bring : Bool
 altarAroma : Bool
 deriving DecidableEq
def firstProduceException : FirstProduce := ⟨true,false⟩
theorem first_produce_brought : firstProduceException.bring = true := rfl
theorem first_produce_not_altar_aroma : firstProduceException.altarAroma = false := rfl
theorem bringing_not_sufficient_for_altar_aroma :
    ∃ p : FirstProduce, p.bring = true ∧ p.altarAroma = false := ⟨firstProduceException,rfl,rfl⟩
inductive Allocation where | allPrepared | memorialPortion | specifiedFat deriving DecidableEq
def altarAllocation : Kind → Allocation
 | .ascending => .allPrepared | .grain => .memorialPortion | .wellBeing => .specifiedFat
theorem ascending_all_prepared : altarAllocation .ascending = .allPrepared := rfl
theorem grain_memorial_portion : altarAllocation .grain = .memorialPortion := rfl
theorem well_being_specified_fat : altarAllocation .wellBeing = .specifiedFat := rfl
theorem all_and_memorial_distinct : altarAllocation .ascending ≠ altarAllocation .grain := by decide
theorem memorial_and_fat_distinct : altarAllocation .grain ≠ altarAllocation .wellBeing := by decide
def grainRemainderForPriests : Bool := true
theorem grain_remainder_for_aaron_sons : grainRemainderForPriests = true := rfl
inductive BodyPart where | coveringFat | kidneyFat | liverAppendage | tail | blood deriving DecidableEq
def assignedFat (m : Material) (lamb : Bool) (p : BodyPart) : Bool :=
 match p with
 | .coveringFat | .kidneyFat | .liverAppendage => m == .herd || m == .flock
 | .tail => m == .flock && lamb
 | .blood => false
theorem lamb_tail_named : assignedFat .flock true .tail = true := rfl
theorem goat_tail_not_named : assignedFat .flock false .tail = false := rfl
theorem herd_tail_not_named : assignedFat .herd false .tail = false := rfl
theorem blood_not_fat_allocation (m : Material) (b : Bool) : assignedFat m b .blood = false := rfl
/-- Retain the action distinction across Exodus 40:35 and Leviticus 1:1. -/
structure Presence where
 entryPossible : Bool
 speechFromTent : Bool
 deriving DecidableEq
def transitionModel : Presence := ⟨false,true⟩
theorem calling_compatible_with_entry_denial :
    ∃ p : Presence, p.entryPossible = false ∧ p.speechFromTent = true := ⟨transitionModel,rfl,rfl⟩
/-- Explicit acceptance/atonement statement for Lev 1:4; grain acceptance is not a universal blood claim. -/
structure NamedClaims where
 acceptable : Bool
 atonementExplicit : Bool
 bloodExplicit : Bool
 deriving DecidableEq
def lev1v4 : NamedClaims := ⟨true,true,false⟩
def lev2v2 : NamedClaims := ⟨true,false,false⟩
theorem named_atonement_ascending : lev1v4.atonementExplicit = true := rfl
theorem grain_pleasing_aroma_without_named_blood : lev2v2.acceptable = true ∧ lev2v2.bloodExplicit = false := ⟨rfl,rfl⟩
theorem aroma_not_sufficient_for_explicit_atonement :
    ∃ c : NamedClaims, c.acceptable = true ∧ c.atonementExplicit = false := ⟨lev2v2,rfl,rfl⟩
end ScriptureLean.Leviticus.ExodusReconciliationOfferingKinds
