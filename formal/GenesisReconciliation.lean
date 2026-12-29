import ScriptureLean.Studies.Genesis.GenesisClosure

/-!
## Genesis reconciliation: scoped interpretation constraints.

These are models of explicit contextual observations, not definitions of the
Hebrew words, proof of the observations, or theological axioms. The exact
source-bound evidence and alternative renderings accompany this module.
-/
namespace ScriptureLean.GenesisReconciliation

inductive RuachContext where
  | hovering | windPasses | floodLife | livingDisposition | reportedEndowment
  deriving DecidableEq, Repr
inductive RuachSense where
  | wind | breath | spirit | disposition | endowment
  deriving DecidableEq, Repr

def admissibleRuach : RuachContext → RuachSense → Bool
  | .hovering, .wind | .hovering, .breath | .hovering, .spirit => true
  | .windPasses, .wind => true
  | .floodLife, .breath => true
  | .livingDisposition, .disposition => true
  | .reportedEndowment, .endowment => true
  | _, _ => false

theorem no_uniform_ruach (s : RuachSense) :
    ¬ (admissibleRuach .windPasses s = true ∧
       admissibleRuach .floodLife s = true) := by
  cases s <;> decide

theorem hovering_not_unique :
    ∃ a b : RuachSense, a ≠ b ∧ admissibleRuach .hovering a = true ∧
      admissibleRuach .hovering b = true := by
  exact ⟨.wind, .spirit, by decide, rfl, rfl⟩

theorem reported_endowment_not_disposition :
    admissibleRuach .reportedEndowment .disposition = false := rfl

inductive LifeRole where
  | animalLivingBeing | humanLivingBeing | personalAttachment | lifeAtRisk
  deriving DecidableEq, Repr

def livingBeing : LifeRole → Bool
  | .animalLivingBeing | .humanLivingBeing => true
  | _ => false

theorem common_living_being_not_identical_role :
    livingBeing .animalLivingBeing = true ∧ livingBeing .humanLivingBeing = true ∧
    LifeRole.animalLivingBeing ≠ LifeRole.humanLivingBeing := by decide

inductive DeathEvidence where
  | warning | denial | conditionalThreat | characterReport | narratedDeath
  deriving DecidableEq, Repr

def confirmsDeath : DeathEvidence → Bool
  | .narratedDeath => true
  | _ => false

theorem warning_not_confirmation : confirmsDeath .warning = false := rfl
theorem conditional_not_confirmation : confirmsDeath .conditionalThreat = false := rfl
theorem character_report_not_confirmation : confirmsDeath .characterReport = false := rfl

structure DeathClaim where
  emphatic : Bool
  immediate : Bool
  evidence : DeathEvidence

theorem emphasis_does_not_determine_timing :
    ∃ a b : DeathClaim, a.emphatic = true ∧ b.emphatic = true ∧
      a.evidence = b.evidence ∧ a.immediate ≠ b.immediate := by
  exact ⟨⟨true, true, .warning⟩, ⟨true, false, .warning⟩, rfl, rfl, rfl, by decide⟩

structure BurialSequence where
  expiredAt : Nat
  gatheredAt : Nat
  buriedAt : Nat

def consistentSequence (s : BurialSequence) : Prop :=
  s.expiredAt ≤ s.gatheredAt ∧ s.gatheredAt < s.buriedAt

theorem gathering_not_burial (s : BurialSequence) (h : consistentSequence s) :
    s.gatheredAt ≠ s.buriedAt := Nat.ne_of_lt h.2

inductive Holding where
  | canaanPromised | machpelahPurchased | egyptGranted | edomSettlement
  deriving DecidableEq, Repr

theorem holding_distinction :
    Holding.machpelahPurchased ≠ Holding.canaanPromised ∧
    Holding.egyptGranted ≠ Holding.canaanPromised ∧
    Holding.edomSettlement ≠ Holding.canaanPromised := by decide

inductive SeedRole where
  | plant | descendants | particularChild | attributedLineage | designatedHeir
  deriving DecidableEq, Repr

def singularForm (_ : SeedRole) : Bool := true

theorem singular_form_not_unique_referent :
    ∃ a b : SeedRole, a ≠ b ∧ singularForm a = singularForm b := by
  exact ⟨.descendants, .particularChild, by decide, rfl⟩

structure PromiseWitness where
  biologicalDescendant : Bool
  designatedHeir : Bool

theorem descent_not_sufficient_for_designation :
    ∃ x : PromiseWitness, x.biologicalDescendant = true ∧ x.designatedHeir = false :=
  ⟨⟨true, false⟩, rfl, rfl⟩

inductive JudahReading where
  | shiloh | rightfulRecipient | tribute
  deriving DecidableEq, Repr

def royalTrajectory (_ : JudahReading) : Bool := true

theorem royal_trajectory_not_reading :
    ∃ a b : JudahReading, a ≠ b ∧ royalTrajectory a = true ∧ royalTrajectory b = true :=
  ⟨.shiloh, .rightfulRecipient, by decide, rfl, rfl⟩

structure ReviewGate where
  sourceBound : Bool
  alternativesReviewed : Bool
  independentlyReviewed : Bool
  variantsReviewed : Bool
  unresolvedMaterial : Bool

def mayRelease (g : ReviewGate) : Bool :=
  g.sourceBound && g.alternativesReviewed && g.independentlyReviewed &&
    g.variantsReviewed && !g.unresolvedMaterial

theorem release_needs_independent_review (g : ReviewGate)
    (h : mayRelease g = true) : g.independentlyReviewed = true := by
  cases g with
  | mk s a i v u =>
    cases s <;> cases a <;> cases i <;> cases v <;> cases u <;> simp_all [mayRelease]

theorem release_needs_variant_review (g : ReviewGate)
    (h : mayRelease g = true) : g.variantsReviewed = true := by
  cases g with
  | mk s a i v u =>
    cases s <;> cases a <;> cases i <;> cases v <;> cases u <;> simp_all [mayRelease]

theorem unresolved_blocks_release (g : ReviewGate)
    (h : g.unresolvedMaterial = true) : mayRelease g = false := by
  simp [mayRelease, h]

theorem current_pass_blocked :
    mayRelease ⟨true, false, false, false, true⟩ = false := rfl

end ScriptureLean.GenesisReconciliation
