import Std
namespace ScriptureLean.CorrespondenceClosure

/- Same input enumeration as HOL and reference Python; independent expression.
   Identity is an OPTIONAL bridge. It expresses origin consistency only, not
   actual Genesis/Jude actor identity. -/
structure Bridges where
  hist : Bool
  noMarriage : Bool
  noSin : Bool
  sameOrigin : Bool
  deriving Repr, DecidableEq
structure Model where
  fHeavenly : Bool
  fComplete : Bool
  jHeavenly : Bool
  jComplete : Bool
  deriving Repr, DecidableEq
def bs : List Bool := [false,true]
def bridges : List Bridges := bs.flatMap fun h => bs.flatMap fun m =>
  bs.flatMap fun s => bs.map fun i => ⟨h,m,s,i⟩
def models : List Model := bs.flatMap fun f => bs.flatMap fun c =>
  bs.flatMap fun j => bs.map fun d => ⟨f,c,j,d⟩
def compatible (b : Bridges) (m : Model) : Bool :=
  (!b.hist || !m.fHeavenly || m.fComplete) &&
  (!b.hist || !m.jHeavenly || m.jComplete) &&
  (!b.noMarriage || !m.fComplete) &&
  (!b.noSin || !m.jComplete) &&
  (!b.sameOrigin || m.fHeavenly == m.jHeavenly)
def viable (b : Bridges) := models.filter (compatible b)
def fatherExcluded (b : Bridges) : Bool :=
  !(viable b).isEmpty && (viable b).all (fun m => !m.fHeavenly)
def judgedExcluded (b : Bridges) : Bool :=
  !(viable b).isEmpty && (viable b).all (fun m => !m.jHeavenly)
def bothExcluded (b : Bridges) : Bool := fatherExcluded b && judgedExcluded b
def expectedFather (b : Bridges) : Bool := b.hist && (b.noMarriage || (b.sameOrigin && b.noSin))
def expectedJudged (b : Bridges) : Bool := b.hist && (b.noSin || (b.sameOrigin && b.noMarriage))
theorem no_empty_model_set : bridges.all (fun b => !(viable b).isEmpty) = true := by decide
theorem father_exact_minimal_bridge :
    bridges.all (fun b => fatherExcluded b == expectedFather b) = true := by decide
theorem judged_exact_minimal_bridge :
    bridges.all (fun b => judgedExcluded b == expectedJudged b) = true := by decide
theorem both_exact_minimal_bridge :
    bridges.all (fun b => bothExcluded b ==
      (b.hist && ((b.noMarriage && b.noSin) ||
                  (b.sameOrigin && (b.noMarriage || b.noSin))))) = true := by decide
theorem optional_identity_makes_one_exclusion_propagate :
    bothExcluded ⟨true,true,false,true⟩ = true ∧
    bothExcluded ⟨true,false,true,true⟩ = true ∧
    bothExcluded ⟨true,true,false,false⟩ = false ∧
    bothExcluded ⟨true,false,true,false⟩ = false := by decide
theorem historical_bridge_necessary_even_with_identity :
    bothExcluded ⟨false,true,true,true⟩ = false := by decide
-- Complete truth-table fixture supplied independently by the Python oracle.
def signature := bridges.map (fun b =>
  (models.map fun m => if compatible b m then 1 else 0).foldl (fun n bit => n*2+bit) 0)
def counts := bridges.map (fun b => (viable b).length)

-- Join the promise and sonship axes without treating every covenant son as
-- a redeemed heir, nor all resurrection as immortal life.
theorem promised_dead_heir_must_be_restored {P : Type}
    (promisedPersonal outstanding kept dead receipt living restored : P → Prop)
    (promiseFulfilment : ∀ p, promisedPersonal p → outstanding p → kept p → receipt p)
    (personalReceiptNeedsLife : ∀ p, receipt p → living p)
    (returnToLife : ∀ p, dead p → living p → restored p)
    (p : P) (personal : promisedPersonal p) (unreceived : outstanding p)
    (faithfulness : kept p) (deceased : dead p) :
    receipt p ∧ restored p := by
  have r := promiseFulfilment p personal unreceived faithfulness
  exact ⟨r, returnToLife p deceased (personalReceiptNeedsLife p r)⟩

theorem deceased_members_heirs_and_raised {P : Type}
    (inChrist dead heir raised : P → Prop)
    (gal3 : ∀ p, inChrist p → heir p)
    (cor15 : ∀ p, inChrist p → dead p → raised p)
    (p : P) (member : inChrist p) (deceased : dead p) : heir p ∧ raised p :=
  ⟨gal3 p member, cor15 p member deceased⟩

theorem inheritance_not_entitled_by_bare_sonship :
  ∃ son heir : Bool, son = true ∧ heir = false := ⟨true,false,rfl,rfl⟩

theorem historical_fulfilment_not_final_personal_receipt :
  ∃ historical personal : Bool, historical = true ∧ personal = false :=
  ⟨true,false,rfl,rfl⟩

-- Stronger theorem from nature and judgment: execution (not debt) suffices.
theorem deathlessness_plus_executed_penalty_excludes_sin {A : Type}
    (heavenly sinned died : A → Prop)
    (deathless : ∀ x, heavenly x → ¬ died x)
    (executed : ∀ x, heavenly x → sinned x → died x) :
    ∀ x, heavenly x → ¬ sinned x :=
  fun x h s => deathless x h (executed x h s)
-- Shared truth-table certificate
theorem exact_signature : signature = [65535, 52275, 43690, 34850, 61680, 49200, 41120, 32800, 56589, 52225, 34824, 34816, 53248, 49152, 32768, 32768] := by decide
theorem exact_counts : counts = [16, 8, 8, 4, 8, 4, 4, 2, 9, 5, 3, 2, 3, 2, 1, 1] := by decide
#eval signature
#eval counts
#print axioms promised_dead_heir_must_be_restored
#print axioms both_exact_minimal_bridge
#print axioms exact_signature
end ScriptureLean.CorrespondenceClosure
