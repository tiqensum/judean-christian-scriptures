import Init
namespace HagarAgencyElection
-- The role graph is kept independent of the ontology of the agents.
inductive Actor where | sender | messenger | hearer deriving DecidableEq
def commissioned (a b : Actor) : Prop := a = .sender ∧ b = .messenger
def directSpeaker := Actor.messenger
def ultimateSource := Actor.sender
def speaksFor (a b : Actor) : Prop := commissioned b a
theorem authorized_representative_distinct :
    speaksFor directSpeaker ultimateSource ∧ directSpeaker ≠ ultimateSource := by
  exact ⟨⟨rfl,rfl⟩,fun h => by cases h⟩
theorem attributed_speech_not_identity :
    ¬ (∀ a b : Actor, speaksFor a b → a = b) := by
  intro h; exact authorized_representative_distinct.2 (h _ _ authorized_representative_distinct.1)
def receives (a : Actor) : Prop := a = .hearer
def deliveredTo (a : Actor) : Prop := receives a ∧ speaksFor directSpeaker ultimateSource
theorem hears_commissioned_delivery : deliveredTo .hearer := by
  exact ⟨rfl, authorized_representative_distinct.1⟩

inductive Member where | ishmael | isaac | otherHousehold deriving DecidableEq
def biological (m : Member) : Prop := m = .ishmael ∨ m = .isaac
def appointed (m : Member) : Prop := m = .isaac
def blessed (m : Member) : Prop := m = .ishmael ∨ m = .isaac
def bearsSign (_ : Member) : Prop := True
theorem ishmael_blessed_not_named_successor :
    blessed .ishmael ∧ ¬ appointed .ishmael := by
  exact ⟨Or.inl rfl,fun h => by cases h⟩
theorem biological_seed_not_unique_appointment :
    biological .ishmael ∧ ¬ appointed .ishmael := by
  exact ⟨Or.inl rfl,fun h => by cases h⟩
theorem sign_not_appointment :
    ¬ (∀ m, bearsSign m → appointed m) := by
  intro h; have e := h .ishmael trivial; cases e
theorem sign_not_biological_descent :
    bearsSign .otherHousehold ∧ ¬ biological .otherHousehold := by
  constructor
  · trivial
  · intro h; cases h with
    | inl e => cases e
    | inr e => cases e
theorem appointed_and_other_blessing_compatible :
    appointed .isaac ∧ blessed .ishmael := ⟨rfl,Or.inl rfl⟩

-- The physical sign and the heart are not definitionally equal predicates.
structure Response where
  sign : Bool
  heart : Bool
  priorFaith : Bool
def beforeSign : Response := ⟨false,true,true⟩
def outwardOnly : Response := ⟨true,false,false⟩
theorem faith_before_sign : beforeSign.priorFaith = true ∧ beforeSign.sign = false := by decide
theorem outward_sign_not_heart : outwardOnly.sign = true ∧ outwardOnly.heart = false := by decide
theorem sign_does_not_entail_heart :
    ¬ (∀ r : Response, r.sign = true → r.heart = true) := by
  intro h; have e := h outwardOnly rfl; cases e

-- A particular command addressed to an afflicted individual is separate
-- from general authorization for the person who afflicted her.
structure Incident where
  returnCommand : Bool
  afflictionReported : Bool
  generalPermission : Bool
def hagarIncident : Incident := ⟨true,true,false⟩
theorem return_command_not_general_permission :
    hagarIncident.returnCommand = true ∧ hagarIncident.afflictionReported = true ∧ hagarIncident.generalPermission = false := by decide
end HagarAgencyElection
