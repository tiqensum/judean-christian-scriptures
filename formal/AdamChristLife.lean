import Std
namespace ScriptureLean.AdamChristLife

-- These are distinct dimensions, not a claim that a soul is an immortal substance.
inductive Body where
  | mortal | dead | incorruptible
  deriving DecidableEq, Repr
structure Snapshot where
  body : Body
  child : Bool
  lifeInSon : Bool -- life held in Christ, not necessarily bodily immortality
  sinAct : Bool -- a recorded act in the modeled interval, not whole biography
  unforgiven : Bool
  abiding : Bool
  deriving DecidableEq, Repr
def deathless (s : Snapshot) : Bool := s.body == .incorruptible
def coherent (s : Snapshot) : Bool :=
  (!s.unforgiven || s.sinAct) && (!deathless s || (!s.sinAct && !s.unforgiven && s.abiding))
-- Coherence of this constructive exemplar is NOT a proof that the second rule
-- is lexically forced. The independently tested bridge model below factors it.
inductive Witness where
  | adamCreated | adamTransgressed | christMortal | christDead | christRisen
  | believerSinConfessed | believerAbiding | believerDead | believerRisen
  | judgedRaised | heavenlyServant
  deriving DecidableEq, Repr
def state : Witness → Snapshot
  | .adamCreated => ⟨.mortal,true,false,false,false,true⟩
  | .adamTransgressed => ⟨.mortal,true,false,true,true,false⟩
  | .christMortal => ⟨.mortal,true,false,false,false,true⟩
  | .christDead => ⟨.dead,true,false,false,false,true⟩
  | .christRisen => ⟨.incorruptible,true,false,false,false,true⟩
  | .believerSinConfessed => ⟨.mortal,true,true,true,false,false⟩
  | .believerAbiding => ⟨.mortal,true,true,false,false,true⟩
  | .believerDead => ⟨.dead,true,true,false,false,true⟩
  | .believerRisen => ⟨.incorruptible,true,true,false,false,true⟩
  | .judgedRaised => ⟨.mortal,false,false,true,true,false⟩
  | .heavenlyServant => ⟨.incorruptible,true,false,false,false,true⟩
def witnesses : List Witness := [
  .adamCreated,.adamTransgressed,.christMortal,.christDead,.christRisen,
  .believerSinConfessed,.believerAbiding,.believerDead,.believerRisen,.judgedRaised,.heavenlyServant]
theorem constructive_witness_coherent : witnesses.all (fun w => coherent (state w)) = true := by decide
theorem created_life_not_irreversible_immortality :
    (state .adamCreated).child = true ∧ deathless (state .adamCreated) = false := by decide
theorem sinless_mortal_then_dead_then_immortal :
    (state .christMortal).sinAct = false ∧ (state .christMortal).body = .mortal ∧
    (state .christDead).body = .dead ∧ (state .christDead).sinAct = false ∧
    (state .christRisen).body = .incorruptible := by decide
theorem present_life_and_forgiveness_not_bodily_immortality :
    (state .believerSinConfessed).child = true ∧ (state .believerSinConfessed).lifeInSon = true ∧
    (state .believerSinConfessed).sinAct = true ∧ (state .believerSinConfessed).unforgiven = false ∧
    deathless (state .believerSinConfessed) = false := by decide
theorem child_can_abide_after_confession :
    (state .believerSinConfessed).child = true ∧ (state .believerAbiding).child = true ∧
    (state .believerSinConfessed).abiding = false ∧ (state .believerAbiding).abiding = true := by decide
theorem bodily_completion_adds_what_present_life_does_not :
    (state .believerAbiding).lifeInSon = true ∧ (state .believerRisen).lifeInSon = true ∧
    deathless (state .believerAbiding) = false ∧ deathless (state .believerRisen) = true := by decide
theorem raising_not_itself_incorruptibility :
    (state .judgedRaised).body = .mortal ∧ (state .believerRisen).body = .incorruptible := by decide

-- One model of an individual sin, not a settled exegesis of Johannine aspect.
-- The two independent routes are permanent abiding + act prohibition,
-- or unremitted sin + executed death + deathlessness.
structure Bridges where
  permanent : Bool
  actScope : Bool
  unremittedScope : Bool
  execution : Bool
  noDeath : Bool
  deriving DecidableEq, Repr
structure Trial where
  sin : Bool
  abides : Bool
  unremitted : Bool
  dies : Bool
  deriving DecidableEq, Repr
