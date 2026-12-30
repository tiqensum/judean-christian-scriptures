import ScriptureLean.Studies.Genesis.InheritanceLifeJudgment

/-!
# Accountability, summons, verdict and transformation.
These are constraint tests, not axioms of biblical semantics. The focal dead
person is stipulated outside explicit revelation; no assumption about their fate.
-/
namespace ScriptureLean.AccountabilityJudgment

structure ScopeBridge where
  allDeadInTombs : Bool
  raisedRequiresAccountable : Bool
  accountabilityRequiresExplicit : Bool
  deriving DecidableEq, Repr

structure ScopeTrial where
  tombDomain : Bool
  raised : Bool
  accountable : Bool
  deriving DecidableEq, Repr

-- John 5:28-29 anchor: tomb-domain membership entails emergence;
-- the three extra bridges are independently switchable.
def scopeAllowed (b : ScopeBridge) (t : ScopeTrial) : Bool :=
  (!t.tombDomain || t.raised) &&
  (!b.allDeadInTombs || t.tombDomain) &&
  (!b.raisedRequiresAccountable || !t.raised || t.accountable) &&
  (!b.accountabilityRequiresExplicit || !t.accountable)

def bits : List Bool := [false,true]
def scopeBridges : List ScopeBridge := bits.flatMap fun u => bits.flatMap fun a => bits.map fun k => ⟨u,a,k⟩
def scopeTrials : List ScopeTrial := bits.flatMap fun t => bits.flatMap fun r => bits.map fun a => ⟨t,r,a⟩
def scopeViable (b : ScopeBridge) := scopeTrials.filter (scopeAllowed b)
def scopeConflict (b : ScopeBridge) := (scopeViable b).isEmpty

theorem scope_bridge_count : scopeBridges.length = 8 := by decide
theorem scope_trial_count : scopeTrials.length = 8 := by decide
theorem exact_scope_conflict :
    scopeBridges.all (fun b => scopeConflict b ==
      (b.allDeadInTombs && b.raisedRequiresAccountable && b.accountabilityRequiresExplicit)) = true := by decide
theorem narrow_domain_countermodel :
    scopeAllowed ⟨false,true,true⟩ ⟨false,false,false⟩ = true := by decide
theorem raising_without_accountability_countermodel :
    scopeAllowed ⟨true,false,true⟩ ⟨true,true,false⟩ = true := by decide
theorem broader_accountability_countermodel :
    scopeAllowed ⟨true,true,false⟩ ⟨true,true,true⟩ = true := by decide

theorem scope_incompatibility {Person : Type} (dead tomb raised accountable explicit : Person → Prop)
    (covers : ∀ x, dead x → tomb x) (john : ∀ x, tomb x → raised x)
    (restriction : ∀ x, raised x → accountable x)
    (threshold : ∀ x, accountable x → explicit x)
    (x : Person) (hd : dead x) (hn : ¬ explicit x) : False :=
  hn (threshold x (restriction x (john x (covers x hd))))

-- Knowledge can aggravate guilt without being necessary for every penalty.
structure Response where
  knows : Bool
  wrong : Bool
  penalty : Nat
  deriving DecidableEq, Repr

def lukeControl (r : Response) : Bool :=
  if r.wrong then (if r.knows then r.penalty == 2 else r.penalty == 1) else r.penalty == 0

theorem ignorance_not_no_penalty :
    lukeControl ⟨false,true,1⟩ = true := by decide
theorem knowledge_aggravates_penalty :
    lukeControl ⟨true,true,2⟩ = true ∧ lukeControl ⟨false,true,1⟩ = true ∧ 1 < (2 : Nat) := by decide
theorem knowledge_not_sufficient_for_penalty :
    lukeControl ⟨true,false,0⟩ = true := by decide

-- "No krisis" can denote no adverse verdict, not necessarily no appearance.
structure Hearing where
  believer : Bool
  appears : Bool
  adverse : Bool
  deriving DecidableEq, Repr
def tribunal (h : Hearing) := !h.believer || h.appears
def noAdverse (h : Hearing) := !h.believer || !h.adverse
def noAppearance (h : Hearing) := !h.believer || !h.appears
theorem adverse_reading_compatible :
    tribunal ⟨true,true,false⟩ = true ∧ noAdverse ⟨true,true,false⟩ = true := by decide
theorem no_appearance_reading_conflict (h : Hearing) (hb : h.believer = true)
    (ht : tribunal h = true) (hn : noAppearance h = true) : False := by
  cases h with
  | mk b p a => cases b <;> cases p <;> simp_all [tribunal, noAppearance]

-- Time variables represent event ranks, not an inferred calendar.
-- Completed incorruption at raising entails grant no later than that raising.
theorem strict_staging_conflicts_same_event (raising verdict grant : Nat)
    (hv : raising < verdict) (hg : verdict < grant) (hi : grant ≤ raising) : False :=
  (Nat.not_lt_of_ge hi) (Nat.lt_trans hv hg)
theorem simultaneous_verdict_grant_possible :
    ∃ r v g : Nat, r = v ∧ v = g ∧ g ≤ r := ⟨0,0,0,rfl,rfl,Nat.le_refl 0⟩
theorem prior_verdict_possible :
    ∃ r v g : Nat, v < r ∧ g = r ∧ g ≤ r := ⟨1,0,1,by decide,rfl,by decide⟩
theorem phased_event_possible :
    ∃ emergence verdict grant completed : Nat,
      emergence < verdict ∧ verdict < grant ∧ grant ≤ completed ∧ emergence < completed :=
    ⟨0,1,2,2,by decide,by decide,by decide,by decide⟩

-- "Many" never logically entails "not all" merely from plurality.
theorem plurality_compatible_with_all :
    ∃ xs : List Bool, 2 ≤ xs.length ∧ xs.all id = true := ⟨[true,true],by decide,by decide⟩
theorem plurality_compatible_with_subset :
    ∃ xs : List Bool, 2 ≤ (xs.filter id).length ∧ xs.all id = false :=
    ⟨[true,true,false],by decide,by decide⟩

end ScriptureLean.AccountabilityJudgment
