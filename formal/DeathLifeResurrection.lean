/- A source-scoped relationship model. Proves consequences of named interpretive
   premises, NOT the truth of those premises or a complete anthropology.
   Derived independently from the Genesis–Paul reception relationship and
   the scene/projection and staged-resurrection distinctions tested in
   Scripture Lean. No external library required. -/
namespace JCS.DeathLifeResurrection

structure History where
  mortalBefore : Bool
  actualBodyDeath : Bool
  embodiedResurrection : Bool
  mortalityChanged : Bool
  lifeGranted : Bool
  deathAbolishedAtEnd : Bool
  intermediateAware : Bool
  psycheIndestructible : Bool
  godCanDestroyPsyche : Bool
  deriving Repr, DecidableEq

/-- Genesis 2:7; 3:19; 5:5; Dan 12:2; 1 Cor 15:42–54; 15:26.
    These clauses concern bodily life/death and resurrection. They do not
    stipulate interval awareness or whether a separate entity exists. -/
abbrev Seed (h : History) : Prop :=
  h.mortalBefore = true ∧ h.actualBodyDeath = true ∧
  h.embodiedResurrection = true ∧ h.mortalityChanged = true ∧
  h.lifeGranted = true ∧ h.deathAbolishedAtEnd = true

/-- Matt 10:28: an inability of humans and a capacity of God. The
    indestructibility conflict follows IF destruction is taken in the
    literal loss-of-life sense, not if the word means a kind of ruin. -/
abbrev DestructionReadLiterally (h : History) : Prop :=
  h.godCanDestroyPsyche = true ∧
  (h.godCanDestroyPsyche = true → h.psycheIndestructible = false)

abbrev mortalAccount : History :=
  ⟨true,true,true,true,true,true,false,false,true⟩

abbrev awareAccount : History :=
  { mortalAccount with intermediateAware := true }

abbrev indestructibleAccount : History :=
  { awareAccount with psycheIndestructible := true }

abbrev disembodiedOnly : History :=
  { awareAccount with embodiedResurrection := false }

theorem mortal_account_fits_seed : Seed mortalAccount := by decide
theorem aware_account_also_fits_seed : Seed awareAccount := by decide
theorem interval_is_not_entailed_by_seed :
    ∃ a b : History, Seed a ∧ Seed b ∧
      a.intermediateAware = false ∧ b.intermediateAware = true :=
  ⟨mortalAccount, awareAccount, by decide, by decide, rfl, rfl⟩
theorem disembodied_only_fails_seed : ¬ Seed disembodiedOnly := by decide
theorem literal_destruction_conflicts_with_indestructibility
    (h : History) (p : DestructionReadLiterally h)
    (immortal : h.psycheIndestructible = true) : False := by
  have no := p.2 p.1
  rw [no] at immortal
  contradiction
theorem separable_awareness_not_identical_to_indestructibility :
    Seed awareAccount ∧ DestructionReadLiterally awareAccount ∧
    awareAccount.intermediateAware = true := by decide

/-- Narrative/vision and actual state are distinct, following the
    Scripture Lean scene/projection boundary for Luke 16. -/
structure Scene where
  awarenessDepicted : Bool
  personDeadAndUnraised : Bool
  personActuallyAware : Bool
  deriving Repr, DecidableEq

abbrev Projection (s : Scene) : Prop :=
  s.awarenessDepicted = true → s.personActuallyAware = true
abbrev NoAwareness (s : Scene) : Prop :=
  s.personDeadAndUnraised = true → s.personActuallyAware = false

abbrev depictedOnly : Scene := ⟨true,true,false⟩
abbrev projected : Scene := ⟨true,true,true⟩
theorem depiction_compatible_with_unawareness :
    depictedOnly.awarenessDepicted = true ∧ NoAwareness depictedOnly := by decide
theorem projection_conflicts_with_universal_unawareness
    (s : Scene) (depicted : s.awarenessDepicted = true)
    (dead : s.personDeadAndUnraised = true)
    (bridge : Projection s) (unaware : NoAwareness s) : False := by
  have a := bridge depicted
  have b := unaware dead
  rw [b] at a
  contradiction
theorem depiction_also_compatible_with_projected_awareness :
    projected.awarenessDepicted = true ∧ Projection projected := by decide

/-- Luke 23:43: immediate presence, interval timing, and awareness are
    separate premises. This deliberately does not decide punctuation by fiat. -/
structure Paradise where
  presenceToday : Bool
  deadUnraisedToday : Bool
  presenceEntailsAwareness : Bool
  awarenessToday : Bool
  deriving Repr, DecidableEq
abbrev ParadiseBridge (p : Paradise) : Prop :=
  p.presenceToday = true → p.presenceEntailsAwareness = true → p.awarenessToday = true
abbrev UniversalIntervalRule (p : Paradise) : Prop :=
  p.deadUnraisedToday = true → p.awarenessToday = false
theorem immediate_presence_with_awareness_conflicts_with_rule
    (p : Paradise) (today : p.presenceToday = true)
    (dead : p.deadUnraisedToday = true)
    (meaning : p.presenceEntailsAwareness = true)
    (bridge : ParadiseBridge p) (rule : UniversalIntervalRule p) : False := by
  have a := bridge today meaning
  have b := rule dead
  rw [b] at a
  contradiction

/-- 1 Cor 15:23–26; Dan 12:2; John 5:28–29; Rev 20. Separate
    emergence, verdict, transformation, final abolition. Do not require
    every raised person to receive deathlessness or identify populations. -/
inductive Verdict where | life | judgment
  deriving Repr, DecidableEq
structure RaisedPerson where
  emergence : Nat
  verdictTime : Nat
  verdict : Verdict
  deathlessnessTime : Option Nat
  deriving Repr, DecidableEq
abbrev Staged (p : RaisedPerson) : Prop :=
  p.emergence ≤ p.verdictTime ∧
  match p.verdict, p.deathlessnessTime with
  | .life, some t => p.verdictTime ≤ t
  | .judgment, none => True
  | _, _ => False
abbrev approved : RaisedPerson := ⟨1,2,.life,some 3⟩
abbrev judged : RaisedPerson := ⟨1,2,.judgment,none⟩
theorem raising_can_precede_deathlessness :
    Staged approved ∧ approved.emergence < 3 := by decide
theorem different_outcomes_same_emergence :
    Staged approved ∧ Staged judged ∧
    approved.emergence = judged.emergence ∧ approved.verdict ≠ judged.verdict := by decide
theorem raised_does_not_entail_deathless :
    ∃ p : RaisedPerson, Staged p ∧ p.deathlessnessTime = none :=
  ⟨judged, by decide, rfl⟩

#print axioms interval_is_not_entailed_by_seed
#print axioms literal_destruction_conflicts_with_indestructibility
#print axioms projection_conflicts_with_universal_unawareness
#print axioms immediate_presence_with_awareness_conflicts_with_rule
#print axioms raised_does_not_entail_deathless
end JCS.DeathLifeResurrection
