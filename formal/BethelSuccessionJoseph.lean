import Init

namespace ScriptureLean.Studies.Genesis.BethelSuccessionJoseph

-- A conclusion is identifiable only if it agrees across observationally equivalent states.
def Identifiable {W O A : Type} (obs : W → O) (claim : W → A) : Prop :=
  ∀ a b, obs a = obs b → claim a = claim b

theorem reject_identification {W O A : Type} {obs : W → O} {claim : W → A}
    (a b : W) (h : obs a = obs b) (n : claim a ≠ claim b) :
    ¬ Identifiable obs claim := fun i => n (i a b h)

structure Household where
  foreignObjectsRemoved : Bool
  washed : Bool
  changedGarments : Bool
  sincere : Bool
  sheltered : Bool
  priorConductApproved : Bool
deriving DecidableEq
def outward (w : Household) : Bool × Bool × Bool :=
  (w.foreignObjectsRemoved,w.washed,w.changedGarments)
def householdA : Household := ⟨true,true,true,true,true,false⟩
def householdB : Household := ⟨true,true,true,false,true,false⟩

theorem outward_actions_do_not_identify_sincerity :
    ¬ Identifiable outward Household.sincere :=
  reject_identification householdA householdB rfl (by decide)
theorem protection_compatible_with_unapproved_prior_conduct :
    householdA.sheltered = true ∧ householdA.priorConductApproved = false := ⟨rfl,rfl⟩

inductive Name where | jacob | israel deriving DecidableEq
def isDesignated (n : Name) : Bool :=
  match n with | .jacob => true | .israel => true
theorem israel_name_compatible_with_jacob_usage :
    isDesignated .jacob = true ∧ isDesignated .israel = true := ⟨rfl,rfl⟩

inductive Land where | canaan | seir deriving DecidableEq
inductive Line where | jacob | esau deriving DecidableEq
def landPromise : Line → Land | .jacob => .canaan | .esau => .seir
theorem distinct_land_allocation_model :
    landPromise .jacob ≠ landPromise .esau := by decide
structure Covenant where
  land : Land
  offspring : Bool
  kings : Bool
def reaffirmed : Covenant := ⟨.canaan,true,true⟩
theorem land_offspring_kings_jointly_compatible :
    reaffirmed.land = .canaan ∧ reaffirmed.offspring = true ∧ reaffirmed.kings = true :=
  ⟨rfl,rfl,rfl⟩

inductive Brother where | reuben | joseph | judah deriving DecidableEq
structure Inheritance where
  firstborn : Brother
  birthright : Brother
  rulerLine : Brother
def allocation : Inheritance := ⟨.reuben,.joseph,.judah⟩
theorem biological_firstborn_distinct_from_birthright :
    allocation.firstborn ≠ allocation.birthright := by decide
theorem birthright_distinct_from_ruler_line :
    allocation.birthright ≠ allocation.rulerLine := by decide
theorem firstborn_distinct_from_ruler_line :
    allocation.firstborn ≠ allocation.rulerLine := by decide

structure Residence where
  dwells : Land
  hasTitle : Bool
def residentA : Residence := ⟨.canaan,false⟩
def residentB : Residence := ⟨.canaan,true⟩
theorem residence_not_identification_of_title :
    ¬ Identifiable Residence.dwells Residence.hasTitle :=
  reject_identification residentA residentB rfl (by decide)

inductive Position where | chief | king deriving DecidableEq
theorem chief_and_king_distinct : Position.chief ≠ Position.king := by decide
structure Succession where
  rulerOrder : Nat
  fatherRelation : Bool
def rulerA : Succession := ⟨1,true⟩
def rulerB : Succession := ⟨1,false⟩
theorem king_order_does_not_identify_parentage :
    ¬ Identifiable Succession.rulerOrder Succession.fatherRelation :=
  reject_identification rulerA rulerB rfl (by decide)

structure Report where
  unfavorable : Bool
  trueContent : Bool
def reportA : Report := ⟨true,true⟩
def reportB : Report := ⟨true,false⟩
theorem unfavorable_report_does_not_identify_truth :
    ¬ Identifiable Report.unfavorable Report.trueContent :=
  reject_identification reportA reportB rfl (by decide)
structure Affection where
  favored : Nat
  other : Nat
def preference : Affection := ⟨2,1⟩
theorem greater_affection_compatible_with_other_affection :
    preference.favored > preference.other ∧ preference.other > 0 := by decide

