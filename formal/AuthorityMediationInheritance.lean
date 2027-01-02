import ScriptureLean.Studies.Numbers.WitnessIntercessionAccountability
namespace ScriptureLean.Studies.Numbers.AuthorityMediationInheritance
open ScriptureLean.Studies.Numbers.CensusCampLevites

-- Local narrative projections, not an axiomatization of divine choice.
def assemblyHolinessClaim : Bool := true
def priestClaimLicensed (r : Role) : Bool := priesthoodAssigned r
theorem assembly_claim_not_assignment : assemblyHolinessClaim = true ∧ priestClaimLicensed .leviteCustodian = false := by decide
theorem levite_separated_not_priest : leviteServiceAssigned .leviteCustodian = true ∧ priestClaimLicensed .leviteCustodian = false := by decide
theorem aaron_assignment : priestClaimLicensed .aaronite = true := rfl
theorem outsider_assignment_absent : priestClaimLicensed .other = false := rfl
inductive IncenseEpisode where | challengers | aaronMediation deriving DecidableEq, Repr
def incenseOffered : IncenseEpisode → Bool | _ => true
-- Korah is the named Levite representative; this does not classify every challenger.
def episodeRole : IncenseEpisode → Role | .challengers => .leviteCustodian | .aaronMediation => .aaronite
def authorizedIncense (e : IncenseEpisode) := priesthoodAssigned (episodeRole e)
def atonementReported : IncenseEpisode → Bool | .challengers => false | .aaronMediation => true
theorem incense_same_action : incenseOffered .challengers = incenseOffered .aaronMediation := rfl
theorem incense_authority_distinct : authorizedIncense .challengers ≠ authorizedIncense .aaronMediation := by decide
theorem incense_atonement_distinct : atonementReported .challengers ≠ atonementReported .aaronMediation := by decide
theorem no_action_only_authorization (f : Bool → Bool) :
    ¬ (∀ e, f (incenseOffered e) = authorizedIncense e) := by
  intro h
  have a := h .challengers
  have b := h .aaronMediation
  simp [incenseOffered, authorizedIncense, episodeRole, priesthoodAssigned] at a b
  rw [a] at b
  contradiction
def censersHoly : Bool := true
def memorialRestrictsNonAaronSeed : Bool := true
theorem holy_vessel_not_holder_assignment : censersHoly = true ∧ authorizedIncense .challengers = false := by decide
theorem censer_memorial_restricts : censersHoly = true ∧ memorialRestrictsNonAaronSeed = true := by decide
def intercessionQuestionOneMan : Bool := true
def intercessionUniversalAcquittalStated : Bool := false
theorem intercession_scope : intercessionQuestionOneMan = true ∧ intercessionUniversalAcquittalStated = false := by decide
inductive StaffHolder where | aaronOfLevi | otherLeader deriving DecidableEq, Repr
def namedStaffCount : Nat := 12
def aaronNamedAmongStaffs : Bool := true
def staffSproutingReported : StaffHolder → Bool | .aaronOfLevi => true | .otherLeader => false
def staffPreserved : StaffHolder → Bool | .aaronOfLevi => true | .otherLeader => false
theorem twelve_staffs : namedStaffCount = 12 := rfl
theorem aaron_among_staffs : aaronNamedAmongStaffs = true := rfl
theorem aaron_staff_reported : staffSproutingReported .aaronOfLevi = true := rfl
theorem only_aaron_sprout_reported (s : StaffHolder) : staffSproutingReported s = true ↔ s = .aaronOfLevi := by cases s <;> decide
theorem aaron_staff_preserved : staffPreserved .aaronOfLevi = true := rfl
theorem preservation_tracks_report (s : StaffHolder) : staffPreserved s = staffSproutingReported s := by cases s <;> rfl
-- No enumeration of the remaining ancestral households is supplied here.
-- Hebrew 18:1, 23: a charge/burden projection, not identical liability for every office.
def sanctuaryBurden : Role → Bool | .aaronite | .leviteCustodian => true | .other => false
def priesthoodBurden (r : Role) := priesthoodAssigned r
def sacredVesselApproach (r : Role) := priesthoodAssigned r
def altarService (r : Role) := priesthoodAssigned r
theorem sanctuary_burden_aaron : sanctuaryBurden .aaronite = true := rfl
theorem sanctuary_burden_levite : sanctuaryBurden .leviteCustodian = true := rfl
theorem priest_burden_distinct : sanctuaryBurden .leviteCustodian = true ∧ priesthoodBurden .leviteCustodian = false := by decide
theorem levite_not_vessel_approach : leviteServiceAssigned .leviteCustodian = true ∧ sacredVesselApproach .leviteCustodian = false := by decide
theorem levite_not_altar_service : altarService .leviteCustodian = false := rfl
theorem priest_altar_service : altarService .aaronite = true := rfl
inductive Portion where | mostHoly | otherGift deriving DecidableEq, Repr
def namedConsumptionGate : Portion → Bool → Bool → Bool
 | .mostHoly, male, inHolyPlace => male && inHolyPlace
 | .otherGift, clean, _ => clean
