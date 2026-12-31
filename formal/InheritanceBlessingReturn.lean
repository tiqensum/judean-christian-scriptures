import Init
namespace ScriptureLean.Genesis.InheritanceBlessingReturn

def Identifies {α β γ : Type} (obs : α → β) (target : α → γ) : Prop :=
  ∀ x y, obs x = obs y → target x = target y

theorem nonidentification {α β γ : Type} (obs : α → β) (target : α → γ)
    (x y : α) (h : obs x = obs y) (hne : target x ≠ target y) :
    ¬ Identifies obs target := fun hi => hne (hi x y h)

structure Appointment where
  kin : Bool
  capable : Bool
  appointed : Bool
  deriving DecidableEq
theorem kinship_not_identification_of_capability :
    ¬ Identifies Appointment.kin Appointment.capable :=
  nonidentification _ _ ⟨true,true,true⟩ ⟨true,false,false⟩ rfl (by decide)

structure Residence where
  residesInEgypt : Bool
  promisedCanaan : Bool
  deriving DecidableEq
theorem sojourn_compatible_with_distinct_inheritance :
    ∃ r : Residence, r.residesInEgypt = true ∧ r.promisedCanaan = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩

inductive Exchange | silver | livestock | groundAndService deriving DecidableEq
def exchangeSequence := [Exchange.silver,.livestock,.groundAndService]
theorem exchange_media_distinct :
    Exchange.silver ≠ .livestock ∧ Exchange.livestock ≠ .groundAndService := by decide
theorem sequence_preserves_stages :
    exchangeSequence.length = 3 := rfl

structure FamineCase where
  alive : Bool
  landOwned : Bool
  consentUnconstrained : Bool
  deriving DecidableEq
theorem survival_compatible_with_loss_of_land :
    ∃ x : FamineCase, x.alive = true ∧ x.landOwned = false :=
  ⟨⟨true,false,false⟩,rfl,rfl⟩
theorem survival_not_identification_of_unconstrained_consent :
    ¬ Identifies FamineCase.alive FamineCase.consentUnconstrained :=
  nonidentification _ _ ⟨true,false,false⟩ ⟨true,false,true⟩ rfl (by decide)

structure Estate where
  priest : Bool
  sold : Bool
  allowance : Bool
  deriving DecidableEq
def ordinaryEstate : Estate := ⟨false,true,false⟩
def priestEstate : Estate := ⟨true,false,true⟩
theorem exemption_distinct_from_general_transfer :
    ordinaryEstate.sold = true ∧ priestEstate.sold = false := ⟨rfl,rfl⟩

def gross (q : Nat) := 5*q
def levy (q : Nat) := q
def retained (q : Nat) := 4*q
theorem fifth_allocation_conserves_harvest (q : Nat) :
    levy q + retained q = gross q := by
  simp [levy,retained,gross,Nat.succ_mul,Nat.add_comm]
theorem retained_share_sufficient_under_need_bound (q need : Nat)
    (h : need ≤ 4*q) : need ≤ retained q := h
theorem retained_fraction_not_guaranteed_sufficiency :
    ∃ q need : Nat, retained q < need := ⟨1,5,by decide⟩
theorem lifespan_arithmetic : 130 + 17 = (147 : Nat) := by decide

inductive BurialReading | bed | staff deriving DecidableEq
theorem bed_staff_witness_distinct : BurialReading.bed ≠ .staff := by decide

structure Oath where
  promised : Bool
  performed : Bool
  deriving DecidableEq
theorem oath_not_identification_of_performance :
    ¬ Identifies Oath.promised Oath.performed :=
  nonidentification _ _ ⟨true,false⟩ ⟨true,true⟩ rfl (by decide)

inductive Son | ephraim | manasseh deriving DecidableEq
def birthRank : Son → Nat | .manasseh => 1 | .ephraim => 2
def blessingRank : Son → Nat | .ephraim => 1 | .manasseh => 2
theorem firstborn_distinct_from_blessing_priority :
    birthRank .manasseh < birthRank .ephraim ∧
    blessingRank .ephraim < blessingRank .manasseh := by decide
def blessed (_ : Son) := true
theorem priority_compatible_with_blessing_both :
    blessed .ephraim = true ∧ blessed .manasseh = true := ⟨rfl,rfl⟩

structure ChildStatus where
  biologicalFatherJoseph : Bool
  allocatedAsJacobsSon : Bool
  deriving DecidableEq
theorem allocation_compatible_with_biological_descent :
    ∃ c : ChildStatus, c.biologicalFatherJoseph = true ∧ c.allocatedAsJacobsSon = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩
theorem biological_descent_not_identification_of_allocation :
    ¬ Identifies ChildStatus.biologicalFatherJoseph ChildStatus.allocatedAsJacobsSon :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure Recognition where
  impairedSight : Bool
  intentionalChoice : Bool
  deriving DecidableEq
theorem impaired_sight_compatible_with_intentional_choice :
    ∃ r : Recognition, r.impairedSight = true ∧ r.intentionalChoice = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩

inductive Patriarch | reuben | joseph | judah deriving DecidableEq
def biologicalFirst := Patriarch.reuben
def birthrightRecipient := Patriarch.joseph
def rulerLine := Patriarch.judah
theorem firstborn_birthright_ruler_distinct :
    biologicalFirst ≠ birthrightRecipient ∧ birthrightRecipient ≠ rulerLine ∧
    biologicalFirst ≠ rulerLine := by decide

structure Blessing where
  firstborn : Bool
  retainsPreeminence : Bool
  deriving DecidableEq
theorem birth_status_not_identification_of_preeminence :
    ¬ Identifies Blessing.firstborn Blessing.retainsPreeminence :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure MessengerAccount where
  sentAgency : Bool
  sharesDivineIdentity : Bool
  deriving DecidableEq
theorem messenger_role_not_identification_of_ontology :
    ¬ Identifies MessengerAccount.sentAgency MessengerAccount.sharesDivineIdentity :=
  nonidentification _ _ ⟨true,false⟩ ⟨true,true⟩ rfl (by decide)

inductive RuleReading | shiloh | thingsReserved deriving DecidableEq
theorem distinct_renderings_not_interchangeable :
    RuleReading.shiloh ≠ .thingsReserved := by decide

structure Prophecy where
  rulerFromJudah : Bool
  candidateIdentified : Bool
  deriving DecidableEq
theorem lineage_constraint_not_unique_person_identification :
    ¬ Identifies Prophecy.rulerFromJudah Prophecy.candidateIdentified :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure Judgment where
  violenceCondemned : Bool
  saidBlessing : Bool
  deriving DecidableEq
theorem blessing_collection_compatible_with_rebuke :
    ∃ j : Judgment, j.violenceCondemned = true ∧ j.saidBlessing = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩

structure DeathSequence where
  expired : Bool
  gathered : Bool
  buried : Bool
  deriving DecidableEq
def atDeath : DeathSequence := ⟨true,true,false⟩
def afterBurial : DeathSequence := ⟨true,true,true⟩
theorem gathered_before_burial_in_model :
    atDeath.gathered = true ∧ atDeath.buried = false ∧ afterBurial.buried = true :=
  ⟨rfl,rfl,rfl⟩
theorem gathered_not_identification_of_burial_completion :
    ¬ Identifies DeathSequence.gathered DeathSequence.buried :=
  nonidentification _ _ atDeath afterBurial rfl (by decide)

structure Report where
  claimsInstruction : Bool
  instructionAuthentic : Bool
  deriving DecidableEq
theorem reported_instruction_not_identification_of_authenticity :
    ¬ Identifies Report.claimsInstruction Report.instructionAuthentic :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure Treatment where
  wrongAcknowledged : Bool
  retaliation : Bool
  sustains : Bool
  deriving DecidableEq
theorem acknowledged_wrong_compatible_with_nonretaliation :
    ∃ t : Treatment, t.wrongAcknowledged = true ∧ t.retaliation = false :=
  ⟨⟨true,false,true⟩,rfl,rfl⟩
theorem nonretaliation_compatible_with_positive_provision :
    ∃ t : Treatment, t.retaliation = false ∧ t.sustains = true :=
  ⟨⟨true,false,true⟩,rfl,rfl⟩

structure Agency where
  humanPlansHarm : Bool
  divinePlansGood : Bool
  peoplePreserved : Bool
  deriving DecidableEq
theorem opposed_intents_compatible_with_preservation :
    ∃ a : Agency, a.humanPlansHarm = true ∧ a.divinePlansGood = true ∧
    a.peoplePreserved = true := ⟨⟨true,true,true⟩,rfl,rfl,rfl⟩
theorem outcome_not_identification_of_human_intent :
    ¬ Identifies Agency.peoplePreserved Agency.humanPlansHarm :=
  nonidentification _ _ ⟨true,true,true⟩ ⟨false,true,true⟩ rfl (by decide)

structure ReturnState where
  burialInCanaan : Bool
  livingFamilyInEgypt : Bool
  bonesCarriedLater : Bool
  deriving DecidableEq
theorem burial_return_compatible_with_family_still_in_egypt :
    ∃ r : ReturnState, r.burialInCanaan = true ∧ r.livingFamilyInEgypt = true :=
  ⟨⟨true,true,false⟩,rfl,rfl⟩
theorem burial_return_not_identification_of_collective_return :
    ¬ Identifies ReturnState.burialInCanaan ReturnState.livingFamilyInEgypt :=
  nonidentification _ _ ⟨true,true,false⟩ ⟨true,false,true⟩ rfl (by decide)

structure BonesState where
  died : Bool
  oathGiven : Bool
  carried : Bool
  deriving DecidableEq
theorem death_compatible_with_unfulfilled_oath :
    ∃ b : BonesState, b.died = true ∧ b.oathGiven = true ∧ b.carried = false :=
  ⟨⟨true,true,false⟩,rfl,rfl,rfl⟩
theorem oath_not_identification_of_bones_already_carried :
    ¬ Identifies BonesState.oathGiven BonesState.carried :=
  nonidentification _ _ ⟨true,true,false⟩ ⟨true,true,true⟩ rfl (by decide)

end ScriptureLean.Genesis.InheritanceBlessingReturn