structure DreamReception where
  reported : Bool
  rebuked : Bool
  remembered : Bool
  assented : Bool
  fulfilled : Bool
def hearA : DreamReception := ⟨true,true,true,false,false⟩
def hearB : DreamReception := ⟨true,true,true,true,true⟩
theorem rebuke_and_retention_compatible :
    hearA.rebuked = true ∧ hearA.remembered = true := ⟨rfl,rfl⟩
theorem retention_not_identification_of_assent :
    ¬ Identifiable DreamReception.remembered DreamReception.assented :=
  reject_identification hearA hearB rfl (by decide)
theorem reported_dream_not_identification_of_fulfillment :
    ¬ Identifiable DreamReception.reported DreamReception.fulfilled :=
  reject_identification hearA hearB rfl (by decide)

structure Commission where
  responded : Bool
  soughtWelfare : Bool
  knewHostility : Bool
def willingA : Commission := ⟨true,true,false⟩
def willingB : Commission := ⟨true,true,true⟩
theorem readiness_does_not_identify_foreknowledge :
    ¬ Identifiable Commission.responded Commission.knewHostility :=
  reject_identification willingA willingB rfl (by decide)

structure Rescue where
  preventedDeath : Bool
  intendedReturn : Bool
  achievedReturn : Bool
def limited : Rescue := ⟨true,true,false⟩
theorem limited_rescue_compatible_with_failed_return :
    limited.preventedDeath = true ∧ limited.intendedReturn = true ∧
    limited.achievedReturn = false := ⟨rfl,rfl,rfl⟩
structure Sale where
  acknowledgedKinship : Bool
  choseSale : Bool
  justified : Bool
def saleAccount : Sale := ⟨true,true,false⟩
theorem kinship_acknowledgment_compatible_with_wrongful_sale :
    saleAccount.acknowledgedKinship = true ∧ saleAccount.choseSale = true ∧
    saleAccount.justified = false := ⟨rfl,rfl,rfl⟩

structure GarmentEvidence where
  genuine : Bool
  presented : Bool
  reportedFound : Bool
  personAlive : Bool
deriving DecidableEq
def visibleEvidence (w : GarmentEvidence) : Bool × Bool × Bool :=
  (w.genuine,w.presented,w.reportedFound)
def living : GarmentEvidence := ⟨true,true,true,true⟩
def presumedDead : GarmentEvidence := ⟨true,true,true,false⟩
theorem same_authentic_object_distinct_life_states :
    visibleEvidence living = visibleEvidence presumedDead ∧
    living.personAlive ≠ presumedDead.personAlive := ⟨rfl,by decide⟩
theorem genuineness_does_not_identify_death :
    ¬ Identifiable GarmentEvidence.genuine GarmentEvidence.personAlive :=
  reject_identification living presumedDead rfl (by decide)
theorem furnished_evidence_does_not_identify_death :
    ¬ Identifiable visibleEvidence GarmentEvidence.personAlive :=
  reject_identification living presumedDead rfl (by decide)
-- A provenance constraint would be an extra premise, not part of the observation.
theorem provenance_requires_additional_constraint
    (hyp : ∀ w : GarmentEvidence, visibleEvidence w = visibleEvidence presumedDead →
      w.personAlive = false) : False := by
  have h : living.personAlive = false := hyp living rfl
  contradiction

structure Grief where
  believedDead : Bool
  mourned : Bool
  actualDead : Bool
def grief : Grief := ⟨true,true,false⟩
theorem grief_compatible_with_falsity_of_belief :
    grief.believedDead = true ∧ grief.mourned = true ∧ grief.actualDead = false :=
  ⟨rfl,rfl,rfl⟩

structure Agency where
  humanWrongIntent : Bool
  goodOutcome : Bool
  humanIntentGood : Bool
def convergence : Agency := ⟨true,true,false⟩
theorem wrong_intent_and_good_outcome_compatible :
    convergence.humanWrongIntent = true ∧ convergence.goodOutcome = true :=
  ⟨rfl,rfl⟩
theorem good_outcome_not_retroactive_good_intent :
    convergence.goodOutcome = true ∧ convergence.humanIntentGood = false :=
  ⟨rfl,rfl⟩

end ScriptureLean.Studies.Genesis.BethelSuccessionJoseph
