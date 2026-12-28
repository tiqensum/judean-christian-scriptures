import Std

namespace ScriptureLean.CanonicalSpine
/- Hypothesis-first constructive structure. The semantic premises below are
   arguments of proofs, not proof of their interpretation from lexical strings.
   The graph is a research-dependency DAG, not a claim of logical entailment. -/

inductive Age where
  | mortalAge | appearing | reign | consummation
  deriving DecidableEq, Repr
def rank : Age → Nat
  | .mortalAge => 0 | .appearing => 1 | .reign => 2 | .consummation => 3

inductive Life where
  | dead | mortal | immortal | excluded
  deriving DecidableEq, Repr
def living : Life → Bool
  | .mortal | .immortal => true
  | _ => false

inductive Person where
  | abraham | david | christ | faithful | kingdomSubject | judged
  deriving DecidableEq, Repr

-- A finite illustrative history, not an assertion about every individual or
-- the exact sequence of judgments. Source verses license constraints;
-- assigning a representative person to a state is the candidate model.
def lifeAt : Person → Age → Life
  | .christ, _ => .immortal -- model begins after Christ's resurrection
  | .abraham, .mortalAge | .david, .mortalAge => .dead
  | .faithful, .mortalAge => .mortal
  | .abraham, _ | .david, _ | .faithful, _ => .immortal
  | .kingdomSubject, .consummation => .immortal
  | .kingdomSubject, _ => .mortal
  | .judged, .mortalAge => .dead
  | .judged, .appearing => .mortal
  | .judged, _ => .excluded

def belongs : Person → Bool
  | .abraham | .david | .faithful => true
  | _ => false
def heir : Person → Bool
  | .christ => true
  | p => belongs p

-- Candidate: promise-title is not identical to final personal receipt.
def received (p : Person) (a : Age) : Bool :=
  heir p && decide (rank a >= 2) && living (lifeAt p a)
def persons : List Person :=
  [.abraham,.david,.christ,.faithful,.kingdomSubject,.judged]
def ages : List Age := [.mortalAge,.appearing,.reign,.consummation]

def witnessChecks : List (String × Bool) := [
  ("Christ firstfruits", lifeAt .christ .mortalAge == .immortal),
  ("Abraham dies before consummated inheritance", lifeAt .abraham .mortalAge == .dead && heir .abraham && !received .abraham .mortalAge),
  ("David dead in pre-appearing witness", lifeAt .david .mortalAge == .dead),
  ("heirship before reception", heir .faithful && !received .faithful .mortalAge),
  ("faithful receive as risen heirs", lifeAt .faithful .reign == .immortal && received .faithful .reign),
  ("Abraham receives as living heir", received .abraham .reign && living (lifeAt .abraham .reign)),
  ("David receives as living heir", received .david .reign && living (lifeAt .david .reign)),
  ("receipt implies life in this witness", persons.all (fun p => ages.all (fun a => !received p a || living (lifeAt p a)))),
  ("some raised are not immortal", lifeAt .judged .appearing == .mortal),
  ("immortal heirs and mortal subjects can coexist", lifeAt .faithful .reign == .immortal && lifeAt .kingdomSubject .reign == .mortal),
  ("consummation has no living mortal", persons.all (fun p => lifeAt p .consummation != .mortal)),
  ("appearing, reign, consummation ordered", decide (rank .appearing < rank .reign) && decide (rank .reign < rank .consummation))
]
#guard witnessChecks.all Prod.snd
theorem constructive_history_exists : ∃ f : Person → Age → Life,
    f .abraham .mortalAge = .dead ∧ f .abraham .reign = .immortal ∧
    f .faithful .reign = .immortal ∧ f .kingdomSubject .reign = .mortal ∧
    (∀ p, f p .consummation ≠ .mortal) := by
  refine ⟨lifeAt, rfl, rfl, rfl, rfl, ?_⟩
  intro p
  cases p <;> decide

-- Independent, general proofs: each relation depends on stated semantic
-- premises, not on the finite witness's hardcoded values.
structure CovenantRoles (P : Type) where
  seedRepresentative : P
  davidicHeir : P
  messiah : P
  risenJesus : P

theorem promises_converge {P : Type} (r : CovenantRoles P)
    (gal3 : r.seedRepresentative = r.messiah)
    (acts2 : r.davidicHeir = r.messiah)
    (ident : r.messiah = r.risenJesus) :
    r.seedRepresentative = r.risenJesus ∧ r.davidicHeir = r.risenJesus :=
  ⟨gal3.trans ident, acts2.trans ident⟩

