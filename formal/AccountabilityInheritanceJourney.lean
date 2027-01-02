import ScriptureLean.Studies.Numbers.AppointedOfferingsVows
namespace ScriptureLean.Studies.Numbers.AccountabilityInheritanceJourney
-- Numerical witness projections only. These do not authorize the narrated conduct.
inductive Witness where | hebrew | swete deriving DecidableEq, Repr
inductive InventoryClass where | sheep | cattle | donkeys | persons deriving DecidableEq, Repr
def inventoryTotal : InventoryClass → Nat
 | .sheep => 675000 | .cattle => 72000 | .donkeys => 61000 | .persons => 32000
def partyHalf (w : Witness) : InventoryClass → Nat
 | .sheep => if w = .hebrew then 337500 else 335500
 | .cattle => 36000 | .donkeys => 30500 | .persons => 16000
def congregationHalf : InventoryClass → Nat
 | .sheep => 337500 | .cattle => 36000 | .donkeys => 30500 | .persons => 16000
def reportedPriestShare : InventoryClass → Nat
 | .sheep => 675 | .cattle => 72 | .donkeys => 61 | .persons => 32
def modeledPriestShare (w : Witness) (c : InventoryClass) := partyHalf w c / 500
def modeledLeviteShare (c : InventoryClass) := congregationHalf c / 50
theorem hebrew_halves_equal (c : InventoryClass) : partyHalf .hebrew c = congregationHalf c := by cases c <;> rfl
theorem hebrew_halves_reconcile (c : InventoryClass) : partyHalf .hebrew c + congregationHalf c = inventoryTotal c := by cases c <;> decide
theorem swete_sheep_half_divergent : partyHalf .swete .sheep ≠ congregationHalf .sheep := by decide
theorem swete_sheep_partition_shortfall : inventoryTotal .sheep - (partyHalf .swete .sheep + congregationHalf .sheep) = 2000 := by decide
theorem swete_cattle_partition : partyHalf .swete .cattle + congregationHalf .cattle = inventoryTotal .cattle := by decide
theorem swete_donkey_partition : partyHalf .swete .donkeys + congregationHalf .donkeys = inventoryTotal .donkeys := by decide
theorem swete_person_partition : partyHalf .swete .persons + congregationHalf .persons = inventoryTotal .persons := by decide
theorem hebrew_priest_share_matches (c : InventoryClass) : modeledPriestShare .hebrew c = reportedPriestShare c := by cases c <;> decide
theorem swete_sheep_levy_predicted : modeledPriestShare .swete .sheep = 671 := by decide
theorem swete_sheep_levy_mismatch : modeledPriestShare .swete .sheep ≠ reportedPriestShare .sheep := by decide
theorem swete_sheep_levy_delta : reportedPriestShare .sheep - modeledPriestShare .swete .sheep = 4 := by decide
theorem rates_distinct : (500 : Nat) ≠ 50 := by decide
theorem levite_sheep_derived : modeledLeviteShare .sheep = 6750 := by decide
theorem levite_cattle_derived : modeledLeviteShare .cattle = 720 := by decide
theorem levite_donkeys_derived : modeledLeviteShare .donkeys = 610 := by decide
theorem levite_persons_derived : modeledLeviteShare .persons = 320 := by decide
-- Identity and recipient are textual role reports rather than interpersonal valuation.
inductive Recipient where | eleazar | levites deriving DecidableEq, Repr
def namedRecipient (communityHalf : Bool) : Recipient := if communityHalf then .levites else .eleazar
theorem party_recipient : namedRecipient false = .eleazar := rfl
theorem congregation_recipient : namedRecipient true = .levites := rfl
def goldShekels := 16750
theorem gold_reported_quantity : goldShekels = 16750 := rfl
-- Passage-specific purification gates, distinct from other statutes and modern safety practice.
def outsideCampDays := 7
def purificationDays : List Nat := [3,7]
def entryAfterReportedSteps (day3 day7 washed : Bool) := day3 && day7 && washed
theorem outside_camp_seven : outsideCampDays = 7 := rfl
theorem purification_two_days : purificationDays = [3,7] := rfl
theorem entry_complete : entryAfterReportedSteps true true true = true := rfl
theorem entry_requires_third (s w : Bool) : entryAfterReportedSteps false s w = false := rfl
theorem entry_requires_seventh (t w : Bool) : entryAfterReportedSteps t false w = false := by cases t <;> rfl
theorem entry_requires_washing (t s : Bool) : entryAfterReportedSteps t s false = false := by cases t <;> cases s <;> rfl
def materialRite (fireTolerant : Bool) : List String := if fireTolerant then ["fire","purification water"] else ["water"]
theorem fire_tolerant_two_steps : materialRite true = ["fire","purification water"] := rfl
theorem other_material_water : materialRite false = ["water"] := rfl
def balaamNamedPeorIn25 := false
def balaamNamedPeorIn31 := true
theorem later_explicit_link : balaamNamedPeorIn25 = false ∧ balaamNamedPeorIn31 = true := by decide
-- Conditional grant does not collapse unmet conditions to a denial unless the antecedent is known.
inductive Outcome where | gilead | canaan | unresolved deriving DecidableEq, Repr
def grant (crossed subdued : Bool) : Outcome :=
 if crossed then (if subdued then .gilead else .unresolved) else .canaan
