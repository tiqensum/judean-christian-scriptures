import Std

namespace ScriptureLean.Exodus.PassoverDeliverance

/- Narrative attribution and discourse type are retained separately.
A retrospective divine statement need not denote a distinct new event. -/
inductive Root where | chazaq | kabed
  deriving DecidableEq, Repr
inductive Agent where | yhwh | pharaoh
  deriving DecidableEq, Repr
inductive Mode where | narrated | retrospective | summary
  deriving DecidableEq, Repr
inductive ObjectScope where | pharaohHeart | pharaohHeartServantsAppended | pharaohAndServants
  deriving DecidableEq, Repr
structure Attribution where
  chapter : Nat
  verse : Nat
  root : Root
  subject : Agent
  mode : Mode
  target : ObjectScope
  deriving DecidableEq, Repr

def trace : List Attribution := [
  ⟨9,12,.chazaq,.yhwh,.narrated,.pharaohHeart⟩,
  ⟨9,34,.kabed,.pharaoh,.narrated,.pharaohHeartServantsAppended⟩,
  ⟨10,1,.kabed,.yhwh,.retrospective,.pharaohAndServants⟩,
  ⟨10,20,.chazaq,.yhwh,.narrated,.pharaohHeart⟩,
  ⟨10,27,.chazaq,.yhwh,.narrated,.pharaohHeart⟩,
  ⟨11,10,.chazaq,.yhwh,.summary,.pharaohHeart⟩]
def Attribution.reference (e : Attribution) : Nat × Nat := (e.chapter,e.verse)
def refs (es : List Attribution) := es.map Attribution.reference
def before (a b : Nat × Nat) : Bool :=
  a.1 < b.1 || (a.1 == b.1 && a.2 < b.2)
theorem trace_count : trace.length = 6 := by decide
theorem divine_kabed_attested :
    refs (trace.filter (fun e => e.root == .kabed && e.subject == .yhwh)) = [(10,1)] := by decide
theorem human_kabed_attested :
    refs (trace.filter (fun e => e.root == .kabed && e.subject == .pharaoh)) = [(9,34)] := by decide
theorem narrated_divine_refs :
    refs (trace.filter (fun e => e.subject == .yhwh && e.mode == .narrated)) = [(9,12),(10,20),(10,27)] := by decide
theorem retrospective_not_new_narration :
    refs (trace.filter (fun e => e.mode == .retrospective)) = [(10,1)] := by decide
theorem summary_not_new_narration :
    refs (trace.filter (fun e => e.mode == .summary)) = [(11,10)] := by decide
theorem servants_appended_distinct_from_explicit_heart_object :
    (trace.filter (fun e => e.chapter == 9 && e.verse == 34)).all
      (fun e => e.target == .pharaohHeartServantsAppended) = true ∧
    ObjectScope.pharaohHeartServantsAppended ≠ .pharaohAndServants := by decide
theorem servants_explicit_in_retrospective :
    (trace.filter (fun e => e.mode == .retrospective)).all
      (fun e => e.target == .pharaohAndServants) = true := by decide
theorem servants_protest_after_retrospective : before (10,1) (10,7) = true := by decide
theorem confession_relief_refusal_order :
    before (10,16) (10,19) && before (10,19) (10,20) = true := by decide

/- Release demands and successive offers; no inference about hidden motive. -/
structure Release where
  men : Bool
  children : Bool
  livestock : Bool
  deriving DecidableEq, Repr
def fullRelease : Release := ⟨true,true,true⟩
/- Boolean fields indicate categories explicitly granted, not hidden intent. -/
def firstOffer : Release := ⟨true,false,false⟩
def secondOffer : Release := ⟨true,true,false⟩
def finalGrant : Release := ⟨true,true,true⟩
def satisfies (offer : Release) : Bool := offer == fullRelease
theorem men_only_insufficient : satisfies firstOffer = false := by decide
theorem children_without_herds_insufficient : satisfies secondOffer = false := by decide
theorem final_grant_satisfies : satisfies finalGrant = true := by decide
theorem second_offer_expands_people_not_livestock :
    firstOffer.children = false ∧ secondOffer.children = true ∧
      firstOffer.livestock = false ∧ secondOffer.livestock = false := by decide