theorem covenant_inheritance_and_life {P : Type}
    (inChrist isHeir raised : P → Prop) (laterLawAnnuls : Prop)
    (gal3 : ∀ p, inChrist p → isHeir p)
    (cor15 : ∀ p, inChrist p → raised p)
    (gal3_17 : ¬ laterLawAnnuls)
    (p : P) (h : inChrist p) :
    isHeir p ∧ raised p ∧ ¬ laterLawAnnuls :=
  ⟨gal3 p h, cor15 p h, gal3_17⟩

-- This implication is deliberately conditional: the eventual personal
-- receipt reading is additional to the text's explicit grant/nonreceipt.
theorem deceased_personal_receipt_requires_return_to_life {P : Type}
    (deadBefore aliveLater personalReceipt restored : P → Prop)
    (receiptNeedsLife : ∀ p, personalReceipt p → aliveLater p)
    (returnToLife : ∀ p, deadBefore p → aliveLater p → restored p)
    (p : P) (dead : deadBefore p) (receipt : personalReceipt p) :
    restored p :=
  returnToLife p dead (receiptNeedsLife p receipt)

theorem present_heirship_not_receipt :
    ∃ p : Person, heir p = true ∧ received p .mortalAge = false :=
  ⟨.abraham, rfl, rfl⟩

theorem resurrection_not_universal_immortality :
    ∃ p : Person, lifeAt p .mortalAge = .dead ∧
      living (lifeAt p .appearing) = true ∧ lifeAt p .appearing ≠ .immortal :=
  ⟨.judged, rfl, rfl, by decide⟩

theorem personal_immortality_not_realm_deathlessness :
    ∃ p q : Person, p ≠ q ∧ lifeAt p .reign = .immortal ∧
      lifeAt q .reign = .mortal :=
  ⟨.faithful, .kingdomSubject, by decide, rfl, rfl⟩

theorem completed_realm_no_mortal (p : Person) : lifeAt p .consummation ≠ .mortal := by
  cases p <;> decide

theorem sonship_and_completion_distinct (son complete : Person → Prop)
    (present : son .faithful) (awaiting : ¬ complete .faithful) :
    ¬ (∀ p, son p → complete p) :=
  fun h => awaiting (h .faithful present)

-- Keep non-marriage and nonsin separate; no chronology is silently inferred.
theorem marriage_excludes_heavenly_if_completed {P : Type}
    (heavenly complete married : P → Prop)
    (hist : ∀ p, heavenly p → complete p)
    (noMarriage : ∀ p, complete p → ¬ married p)
    (p : P) (m : married p) : ¬ heavenly p :=
  fun h => noMarriage p (hist p h) m

theorem sin_excludes_heavenly_if_completed {P : Type}
    (heavenly complete sinned : P → Prop)
    (hist : ∀ p, heavenly p → complete p)
    (noSin : ∀ p, complete p → ¬ sinned p)
    (p : P) (s : sinned p) : ¬ heavenly p :=
  fun h => noSin p (hist p h) s

def nodeIds : List String := ["F01", "F02", "F03", "F04", "F05", "F06", "F07", "F08", "P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08", "C01", "C02", "C03", "C04", "R01", "R02", "R03", "K01", "K02", "K03", "B01", "B02", "B03", "B04"]
def integrationEdges : List (Nat × Nat) := [(0,1), (1,2), (2,3), (2,4), (1,5), (3,6), (4,6), (5,6), (6,7), (7,8), (8,9), (9,10), (8,11), (10,11), (10,12), (10,13), (12,13), (8,14), (10,14), (12,15), (8,16), (12,16), (13,16), (3,17), (5,17), (16,17), (17,18), (11,19), (13,19), (16,19), (17,19), (8,20), (14,20), (19,20), (3,21), (18,21), (20,21), (5,22), (21,22), (16,23), (15,23), (21,23), (22,23), (23,24), (18,25), (23,25), (4,26), (5,26), (6,26), (22,27), (20,28), (21,28), (22,29), (25,29)]
def graphOrdered : Bool := integrationEdges.all (fun (a,b) => decide (a < b) && decide (b < nodeIds.length))
theorem graph_integrity : graphOrdered = true := by decide
#guard nodeIds.length = 30
#guard integrationEdges.length = 54
#eval witnessChecks.length
#eval witnessChecks.filter (fun p => !p.2)
#print axioms constructive_history_exists
#print axioms promises_converge
#print axioms deceased_personal_receipt_requires_return_to_life
#print axioms graph_integrity
end ScriptureLean.CanonicalSpine
