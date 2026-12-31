import Init
namespace ScriptureLean.Studies.Genesis.TamarIntegrityInterpretation

def Identifies {W O A : Type} (obs : W → O) (claim : W → A) : Prop :=
  ∀ a b, obs a = obs b → claim a = claim b

theorem nonidentification {W O A : Type} {obs : W → O} {claim : W → A}
    (a b : W) (same : obs a = obs b) (different : claim a ≠ claim b) :
    ¬ Identifies obs claim := fun h => different (h a b same)

theorem repeated_observation_cannot_repair_nonidentification
    {W O A : Type} (obs : W → O) (claim : W → A)
    (h : ¬ Identifies obs claim) :
    ¬ Identifies (fun w => (obs w, obs w)) claim := by
  intro hi
  apply h
  intro a b e
  exact hi a b (congrArg (fun x => (x,x)) e)

structure Duty where
  promised : Bool
  conditionMet : Bool
  delivered : Bool
def withheld : Duty := ⟨true,true,false⟩
theorem promise_and_condition_not_delivery :
    withheld.promised = true ∧ withheld.conditionMet = true ∧ withheld.delivered = false :=
  ⟨rfl,rfl,rfl⟩
structure SeedDuty where
  acted : Bool
  intendedBrotherSeed : Bool
  providedBrotherSeed : Bool
def onanModel : SeedDuty := ⟨true,false,false⟩
theorem outward_action_not_fulfillment_of_duty :
    onanModel.acted = true ∧ onanModel.intendedBrotherSeed = false ∧
    onanModel.providedBrotherSeed = false := ⟨rfl,rfl,rfl⟩

inductive Identity where | tamar | other deriving DecidableEq
structure Encounter where
  faceCovered : Bool
  identity : Identity
  occupationEstablished : Bool
def veiledA : Encounter := ⟨true,.tamar,false⟩
def veiledB : Encounter := ⟨true,.other,true⟩
theorem covered_face_not_identification_of_person :
    ¬ Identifies Encounter.faceCovered Encounter.identity :=
  nonidentification veiledA veiledB rfl (by decide)
theorem covered_face_not_identification_of_occupation :
    ¬ Identifies Encounter.faceCovered Encounter.occupationEstablished :=
  nonidentification veiledA veiledB rfl (by decide)

inductive Owner where | judah | other deriving DecidableEq
structure Pledge where
  recognizedObjects : Bool
  transferKnown : Bool
  owner : Owner
  eventEstablished : Bool
def pledgedA : Pledge := ⟨true,true,.judah,true⟩
def pledgedB : Pledge := ⟨true,false,.judah,false⟩
theorem ownership_alone_not_identification_of_event :
    ¬ Identifies Pledge.owner Pledge.eventEstablished :=
  nonidentification pledgedA pledgedB rfl (by decide)
theorem provenance_and_recognition_distinct :
    pledgedA.recognizedObjects = pledgedB.recognizedObjects ∧
    pledgedA.transferKnown ≠ pledgedB.transferKnown := ⟨rfl,by decide⟩
theorem identification_with_explicit_provenance_rule
    (w : Pledge) (h : w.recognizedObjects = true) (t : w.transferKnown = true)
    (rule : w.recognizedObjects = true → w.transferKnown = true →
      w.eventEstablished = true) : w.eventEstablished = true :=
  rule h t

structure Judgment where
  accusationAccepted : Bool
  omittedDutyRevealed : Bool
  corrected : Bool
def firstJudgment : Judgment := ⟨true,false,false⟩
def revisedJudgment : Judgment := ⟨false,true,true⟩
theorem new_evidence_compatible_with_judgment_revision :
    firstJudgment.accusationAccepted = true ∧ revisedJudgment.omittedDutyRevealed = true ∧
    revisedJudgment.corrected = true := ⟨rfl,rfl,rfl⟩
structure MoralRank where
  tamarRank : Nat
  judahRank : Nat
  absoluteStandard : Nat
def relative : MoralRank := ⟨1,0,2⟩
theorem comparative_righteousness_not_absolute_perfection :
    relative.tamarRank > relative.judahRank ∧ relative.tamarRank < relative.absoluteStandard :=
  by decide

inductive Twin where | perez | zerah deriving DecidableEq
def handFirst : Twin := .zerah
def completedBirthFirst : Twin := .perez
theorem first_hand_not_first_completed_birth :
    handFirst ≠ completedBirthFirst := by decide

inductive Action where | manageGoods | violateBoundary deriving DecidableEq
def permitted : Action → Bool
  | .manageGoods => true
  | .violateBoundary => false
theorem entrusted_goods_authority_has_explicit_boundary :
    permitted .manageGoods = true ∧ permitted .violateBoundary = false := ⟨rfl,rfl⟩
