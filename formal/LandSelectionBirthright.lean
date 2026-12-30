import Init
namespace LandSelectionBirthright
-- Finite models and conditional distinctions, not historical premises.
inductive Parcel where | burialField | otherLand deriving DecidableEq
def ownedAfterPurchase (p : Parcel) : Bool := match p with
  | .burialField => true
  | .otherLand => false
theorem burial_purchase_not_entire_land :
    ownedAfterPurchase .burialField = true ∧ ownedAfterPurchase .otherLand = false := by decide
structure LandTrial where
  promised : Bool
  presentTitle : Bool
  permission : Bool
  purchased : Bool
  witnessed : Bool
def sojourner : LandTrial := ⟨true,false,true,false,false⟩
def transfer : LandTrial := ⟨true,true,true,true,true⟩
theorem promise_not_present_title :
    sojourner.promised = true ∧ sojourner.presentTitle = false := by decide
theorem permission_not_purchase :
    sojourner.permission = true ∧ sojourner.purchased = false := by decide
theorem transfer_and_public_witness_compatible :
    transfer.purchased = true ∧ transfer.witnessed = true := by decide
inductive BurialLocation where | machpelah | shechem deriving DecidableEq
theorem distinct_burial_locations :
    BurialLocation.machpelah ≠ BurialLocation.shechem := by decide

def clearByWomanRefusal (womanWilling : Bool) : Bool := !womanWilling
theorem refusal_releases_oath (willing : Bool) (h : willing = false) :
    clearByWomanRefusal willing = true := by simp [clearByWomanRefusal,h]
def returnIsaacAllowed (_willing : Bool) : Bool := false
theorem refusal_does_not_allow_return :
    clearByWomanRefusal false = true ∧ returnIsaacAllowed false = false := by decide
structure ProbeState where
  signObserved : Bool
  kinshipConfirmed : Bool
  familyAssent : Bool
  personalAssent : Bool
  guidanceReported : Bool
def initialProbe : ProbeState := ⟨true,false,false,false,false⟩
def familyOnly : ProbeState := ⟨true,true,true,false,true⟩
def finalProbe : ProbeState := ⟨true,true,true,true,true⟩
theorem observed_sign_not_full_confirmation :
    initialProbe.signObserved = true ∧ initialProbe.kinshipConfirmed = false := by decide
theorem family_assent_not_personal_assent :
    familyOnly.familyAssent = true ∧ familyOnly.personalAssent = false := by decide
theorem guidance_and_personal_assent_compatible :
    finalProbe.guidanceReported = true ∧ finalProbe.personalAssent = true := by decide
theorem role_not_unique_identity :
    ¬ (∀ servantRole namedIdentity : Bool, servantRole = true → namedIdentity = true) := by
  intro h; have q := h true false rfl; cases q
theorem report_not_required_identical_sequence :
    ¬ (∀ reported sameOrder : Bool, reported = true → sameOrder = true) := by
  intro h; have q := h true false rfl; cases q

structure EstateTrial where
  residueToIsaac : Bool
  giftsToOthers : Bool
def estateTrial : EstateTrial := ⟨true,true⟩
theorem residue_and_separate_gifts_compatible :
    estateTrial.residueToIsaac = true ∧ estateTrial.giftsToOthers = true := by decide
structure DeathAccount where
  died : Bool
  gathered : Bool
  burialReported : Bool
  consciousAfter : Bool
def reportA : DeathAccount := ⟨true,true,false,true⟩
def reportB : DeathAccount := ⟨true,true,false,false⟩
theorem gathering_not_same_event_as_burial_report :
    reportA.gathered = true ∧ reportA.burialReported = false := by decide
theorem idiom_underdetermines_postmortem_consciousness :
    reportA.gathered = true ∧ reportB.gathered = true ∧
    reportA.consciousAfter = true ∧ reportB.consciousAfter = false := by decide
def ishmaelPrinces : List Nat := [1,2,3,4,5,6,7,8,9,10,11,12]
theorem twelve_princes_count : ishmaelPrinces.length = 12 := by decide
theorem interval_between_marriage_and_birth : (60 : Nat) - 40 = 20 := by decide
inductive Son where | esau | jacob deriving DecidableEq
structure SuccessionTrial where
  firstborn : Son
  rightHolder : Son
  intendedBlessingRecipient : Son
  oracleBeforeBirth : Bool
def afterSaleBeforeBlessing : SuccessionTrial := ⟨.esau,.jacob,.esau,true⟩
theorem prior_oracle_compatible_with_later_transfer :
    afterSaleBeforeBlessing.oracleBeforeBirth = true ∧ afterSaleBeforeBlessing.rightHolder = .jacob := by decide
theorem birth_order_distinct_from_transferred_right :
    afterSaleBeforeBlessing.firstborn = .esau ∧ afterSaleBeforeBlessing.rightHolder = .jacob := by decide
theorem birthright_transfer_not_automatically_blessing :
    afterSaleBeforeBlessing.rightHolder ≠ afterSaleBeforeBlessing.intendedBlessingRecipient := by decide
theorem exhaustion_not_proof_of_imminent_death :
    ¬ (∀ exhausted imminentDeath : Bool, exhausted = true → imminentDeath = true) := by
  intro h; have q := h true false rfl; cases q
theorem disapproval_of_one_not_approval_of_other :
    ¬ (∀ esauDisapproved jacobEveryActApproved : Bool, esauDisapproved = true → jacobEveryActApproved = true) := by
  intro h; have q := h true false rfl; cases q
theorem national_oracle_not_total_individual_verdict :
    ¬ (∀ nationalOracle individualVerdict : Bool, nationalOracle = true → individualVerdict = true) := by
  intro h; have q := h true false rfl; cases q
end LandSelectionBirthright
