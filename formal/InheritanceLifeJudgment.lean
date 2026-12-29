import ScriptureLean.Studies.Genesis.GenesisReconciliation

/-!
# Inheritance, death, raising and judgment: dependency analysis.
The anchors and interpretive bridges are separate. Holding an unpaid personal
claim at death is a stipulated source-derived case, not a theorem of Hebrew.
The finite trial checks and general conditional proofs test entailment only.
-/
namespace ScriptureLean.InheritanceLifeJudgment

structure Bridge where
  personalDue : Bool
  fulfillment : Bool
  embodiedReceipt : Bool
  revivalForLife : Bool
  deriving DecidableEq, Repr

structure Trial where
  personalReceipt : Bool
  bodilyAliveAtReceipt : Bool
  raisedAfterDeath : Bool
  collectiveReceipt : Bool
  intervalConscious : Bool
  deriving DecidableEq, Repr

-- Subject is stipulated dead before prospective receipt, with no earlier
-- complete personal receipt. Collective receipt and interval awareness remain free.
def allowed (b : Bridge) (t : Trial) : Bool :=
  (!(b.personalDue && b.fulfillment) || t.personalReceipt) &&
  (!b.embodiedReceipt || !t.personalReceipt || t.bodilyAliveAtReceipt) &&
  (!b.revivalForLife || !t.bodilyAliveAtReceipt || t.raisedAfterDeath)

def bits : List Bool := [false,true]
def bridges : List Bridge := bits.flatMap fun p => bits.flatMap fun f =>
  bits.flatMap fun e => bits.map fun r => ⟨p,f,e,r⟩
def trials : List Trial := bits.flatMap fun p => bits.flatMap fun a =>
  bits.flatMap fun r => bits.flatMap fun c => bits.map fun i => ⟨p,a,r,c,i⟩
def viable (b : Bridge) := trials.filter (allowed b)
def forcesRaising (b : Bridge) := !(viable b).isEmpty && (viable b).all (fun t => t.raisedAfterDeath)
def predicted (b : Bridge) := b.personalDue && b.fulfillment && b.embodiedReceipt && b.revivalForLife

theorem exact_bridge_count : bridges.length = 16 := by decide
theorem exact_trial_count : trials.length = 32 := by decide
theorem all_bridge_sets_consistent : bridges.all (fun b => !(viable b).isEmpty) = true := by decide
theorem exact_minimal_dependency : bridges.all (fun b => forcesRaising b == predicted b) = true := by decide

theorem no_personal_due_countermodel :
    allowed ⟨false,true,true,true⟩ ⟨false,false,false,true,false⟩ = true := by decide
theorem no_future_fulfillment_countermodel :
    allowed ⟨true,false,true,true⟩ ⟨false,false,false,true,false⟩ = true := by decide
theorem nonembodied_receipt_countermodel :
    allowed ⟨true,true,false,true⟩ ⟨true,false,false,true,true⟩ = true := by decide
theorem no_revival_bridge_countermodel :
    allowed ⟨true,true,true,false⟩ ⟨true,true,false,true,false⟩ = true := by decide
theorem collective_receipt_not_personal :
    ∃ t : Trial, t.collectiveReceipt = true ∧ t.personalReceipt = false ∧
      allowed ⟨true,false,true,true⟩ t = true :=
  ⟨⟨false,false,false,true,false⟩,rfl,rfl,rfl⟩
theorem both_interval_models_under_full_bridges :
    allowed ⟨true,true,true,true⟩ ⟨true,true,true,true,false⟩ = true ∧
    allowed ⟨true,true,true,true⟩ ⟨true,true,true,true,true⟩ = true := by decide

-- Generic independent implication, not confined to the enumerated cases.
theorem personal_embodied_receipt_after_death_requires_raising
    {Person : Type} (due personalReceipt deadBefore bodyAlive raised : Person → Prop)
    (fulfillment : ∀ x, due x → personalReceipt x)
    (embodiment : ∀ x, personalReceipt x → bodyAlive x)
    (revival : ∀ x, deadBefore x → bodyAlive x → raised x) :
    ∀ x, due x → deadBefore x → raised x :=
  fun x d h => revival x h (embodiment x (fulfillment x d))