theorem most_holy_male : namedConsumptionGate .mostHoly false true = false := rfl
theorem most_holy_place : namedConsumptionGate .mostHoly true false = false := rfl
theorem other_gift_clean : namedConsumptionGate .otherGift true false = true := rfl
theorem other_gift_unclean : namedConsumptionGate .otherGift false true = false := rfl
inductive Firstborn where | human | uncleanAnimal | cattle | sheep | goat deriving DecidableEq, Repr
def redemptionRequired : Firstborn → Bool | .human | .uncleanAnimal => true | _ => false
theorem human_redeemed : redemptionRequired .human = true := rfl
theorem unclean_redeemed : redemptionRequired .uncleanAnimal = true := rfl
theorem cattle_not_redeemed : redemptionRequired .cattle = false := rfl
theorem sheep_not_redeemed : redemptionRequired .sheep = false := rfl
theorem goat_not_redeemed : redemptionRequired .goat = false := rfl
def humanRedemptionGate (months : Nat) := decide (1 ≤ months)
def silverShekels : Nat := 5
def gerahsPerShekel : Nat := 20
theorem redemption_one_month : humanRedemptionGate 1 = true := by decide
theorem redemption_under_month : humanRedemptionGate 0 = false := by decide
theorem redemption_hundred_gerahs : silverShekels * gerahsPerShekel = 100 := rfl
inductive Inheritance where | yhwhPortion | titheService deriving DecidableEq, Repr
def namedInheritance : Role → Option Inheritance
 | .aaronite => some .yhwhPortion | .leviteCustodian => some .titheService | .other => none
def landShareDenied : Role → Bool | .aaronite | .leviteCustodian => true | .other => false
theorem aaron_yhwh_portion : namedInheritance .aaronite = some .yhwhPortion := rfl
theorem levite_tithe_portion : namedInheritance .leviteCustodian = some .titheService := rfl
theorem named_inheritance_distinct : namedInheritance .aaronite ≠ namedInheritance .leviteCustodian := by decide
theorem aaron_land_denied : landShareDenied .aaronite = true := rfl
theorem levite_land_denied : landShareDenied .leviteCustodian = true := rfl
-- Scale by hundreds; no rounding rule supplied by the text.
def whole (n : Nat) := 100*n
def leviteReceipt (n : Nat) := 10*n
def priestShare (n : Nat) := n
def leviteRemainder (n : Nat) := 9*n
theorem levite_tenth (n : Nat) : 10 * leviteReceipt n = whole n := by simp [leviteReceipt, whole, ← Nat.mul_assoc]
theorem priest_tenth_of_tenth (n : Nat) : 10 * priestShare n = leviteReceipt n := rfl
theorem priest_hundredth_of_whole (n : Nat) : 100 * priestShare n = whole n := rfl
theorem levite_balance (n : Nat) : priestShare n + leviteRemainder n = leviteReceipt n := by simp [priestShare, leviteRemainder, leviteReceipt]; omega
theorem tithe_not_entire_receipt : priestShare 1 ≠ leviteReceipt 1 := by decide
end ScriptureLean.Studies.Numbers.AuthorityMediationInheritance