theorem grant_both : grant true true = .gilead := rfl
theorem grant_no_cross (s : Bool) : grant false s = .canaan := rfl
theorem grant_cross_unfinished : grant true false = .unresolved := rfl
theorem grant_requires_both (c s : Bool) : grant c s = .gilead → c = true ∧ s = true := by cases c <;> cases s <;> decide
theorem grant_fallback_irrelevant_subduing : grant false false = grant false true := rfl
def promisedNoReturnUntilInheritance (allReceived : Bool) := allReceived
theorem return_not_before_inheritance : promisedNoReturnUntilInheritance false = false := rfl
theorem inheritance_condition_met : promisedNoReturnUntilInheritance true = true := rfl
def speechObligationReported := true
theorem speech_obligation_repeated : speechObligationReported = true := rfl
def eastGrantRecipients : List String := ["Gad","Reuben","half Manasseh"]
theorem east_grant_three_named_groups : eastGrantRecipients.length = 3 := rfl
-- Native textual station records, not a claimed geolocation or reconstructed path.
def journeyRows : List Nat := (List.range 33).map (· + 5) ++ (List.range 8).map (· + 41)
def hebrewEdgeCount : Nat := journeyRows.length
def sweteEdgeCount : Nat := hebrewEdgeCount + 1
theorem journey_row_count : journeyRows.length = 41 := by decide
theorem journey_hebrew_positions : hebrewEdgeCount + 1 = 42 := by decide
theorem journey_swete_positions : sweteEdgeCount + 1 = 43 := by decide
theorem journey_swete_extra : sweteEdgeCount = hebrewEdgeCount + 1 := rfl
theorem journey_aaron_not_edge : 38 ∉ journeyRows ∧ 39 ∉ journeyRows ∧ 40 ∉ journeyRows := by decide
def departureDate : Nat × Nat := (1,15)
def aaronDate : Nat × Nat × Nat := (40,5,1)
def aaronAge := 123
theorem departure_day_after_passover : departureDate.2 = 14+1 := rfl
theorem aaron_year_month_day : aaronDate = (40,5,1) := rfl
theorem aaron_reported_age : aaronAge = 123 := rfl
def lotNamed := true
def relativeSizeNamed := true
theorem allocation_both_constraints : lotNamed = true ∧ relativeSizeNamed = true := by decide
end ScriptureLean.Studies.Numbers.AccountabilityInheritanceJourney
