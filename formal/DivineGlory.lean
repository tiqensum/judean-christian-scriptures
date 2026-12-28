import Std
namespace ScriptureLean.DivineGlory
-- Entry into final order is fixed; the model tests a later event.
-- No claim that initial entry by itself implies continuing membership.
structure Bridges where
  permanent : Bool
  pureResidents : Bool
  sinImpurity : Bool
  noCurse : Bool
  sinCurse : Bool
  deriving DecidableEq, Repr
structure Trial where
  resident : Bool
  impure : Bool
  sin : Bool
  cursed : Bool
  deriving DecidableEq, Repr
def bits : List Bool := [false,true]
def bundles : List Bridges := bits.flatMap fun p => bits.flatMap fun u =>
  bits.flatMap fun s => bits.flatMap fun n => bits.map fun j => ⟨p,u,s,n,j⟩
def trials : List Trial := bits.flatMap fun m => bits.flatMap fun d =>
  bits.flatMap fun a => bits.map fun c => ⟨m,d,a,c⟩
def allowed (b : Bridges) (t : Trial) : Bool :=
  (!b.permanent || t.resident) &&
  (!b.pureResidents || !t.resident || !t.impure) &&
  (!b.sinImpurity || !t.sin || t.impure) &&
  (!b.noCurse || !t.resident || !t.cursed) &&
  (!b.sinCurse || !t.sin || t.cursed)
def viable (b : Bridges) := trials.filter (allowed b)
def closes (b : Bridges) := !(viable b).isEmpty && (viable b).all (fun t => !t.sin)
def predicted (b : Bridges) := b.permanent &&
  ((b.pureResidents && b.sinImpurity) || (b.noCurse && b.sinCurse))
theorem all_bundles_nonempty : bundles.all (fun b => !(viable b).isEmpty) = true := by decide
theorem exact_two_final_order_routes : bundles.all (fun b => closes b == predicted b) = true := by decide
theorem purity_route : closes ⟨true,true,true,false,false⟩ = true := by decide
theorem curse_route : closes ⟨true,false,false,true,true⟩ = true := by decide
theorem entry_without_residence_insufficient :
  allowed ⟨false,true,true,true,true⟩ ⟨false,true,true,true⟩ = true := by decide
theorem permanent_entry_without_resident_purity_insufficient :
  allowed ⟨true,false,true,false,false⟩ ⟨true,true,true,false⟩ = true := by decide
theorem purity_without_act_scope_insufficient :
  allowed ⟨true,true,false,false,false⟩ ⟨true,false,true,false⟩ = true := by decide
theorem no_curse_without_act_scope_insufficient :
  allowed ⟨true,false,false,true,false⟩ ⟨true,false,true,false⟩ = true := by decide

theorem permanent_purity_excludes_sin {A : Type}
    (resident impure sin : A → Nat → Prop) (a : A) (start : Nat)
    (stay : ∀ t, start ≤ t → resident a t)
    (pure : ∀ t, resident a t → ¬ impure a t)
    (scope : ∀ t, sin a t → impure a t) :
    ∀ t, start ≤ t → ¬ sin a t :=
  fun t h hs => pure t (stay t h) (scope t hs)

theorem permanent_no_curse_excludes_sin {A : Type}
    (resident cursed sin : A → Nat → Prop) (a : A) (start : Nat)
    (stay : ∀ t, start ≤ t → resident a t)
    (pure : ∀ t, resident a t → ¬ cursed a t)
    (scope : ∀ t, sin a t → cursed a t) :
    ∀ t, start ≤ t → ¬ sin a t :=
  fun t h hs => pure t (stay t h) (scope t hs)

-- Possession of an attribute is not identical to its source or governing office.
inductive Agent where | source | messiah | minister | heir deriving DecidableEq, Repr
def intrinsic (x : Agent) : Bool := x == .source
def deathless (_ : Agent) : Bool := true
def ruleComingAge (x : Agent) : Bool := x == .messiah || x == .heir
theorem derived_life_compatible_with_one_source :
  intrinsic .source = true ∧ intrinsic .messiah = false ∧
  deathless .source = true ∧ deathless .messiah = true := by decide
theorem equal_life_not_equal_rule :
  deathless .minister = deathless .heir ∧ ruleComingAge .minister ≠ ruleComingAge .heir := by decide
theorem equal_attribute_not_identity :
  deathless .minister = deathless .heir ∧ Agent.minister ≠ Agent.heir := by decide
theorem unqualified_unique_possession_inconsistent {A : Type}
    (life : A → Prop) (g x : A)
    (unique : ∀ a, life a → a = g) (distinct : x ≠ g) (received : life x) : False :=
  distinct (unique x received)
theorem intrinsic_uniqueness_does_not_forbid_received_life {A : Type}
    (intrinsic life : A → Prop) (g x : A)
    (unique : ∀ a, intrinsic a → a = g) (distinct : x ≠ g) (received : life x) :
    life x ∧ ¬ intrinsic x :=
  ⟨received, fun h => distinct (unique x h)⟩

-- Peter's escape/entanglement relation does not establish entry into the
-- consummated state; the two-stage trajectory is a witness, not an identity.
structure Formation where
  escaped : Bool
  bodilyComplete : Bool
  entangledLater : Bool
  deriving DecidableEq, Repr
def provisional : Formation := ⟨true,false,true⟩
def finalState : Formation := ⟨true,true,false⟩
theorem escape_without_completion : provisional.escaped = true ∧ provisional.bodilyComplete = false := by decide
theorem escape_without_irreversibility : provisional.escaped = true ∧ provisional.entangledLater = true := by decide
theorem escape_shared_not_same_outcome :
  provisional.escaped = finalState.escaped ∧ provisional.entangledLater ≠ finalState.entangledLater := by decide
-- Compose final-order result with the independent historical-scope premise.
theorem historical_transfer_of_purity {A : Type}
    (heavenly : A → Nat → Prop) (resident impure sin : A → Nat → Prop)
    (transfer : ∀ a t, heavenly a t → resident a t)
    (pure : ∀ a t, resident a t → ¬ impure a t)
    (scope : ∀ a t, sin a t → impure a t) :
    ∀ a t, heavenly a t → ¬ sin a t :=
  fun a t h hs => pure a t (transfer a t h) (scope a t hs)

def signature := bundles.map (fun b =>
  (trials.map fun t => if allowed b t then 1 else 0).foldl (fun n bit => n*2+bit) 0)
def counts := bundles.map (fun b => (viable b).length)
theorem exact_signature : signature = [65535, 56797, 65450, 56712, 53199, 52685, 53130, 52616, 65520, 56784, 65440, 56704, 53184, 52672, 53120, 52608, 255, 221, 170, 136, 207, 205, 138, 136, 240, 208, 160, 128, 192, 192, 128, 128] := by decide
theorem exact_counts : counts = [16, 12, 12, 8, 12, 10, 9, 7, 12, 9, 10, 7, 8, 7, 7, 6, 8, 6, 4, 2, 6, 5, 3, 2, 4, 3, 2, 1, 2, 2, 1, 1] := by decide
#eval signature
#eval counts
#print axioms exact_two_final_order_routes
#print axioms permanent_purity_excludes_sin
#print axioms historical_transfer_of_purity
end ScriptureLean.DivineGlory