theorem delegated_authority_not_universal_permission :
    ¬ ∀ a, permitted a = true := by
  intro h
  have h' := h Action.violateBoundary
  contradiction

structure Conduct where
  solicited : Bool
  refused : Bool
  actedWrongfully : Bool
def refusal : Conduct := ⟨true,true,false⟩
theorem solicitation_compatible_with_refusal :
    refusal.solicited = true ∧ refusal.refused = true ∧ refusal.actedWrongfully = false :=
  ⟨rfl,rfl,rfl⟩

structure Garment where
  genuine : Bool
  possessedByAccuser : Bool
  departed : Bool
  accusedInitiated : Bool
deriving DecidableEq
def visible (w : Garment) : Bool × Bool × Bool :=
  (w.genuine,w.possessedByAccuser,w.departed)
def actual : Garment := ⟨true,true,true,false⟩
def alleged : Garment := ⟨true,true,true,true⟩
theorem genuine_garment_not_identification_of_initiator :
    ¬ Identifies visible Garment.accusedInitiated :=
  nonidentification actual alleged rfl (by decide)
theorem repeated_accuser_report_not_independent_discrimination :
    ¬ Identifies (fun w => (visible w, visible w)) Garment.accusedInitiated :=
  repeated_observation_cannot_repair_nonidentification visible Garment.accusedInitiated
    genuine_garment_not_identification_of_initiator

structure Custody where
  confined : Bool
  guiltyOfCharge : Bool
  divineFavor : Bool
  successful : Bool
def josephCustody : Custody := ⟨true,false,true,true⟩
def otherCustody : Custody := ⟨true,true,false,false⟩
theorem confinement_not_identification_of_guilt :
    ¬ Identifies Custody.confined Custody.guiltyOfCharge :=
  nonidentification josephCustody otherCustody rfl (by decide)
theorem favor_and_success_compatible_with_confinement :
    josephCustody.divineFavor = true ∧ josephCustody.successful = true ∧
    josephCustody.confined = true := ⟨rfl,rfl,rfl⟩

inductive Outcome where | restored | condemned deriving DecidableEq
inductive Subject where | cupbearer | baker deriving DecidableEq
structure Prediction where
  subject : Subject
  days : Nat
  outcome : Outcome
deriving DecidableEq
def cupPrediction : Prediction := ⟨.cupbearer,3,.restored⟩
def bakerPrediction : Prediction := ⟨.baker,3,.condemned⟩
def cupEvent : Prediction := ⟨.cupbearer,3,.restored⟩
def bakerEvent : Prediction := ⟨.baker,3,.condemned⟩
def meets (p e : Prediction) : Prop := p = e
theorem same_symbol_count_does_not_identify_outcome :
    ¬ Identifies Prediction.days Prediction.outcome :=
  nonidentification cupPrediction bakerPrediction rfl (by decide)
theorem same_interval_distinct_subjects :
    cupPrediction.days = bakerPrediction.days ∧ cupPrediction.subject ≠ bakerPrediction.subject :=
  ⟨rfl,by decide⟩
theorem matched_cupbearer_prediction : meets cupPrediction cupEvent := rfl
theorem matched_baker_prediction : meets bakerPrediction bakerEvent := rfl
theorem swapped_outcomes_fail_validation :
    ¬ meets cupPrediction {cupEvent with outcome := .condemned} ∧
    ¬ meets bakerPrediction {bakerEvent with outcome := .restored} := by
  constructor <;> intro h <;> cases h
theorem incorrect_interval_fails_validation :
    ¬ meets cupPrediction {cupEvent with days := 4} := by
  intro h
  cases h

structure Assessment where
  favorable : Bool
  verified : Bool
def beforeEvent : Assessment := ⟨true,false⟩
def afterEvent : Assessment := ⟨true,true⟩
theorem favorable_reading_not_identification_of_verification :
    ¬ Identifies Assessment.favorable Assessment.verified :=
  nonidentification beforeEvent afterEvent rfl (by decide)
structure Interpretation where
  attributedToGod : Bool
  reportedByHuman : Bool
def josephReport : Interpretation := ⟨true,true⟩
theorem divine_attribution_and_human_report_compatible :
    josephReport.attributedToGod = true ∧ josephReport.reportedByHuman = true := ⟨rfl,rfl⟩
structure Remembrance where
  predictionFulfilled : Bool
  requestMade : Bool
  remembered : Bool
def forgotten : Remembrance := ⟨true,true,false⟩
theorem fulfillment_compatible_with_forgotten_request :
    forgotten.predictionFulfilled = true ∧ forgotten.requestMade = true ∧
    forgotten.remembered = false := ⟨rfl,rfl,rfl⟩

end ScriptureLean.Studies.Genesis.TamarIntegrityInterpretation
