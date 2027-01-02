import ScriptureLean.Studies.Numbers.AccountabilityInheritanceJourney
namespace ScriptureLean.Studies.Numbers.BoundariesRefugeInheritance

inductive Edition where | hebrew | swete deriving DecidableEq, Repr
inductive Direction where | south | west | north | east deriving DecidableEq, Repr
def boundaries : List Direction := [.south, .west, .north, .east]
def westHalfUnits : Nat := 19
def eastHalfUnits : Nat := 5
def representatives : List String := ["Judah","Simeon","Benjamin","Dan","Manasseh","Ephraim","Zebulun","Issachar","Asher","Naphtali"]
def eastGroups : List String := ["Reuben","Gad","half Manasseh"]
def overallOfficials : List String := ["Eleazar","Joshua"]
def wallToOutward : Edition → Nat | .hebrew => 1000 | .swete => 2000
def sideMeasure (_ : Edition) (_ : Direction) : Nat := 2000
def refugeCities : Nat := 6
def otherCities : Nat := 42
def leviteCities : Nat := 48
def eastRefuge : Nat := 3
def westRefuge : Nat := 3
inductive Resident where | israel | sojourner | resident deriving DecidableEq, Repr
def refugeNamed (_ : Resident) : Bool := true
inductive Case where | deliberate | inadvertent | unspecified deriving DecidableEq, Repr
inductive Judgment where | namedDeliberate | namedInadvertent | unresolved deriving DecidableEq, Repr
def classification : Case → Judgment | .deliberate => .namedDeliberate | .inadvertent => .namedInadvertent | .unspecified => .unresolved
def pendingProtection (judgmentHeld : Bool) : Bool := !judgmentHeld
def congregationAdjudicates : Bool := true
def returnNamed (highPriestDead : Bool) : Bool := highPriestDead
def oneWitnessSufficient : Bool := false
def minimumWitnessCondition (n : Nat) : Bool := 2 ≤ n
def decisiveSufficiency (_ : Nat) : Option Bool := none
inductive Ransom where | guiltyDeath | earlyReturn deriving DecidableEq, Repr
def ransomAllowed (_ : Ransom) : Bool := false
def ransomNounNamed : Bool := true
def atonementVerbNamed : Bool := true
def landPollutionNamed : Bool := true
def landDwellingNamed : Bool := true
def daughtersHebrew : List String := ["Mahlah","Tirzah","Hoglah","Milcah","Noah"]
def daughtersSwete : List String := ["Tirzah","Hoglah","Milcah","Noah","Mahlah"]
def daughtersEarlier : List String := ["Mahlah","Noah","Hoglah","Milcah","Tirzah"]
def withinClan (chosen sameClan : Bool) : Bool := chosen && sameClan
def inheritanceRetained : Bool := true
def petitionApproved : Bool := true
def tribalTransferAllowed : Bool := false
def daughterScope (inherits : Bool) : Option Bool := if inherits then some true else none
def jubileeConcernNamed : Bool := true

theorem four_boundary_directions : boundaries.length = 4 := by decide
theorem distinct_boundary_directions : boundaries.Nodup := by decide
theorem west_nine_and_half : westHalfUnits = 19 := by decide
theorem east_two_and_half : eastHalfUnits = 5 := by decide
theorem total_twelve_tribal_units : westHalfUnits + eastHalfUnits = 24 := by decide
theorem three_east_groups : eastGroups.length = 3 := by decide
theorem ten_assigning_representatives : representatives.length = 10 := by decide
theorem distinct_representative_groups : representatives.Nodup := by decide
theorem two_overall_officials : overallOfficials.length = 2 := by decide
theorem priest_named : "Eleazar" ∈ overallOfficials := by decide
theorem joshua_named : "Joshua" ∈ overallOfficials := by decide
theorem pasture_hebrew_thousand : wallToOutward .hebrew = 1000 := by decide
theorem pasture_swete_two_thousand : wallToOutward .swete = 2000 := by decide
theorem pasture_discrepancy_retained : wallToOutward .hebrew ≠ wallToOutward .swete := by decide
theorem side_measures_shared (d : Direction) : sideMeasure .hebrew d = sideMeasure .swete d := by rfl
theorem side_measures_two_thousand (e : Edition) (d : Direction) : sideMeasure e d = 2000 := by rfl
theorem refuge_plus_other : refugeCities + otherCities = leviteCities := by decide
theorem levite_city_total : leviteCities = 48 := by decide
theorem refuge_partition : eastRefuge + westRefuge = refugeCities := by decide
theorem refuge_equal_counts : eastRefuge = westRefuge := by decide
theorem israel_refuge : refugeNamed .israel = true := by decide
theorem sojourner_refuge : refugeNamed .sojourner = true := by decide
theorem resident_refuge : refugeNamed .resident = true := by decide
theorem deliberate_case_named : classification .deliberate = .namedDeliberate := by decide
theorem inadvertent_case_named : classification .inadvertent = .namedInadvertent := by decide
theorem unspecified_case_unresolved : classification .unspecified = .unresolved := by decide
theorem case_classes_distinct : classification .deliberate ≠ classification .inadvertent := by decide
theorem protection_before_judgment : pendingProtection false = true := by decide
theorem congregation_judges : congregationAdjudicates = true := by decide
theorem before_priest_death_no_return : returnNamed false = false := by decide
theorem after_priest_death_return : returnNamed true = true := by decide
theorem lone_witness_insufficient : oneWitnessSufficient = false := by decide
theorem one_fails_minimum : minimumWitnessCondition 1 = false := by decide
theorem two_meets_minimum : minimumWitnessCondition 2 = true := by decide
theorem two_not_automatic_verdict : decisiveSufficiency 2 = none := by decide
theorem guilty_ransom_barred : ransomAllowed .guiltyDeath = false := by decide
theorem early_return_ransom_barred : ransomAllowed .earlyReturn = false := by decide
theorem ransom_and_atonement_lexemes : ransomNounNamed = true ∧ atonementVerbNamed = true := by decide
theorem pollution_and_dwelling : landPollutionNamed = true ∧ landDwellingNamed = true := by decide
theorem daughters_count : daughtersHebrew.length = 5 ∧ daughtersSwete.length = 5 := by decide
theorem daughters_order_distinct : daughtersHebrew ≠ daughtersSwete ∧ daughtersHebrew ≠ daughtersEarlier := by decide
theorem daughters_same_members : daughtersHebrew.all (fun n => daughtersSwete.contains n && daughtersEarlier.contains n) = true := by decide
theorem petition_affirmed : petitionApproved = true := by decide
theorem choice_inside_clan : withinClan true true = true := by decide
theorem choice_outside_clan : withinClan true false = false := by decide
theorem inheritance_scope_named : daughterScope true = some true := by decide
theorem noninheritor_unspecified : daughterScope false = none := by decide
theorem tribal_transfer_barred : tribalTransferAllowed = false := by decide
theorem jubilee_concern : jubileeConcernNamed = true := by decide
theorem inheritance_retained_report : inheritanceRetained = true := by decide

end ScriptureLean.Studies.Numbers.BoundariesRefugeInheritance
