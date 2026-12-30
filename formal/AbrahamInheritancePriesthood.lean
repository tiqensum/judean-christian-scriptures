import Init
namespace AbrahamInheritancePriesthood
-- Two recipients explicitly distinguished in Gen 13:15; Acts 7:5; Heb 11:9.
inductive Recipient where | abram | descendants deriving DecidableEq
def named (_ : Recipient) : Prop := True
def historicalReceipt (r : Recipient) : Prop := r = .descendants
theorem joint_grant_historical_partial_receipt :
    (∀ r, named r) ∧ historicalReceipt .descendants ∧ ¬ historicalReceipt .abram := by
  exact ⟨fun _ => trivial, rfl, fun h => by cases h⟩
theorem collective_receipt_not_personal_receipt :
    ¬ (∀ receipt : Recipient → Prop, receipt .descendants → receipt .abram) := by
  intro h; have e := h historicalReceipt rfl; cases e
inductive Acquisition where | purchasedBurial | promisedInheritance deriving DecidableEq
def acquired (a : Acquisition) : Prop := a = .purchasedBurial
theorem purchase_not_promised_inheritance :
    acquired .purchasedBurial ∧ ¬ acquired .promisedInheritance := by
  exact ⟨rfl, fun h => by cases h⟩
-- Origin and destination are separate coordinates (Rev 21:2).
inductive Place where | heaven | earth deriving DecidableEq
structure City where
  origin : Place
  destination : Place
def descendingCity : City := ⟨.heaven, .earth⟩
theorem heavenly_origin_earthly_destination :
    descendingCity.origin = .heaven ∧ descendingCity.destination = .earth := by decide

inductive Person where | abram | melchizedek | messiah deriving DecidableEq
def tenthGiver := Person.abram
def tenthRecipient := Person.melchizedek
theorem tithe_roles_distinct : tenthGiver ≠ tenthRecipient := by decide
def priest (p : Person) : Prop := p = .melchizedek ∨ p = .messiah
theorem similarity_not_numerical_identity :
    priest .melchizedek ∧ priest .messiah ∧ Person.melchizedek ≠ Person.messiah := by
  exact ⟨Or.inl rfl, Or.inr rfl, fun h => by cases h⟩
structure Genealogy where
  recorded : Bool
  parentsExist : Bool
def undocumented : Genealogy := ⟨false, true⟩
theorem unrecorded_parentage_compatible :
    undocumented.recorded = false ∧ undocumented.parentsExist = true := by decide
theorem no_record_not_no_parents :
    ¬ (∀ g : Genealogy, g.recorded = false → g.parentsExist = false) := by
  intro h; have e := h undocumented rfl; cases e
inductive Appointment where | lineage | oath deriving DecidableEq
structure Service where
  appointment : Appointment
  living : Bool
  active : Bool
def continuing (s : Service) : Bool := s.living && s.active
def oathService : Service := ⟨.oath, true, true⟩
def mortalService : Service := ⟨.lineage, false, true⟩
theorem enduring_service_coherent : continuing oathService = true := by decide
theorem death_interrupts_service : continuing mortalService = false := by decide
theorem oath_service_not_lineage_appointment :
    oathService.appointment ≠ Appointment.lineage := by decide

-- Narrative silence concerning a participant's passage is not a positive
-- statement of no response or covenant obligations whatsoever.
structure CovenantRite where
  divinePassageReported : Bool
  humanPassageReported : Bool
  humanResponse : Bool
def rite : CovenantRite := ⟨true, false, true⟩
theorem distinct_passage_and_response :
    rite.divinePassageReported = true ∧ rite.humanPassageReported = false ∧ rite.humanResponse = true := by decide
end AbrahamInheritancePriesthood
