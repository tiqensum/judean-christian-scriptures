import Init

namespace ScriptureLean.Exodus.OpeningCovenantAgency

def Identifies {α β γ : Type} (obs : α → β) (target : α → γ) : Prop :=
  ∀ x y, obs x = obs y → target x = target y

theorem nonidentification {α β γ : Type} (obs : α → β) (target : α → γ)
    (x y : α) (h : obs x = obs y) (hne : target x ≠ target y) :
    ¬ Identifies obs target := fun hi => hne (hi x y h)

-- Finite constraint models, not independently established historical facts.
inductive Witness | hebrew | swete | acts deriving DecidableEq, Repr
def familyCount : Witness → Nat
  | .hebrew => 70 | .swete => 75 | .acts => 75
theorem family_counts_preserve_witness_difference :
    familyCount .hebrew ≠ familyCount .swete ∧ familyCount .swete = familyCount .acts := by decide

structure Household where
  ancestralGenerationAlive : Bool
  promiseContinues : Bool
  deriving DecidableEq
theorem generational_death_compatible_with_continuing_promise :
    ∃ x : Household, x.ancestralGenerationAlive = false ∧ x.promiseContinues = true :=
  ⟨⟨false,true⟩,rfl,rfl⟩

structure RoyalClaim where
  predictsHostility : Bool
  actualHostileIntent : Bool
  deriving DecidableEq
theorem prediction_not_identification_of_intent :
    ¬ Identifies RoyalClaim.predictsHostility RoyalClaim.actualHostileIntent :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure Oppression where
  afflicted : Bool
  multiplied : Bool
  deriving DecidableEq
theorem affliction_compatible_with_multiplication :
    ∃ x : Oppression, x.afflicted = true ∧ x.multiplied = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩

structure Midwife where
  commanded : Bool
  fearsGod : Bool
  obeysKing : Bool
  preservesLife : Bool
  deriving DecidableEq
def midwives : Midwife := ⟨true,true,false,true⟩
theorem command_compatible_with_refusal :
    midwives.commanded = true ∧ midwives.obeysKing = false := ⟨rfl,rfl⟩
theorem fear_of_god_compatible_with_preserving_life :
    midwives.fearsGod = true ∧ midwives.preservesLife = true := ⟨rfl,rfl⟩

structure Speech where
  uttered : Bool
  verified : Bool
  deriving DecidableEq
theorem reported_speech_not_identification_of_verified_content :
    ¬ Identifies Speech.uttered Speech.verified :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

inductive HouseActor | god | midwives deriving DecidableEq
theorem household_actor_readings_distinct : HouseActor.god ≠ .midwives := by decide

structure Rescue where
  identifiesHebrew : Bool
  compassion : Bool
  protectsChild : Bool
  deriving DecidableEq
theorem recognized_outgroup_compatible_with_compassion :
    ∃ r : Rescue, r.identifiesHebrew = true ∧ r.compassion = true ∧ r.protectsChild = true :=
  ⟨⟨true,true,true⟩,rfl,rfl,rfl⟩

structure Sonship where
  leviteDescent : Bool
  adoptedByDaughter : Bool
  perceivedEgyptian : Bool
  deriving DecidableEq
theorem adoption_compatible_with_levite_descent :
    ∃ s : Sonship, s.leviteDescent = true ∧ s.adoptedByDaughter = true :=
  ⟨⟨true,true,true⟩,rfl,rfl⟩
theorem perceived_identity_not_identification_of_descent :
    ¬ Identifies Sonship.perceivedEgyptian Sonship.leviteDescent :=
  nonidentification _ _ ⟨true,true,true⟩ ⟨false,false,true⟩ rfl (by decide)

structure Appointment where
  rescuesIndividual : Bool
  commissionedNationally : Bool
  deriving DecidableEq
theorem rescue_not_identification_of_national_commission :
    ¬ Identifies Appointment.rescuesIndividual Appointment.commissionedNationally :=
  nonidentification _ _ ⟨true,false⟩ ⟨true,true⟩ rfl (by decide)

inductive Phase | earlierRejection | laterCommission deriving DecidableEq
def appointed : Phase → Bool | .earlierRejection => false | .laterCommission => true
theorem earlier_rejection_compatible_with_later_commission :
    appointed .earlierRejection = false ∧ appointed .laterCommission = true := ⟨rfl,rfl⟩

structure PoliticalState where
  kingDied : Bool
  servitudeContinues : Bool
  deriving DecidableEq
theorem royal_death_compatible_with_continued_servitude :
    ∃ s : PoliticalState, s.kingDied = true ∧ s.servitudeContinues = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩

structure CovenantMemory where
  remembers : Bool
  previouslyForgot : Bool
  deriving DecidableEq
theorem remembering_not_identification_of_prior_forgetting :
    ¬ Identifies CovenantMemory.remembers CovenantMemory.previouslyForgot :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure Messenger where
  sentAgency : Bool
  identicalOntology : Bool
  deriving DecidableEq
theorem messenger_role_not_identification_of_ontology :
    ¬ Identifies Messenger.sentAgency Messenger.identicalOntology :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure Commission where
  sender : Bool
  authorizedAgent : Bool
  resultRealized : Bool
  deriving DecidableEq
theorem commission_not_identification_of_completed_result :
    ¬ Identifies Commission.authorizedAgent Commission.resultRealized :=
  nonidentification _ _ ⟨true,true,false⟩ ⟨true,true,true⟩ rfl (by decide)

structure Deliverance where
  leftEgypt : Bool
  reachedInheritance : Bool
  deriving DecidableEq
theorem exit_not_identification_of_inheritance_arrival :
    ¬ Identifies Deliverance.leftEgypt Deliverance.reachedInheritance :=
  nonidentification _ _ ⟨true,false⟩ ⟨true,true⟩ rfl (by decide)

inductive ServiceObject | egypt | god deriving DecidableEq
theorem service_objects_distinct : ServiceObject.egypt ≠ .god := by decide

inductive NameReading | futurePresence | presentBeing | greekBeing deriving DecidableEq
theorem name_readings_preserve_alternatives :
    NameReading.futurePresence ≠ .presentBeing ∧ NameReading.presentBeing ≠ .greekBeing ∧
    NameReading.futurePresence ≠ .greekBeing := by decide

structure NameComparison where
  lexicalCorrespondence : Bool
  directQuotation : Bool
  deriving DecidableEq
theorem lexical_similarity_not_identification_of_direct_quotation :
    ¬ Identifies NameComparison.lexicalCorrespondence NameComparison.directQuotation :=
  nonidentification _ _ ⟨true,false⟩ ⟨true,true⟩ rfl (by decide)

structure Forecast where
  refusalForeknown : Bool
  refusalCausedByKnowledge : Bool
  deriving DecidableEq
theorem foreknowledge_not_identification_of_causation :
    ¬ Identifies Forecast.refusalForeknown Forecast.refusalCausedByKnowledge :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure Transfer where
  asked : Bool
  loan : Bool
  deriving DecidableEq
theorem requesting_not_identification_of_loan :
    ¬ Identifies Transfer.asked Transfer.loan :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

end ScriptureLean.Exodus.OpeningCovenantAgency