def bits : List Bool := [false,true]
def bridges : List Bridges := bits.flatMap fun p => bits.flatMap fun a =>
  bits.flatMap fun u => bits.flatMap fun j => bits.map fun d => ⟨p,a,u,j,d⟩
def trials : List Trial := bits.flatMap fun s => bits.flatMap fun b =>
  bits.flatMap fun q => bits.map fun x => ⟨s,b,q,x⟩
def allowed (b : Bridges) (t : Trial) : Bool :=
  (!t.unremitted || t.sin) &&
  (!b.permanent || t.abides) &&
  (!b.actScope || !t.abides || !t.sin) &&
  (!b.unremittedScope || !t.sin || t.unremitted) &&
  (!b.execution || !t.unremitted || t.dies) &&
  (!b.noDeath || !t.dies)
def viable (b : Bridges) := trials.filter (allowed b)
def excludes (b : Bridges) := !(viable b).isEmpty && (viable b).all (fun t => !t.sin)
def predicted (b : Bridges) := (b.permanent && b.actScope) ||
  (b.unremittedScope && b.execution && b.noDeath)

theorem all_bridge_sets_nonempty : bridges.all (fun b => !(viable b).isEmpty) = true := by decide
theorem exact_two_routes : bridges.all (fun b => excludes b == predicted b) = true := by decide
theorem abiding_route_without_penalty_route : excludes ⟨true,true,false,false,false⟩ = true := by decide
theorem death_route_without_abiding_route : excludes ⟨false,false,true,true,true⟩ = true := by decide
theorem remission_blocks_death_only_route :
    allowed ⟨false,false,false,true,true⟩ ⟨true,false,false,false⟩ = true := by decide
theorem permanent_abiding_without_act_scope_insufficient :
    allowed ⟨true,false,false,false,true⟩ ⟨true,true,false,false⟩ = true := by decide

-- Nonfinite and temporal: conclusions follow from the explicit scoped relations.
theorem permanent_abiding_excludes_sin {A : Type}
    (complete abides sin : A → Nat → Prop)
    (p : ∀ x start t, complete x start → start ≤ t → abides x t)
    (a : ∀ x t, abides x t → ¬ sin x t) :
    ∀ x start t, complete x start → start ≤ t → ¬ sin x t :=
  fun x start t c after => a x t (p x start t c after)

theorem completion_unremitted_execution_route {A : Type}
    (complete sin unremitted dies : A → Nat → Prop)
    (u : ∀ x t, complete x t → sin x t → unremitted x t)
    (j : ∀ x t, unremitted x t → dies x t)
    (d : ∀ x t, complete x t → ¬ dies x t) :
    ∀ x t, complete x t → ¬ sin x t :=
  fun x t c s => d x t c (j x t (u x t c s))

theorem historical_heavenly_scope_still_needed {A : Type}
    (heavenly : A → Prop) (complete sin : A → Nat → Prop)
    (hist : ∀ x t, heavenly x → complete x t)
    (noSin : ∀ x t, complete x t → ¬ sin x t)
    (x : A) (t : Nat) (event : sin x t) : ¬ heavenly x :=
  fun h => noSin x t (hist x t h) event

-- A habitual prohibition does not alone prove a prohibition of a single act.
theorem pattern_scope_does_not_exclude_act :
    ∃ act pattern : Bool, act = true ∧ pattern = false := ⟨true,false,rfl,rfl⟩

def signature := bridges.map (fun b =>
  (trials.map fun t => if allowed b t then 1 else 0).foldl (fun n bit => n*2+bit) 0)
def counts := bridges.map (fun b => (viable b).length)
theorem exact_signature : signature = [52479, 34986, 52445, 34952, 52275, 34850, 52241, 34816, 52464, 34976, 52432, 34944, 52272, 34848, 52240, 34816, 3087, 2058, 3085, 2056, 3075, 2050, 3073, 2048, 3072, 2048, 3072, 2048, 3072, 2048, 3072, 2048] := by decide
theorem exact_counts : counts = [12, 6, 10, 4, 8, 4, 6, 2, 8, 4, 7, 3, 6, 3, 5, 2, 6, 3, 5, 2, 4, 2, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1] := by decide
#eval signature
#eval counts
#print axioms permanent_abiding_excludes_sin
#print axioms exact_two_routes
#print axioms exact_signature
end ScriptureLean.AdamChristLife