/- Bounded Passover protection implication; no converse asserted. -/
structure House where
  bloodVisible : Bool
  indoors : Bool
  struck : Bool
  deriving DecidableEq, Repr
def conforms (h : House) : Prop :=
  h.bloodVisible = true → h.indoors = true → h.struck = false
theorem marked_indoors_protected (h : House) (hc : conforms h)
    (hb : h.bloodVisible = true) (hi : h.indoors = true) : h.struck = false :=
  hc hb hi
theorem absent_sign_does_not_identify_outcome :
    ∃ a b : House, conforms a ∧ conforms b ∧ a.bloodVisible = false ∧
      b.bloodVisible = false ∧ a.indoors = true ∧ b.indoors = true ∧ a.struck ≠ b.struck := by
  refine ⟨⟨false,true,false⟩,⟨false,true,true⟩,?_,?_,rfl,rfl,rfl,rfl,by decide⟩ <;>
    simp [conforms]
structure ProtectionReport where
  permissionWithheld : Bool
  entrantStruck : Bool
  deriving DecidableEq, Repr
def report : ProtectionReport := ⟨true,false⟩
theorem permission_and_entry_distinct :
    report.permissionWithheld = true ∧ report.entrantStruck = false := by decide

/- Admission to the meal only. Other requirements are held fixed.
Distinct textual categories are not reduced to national ancestry. -/
inductive Category where | native | purchasedServant | residentSojourner | foreigner | temporaryResident | hired
  deriving DecidableEq, Repr
structure Participant where
  category : Category
  uncircumcised : Bool
  allMaleHouseholdCircumcised : Bool
  deriving DecidableEq, Repr
def eligible (p : Participant) : Bool :=
  !p.uncircumcised && (match p.category with
  | .native => true
  | .purchasedServant => true
  | .residentSojourner => p.allMaleHouseholdCircumcised
  | _ => false)
theorem uncircumcised_excluded (p : Participant) (h : p.uncircumcised = true) :
    eligible p = false := by simp [eligible,h]
theorem purchased_circumcised_admitted :
    eligible ⟨.purchasedServant,false,false⟩ = true := by decide
theorem sojourner_household_condition :
    eligible ⟨.residentSojourner,false,false⟩ = false ∧
      eligible ⟨.residentSojourner,false,true⟩ = true := by decide
theorem native_and_qualified_sojourner_same_access :
    eligible ⟨.native,false,true⟩ = eligible ⟨.residentSojourner,false,true⟩ := by decide
theorem admitted_non_native_exists :
    ∃ p : Participant, p.category ≠ .native ∧ eligible p = true :=
  ⟨⟨.residentSojourner,false,true⟩,by decide,by decide⟩
theorem circumcision_alone_not_universal_admission :
    eligible ⟨.foreigner,false,true⟩ = false ∧
    eligible ⟨.temporaryResident,false,true⟩ = false ∧
    eligible ⟨.hired,false,true⟩ = false := by decide

inductive ResidenceScope where | egypt | egyptAndCanaan
  deriving DecidableEq, Repr
/- Scope is the place-name wording of the witness, not a resolved historical interval. -/
structure DurationWitness where
  years : Nat
  scope : ResidenceScope
  deriving DecidableEq, Repr
def hebrewDuration : DurationWitness := ⟨430,.egypt⟩
def sweteDuration : DurationWitness := ⟨435,.egyptAndCanaan⟩
theorem duration_numbers_differ : hebrewDuration.years ≠ sweteDuration.years := by decide
theorem duration_difference_five : sweteDuration.years - hebrewDuration.years = 5 := by decide
theorem duration_domains_differ : hebrewDuration.scope ≠ sweteDuration.scope := by decide
theorem same_number_cannot_identify_scope :
    ∃ a b : DurationWitness, a.years = b.years ∧ a.scope ≠ b.scope :=
  ⟨⟨430,.egypt⟩,⟨430,.egyptAndCanaan⟩,rfl,by decide⟩

end ScriptureLean.Exodus.PassoverDeliverance