structure Status where
  heir : Bool
  presentLife : Bool
  personalDelivery : Bool
  incorruptible : Bool
  deriving DecidableEq, Repr

theorem present_heirship_not_completed_delivery :
    ∃ s : Status, s.heir = true ∧ s.presentLife = true ∧
       s.personalDelivery = false ∧ s.incorruptible = false :=
  ⟨⟨true,true,false,false⟩,rfl,rfl,rfl,rfl⟩

inductive Body where | mortal | dead | incorruptible
  deriving DecidableEq, Repr
inductive Verdict where | life | adverse | unrecorded
  deriving DecidableEq, Repr
structure Event where
  raised : Bool
  changed : Bool
  body : Body
  verdict : Verdict
  deriving DecidableEq, Repr

theorem raising_not_one_verdict :
    ∃ a b : Event, a.raised = true ∧ b.raised = true ∧ a.verdict = .life ∧ b.verdict = .adverse :=
  ⟨⟨true,true,.incorruptible,.life⟩,⟨true,false,.mortal,.adverse⟩,rfl,rfl,rfl,rfl⟩

theorem living_change_without_raising :
    ∃ e : Event, e.raised = false ∧ e.changed = true ∧ e.body = .incorruptible :=
  ⟨⟨false,true,.incorruptible,.life⟩,rfl,rfl,rfl⟩

-- 1 Cor 15:52's scoped raised-incorruptible event vs an initial mortal rising.
theorem same_event_mortal_raising_incompatible
    (initial pauline : Event) (same : initial = pauline)
    (literal : pauline.body = .incorruptible) (mortal : initial.body = .mortal) : False := by
  cases same
  rw [literal] at mortal
  contradiction

theorem distinct_event_staged_candidate :
    ∃ initial completion : Event, initial ≠ completion ∧ initial.raised = true ∧
      completion.raised = true ∧ initial.body = .mortal ∧ completion.body = .incorruptible :=
  ⟨⟨true,false,.mortal,.unrecorded⟩,⟨true,true,.incorruptible,.life⟩,by decide,rfl,rfl,rfl,rfl⟩

-- John 5:28 specifies all in tombs. Universalizing over all dead requires
-- coverage; the passage does not itself define the accountable-person set.
theorem universal_tomb_domain_requires_coverage {P : Type}
    (dead inTombs raised : P → Prop)
    (scope : ∀ p, inTombs p → raised p)
    (coverage : ∀ p, dead p → inTombs p) :
    ∀ p, dead p → raised p :=
  fun p d => scope p (coverage p d)

theorem restricted_domain_countermodel :
    ∃ (dead inTombs raised : Bool → Prop),
      (∀ p, inTombs p → raised p) ∧ (∃ p, dead p ∧ ¬ raised p) :=
  ⟨fun _ => True, fun p => p = true, fun p => p = true,
   fun _ h => h, ⟨false, trivial, by decide⟩⟩

structure Punishment where
  enduringAdverseOutcome : Bool
  consciousProcessContinues : Bool
  deriving DecidableEq, Repr
theorem duration_of_outcome_not_process :
    ∃ a b : Punishment, a.enduringAdverseOutcome = true ∧
      b.enduringAdverseOutcome = true ∧ a.consciousProcessContinues ≠ b.consciousProcessContinues :=
  ⟨⟨true,false⟩,⟨true,true⟩,rfl,rfl,by decide⟩

theorem named_subject_ascription_not_universal :
    ∃ t : Bool → Prop, t true ∧ ¬ t false :=
  ⟨fun p => p = true,rfl,by decide⟩

theorem ordered_events_distinct (christ coming consummation : Nat)
    (h1 : christ < coming) (h2 : coming < consummation) :
    christ ≠ coming ∧ coming ≠ consummation ∧ christ < consummation :=
  ⟨Nat.ne_of_lt h1,Nat.ne_of_lt h2,Nat.lt_trans h1 h2⟩

end ScriptureLean.InheritanceLifeJudgment
