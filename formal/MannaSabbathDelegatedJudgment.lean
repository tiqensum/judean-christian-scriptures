import Std

namespace ScriptureLean.Exodus.MannaSabbathDelegatedJudgment

/-- Ex 16:4–5, 22–29: day-specific provision, in omers per person. -/
inductive Day where | ordinary | sixth | seventh
  deriving DecidableEq, Repr

def field (d : Day) : Nat := match d with
  | .ordinary => 1 | .sixth => 2 | .seventh => 0

def carry (d : Day) : Nat := match d with
  | .ordinary => 0 | .sixth => 1 | .seventh => 0

def allocation (d : Day) (people : Nat) := field d * people

theorem ordinary_daily (n : Nat) : allocation .ordinary n = n := by
  simp [allocation, field]
theorem sixth_double (n : Nat) : allocation .sixth n = 2 * n := rfl
theorem seventh_no_field (n : Nat) : allocation .seventh n = 0 := by
  simp [allocation, field]
theorem sixth_and_seventh_supply (n : Nat) :
    allocation .sixth n + allocation .seventh n = n + n := by
  simp [allocation, field, Nat.two_mul]
theorem sixth_carry_per_person : carry .sixth = 1 := rfl
theorem daily_no_carry : carry .ordinary = 0 := rfl
theorem seventh_no_carry : carry .seventh = 0 := rfl
theorem allocation_additive (d : Day) (a b : Nat) :
    allocation d (a+b) = allocation d a + allocation d b := by
  simp [allocation, Nat.mul_add]

/-- Ex 16:20,24,32–34: the observed ordinary and sixth-day outcomes,
    with a separate memorial instruction. No general spoilage law. -/
inductive Keeping where | ordinaryOvernight | sixthOvernight | memorial
  deriving DecidableEq
inductive Outcome where | spoiled | preserved | preservationCommand
  deriving DecidableEq
def keepingOutcome : Keeping → Outcome
  | .ordinaryOvernight => .spoiled
  | .sixthOvernight => .preserved
  | .memorial => .preservationCommand
theorem ordinary_spoiled : keepingOutcome .ordinaryOvernight = .spoiled := rfl
theorem sixth_preserved : keepingOutcome .sixthOvernight = .preserved := rfl
theorem memorial_separate : keepingOutcome .memorial ≠ .spoiled ∧ keepingOutcome .memorial ≠ .preserved := by decide

/-- Ex 16:4 versus 17:2,7: same testing root, opposite directed relation. -/
inductive Actor where | yhwh | israel deriving DecidableEq
structure Test where
  tester : Actor
  tested : Actor
  deriving DecidableEq
def mannaTest : Test := ⟨.yhwh, .israel⟩
def massahTest : Test := ⟨.israel, .yhwh⟩
theorem directed_tests_distinct : mannaTest ≠ massahTest := by decide
theorem tester_reverses : mannaTest.tester = massahTest.tested := rfl
theorem tested_reverses : mannaTest.tested = massahTest.tester := rfl

/-- Ex 17:11–12: episode-specific correlation and support.
    These observations do not assert a general causal mechanism. -/
inductive Hands where | raised | lowered deriving DecidableEq
inductive Prevails where | israel | amalek deriving DecidableEq
def observed : Hands → Prevails | .raised => .israel | .lowered => .amalek
theorem raised_observation : observed .raised = .israel := rfl
theorem lowered_observation : observed .lowered = .amalek := rfl
def supported (aaron hur : Bool) := aaron && hur
theorem both_support : supported true true = true := rfl
theorem one_support_not_both (b : Bool) :
    supported false b = false ∧ supported b false = false := by cases b <;> decide

/-- Ex 18:20–23: council is scoped by teaching, qualifications and divine condition.
    Qualification follows Hebrew wording; Greek divergences remain separate. -/
structure Qualifications where
  capable : Bool
  fearsGod : Bool
  truthful : Bool
  hatesProfit : Bool
  deriving DecidableEq
def qualified (q : Qualifications) :=
  q.capable && q.fearsGod && q.truthful && q.hatesProfit
theorem all_qualifications (q : Qualifications) :
    qualified q = true ↔ q.capable = true ∧ q.fearsGod = true ∧
      q.truthful = true ∧ q.hatesProfit = true := by
  cases q with | mk a b c d => cases a <;> cases b <;> cases c <;> cases d <;> decide
theorem capability_alone_insufficient : qualified ⟨true,false,false,false⟩ = false := rfl
theorem truth_without_integrity_insufficient : qualified ⟨true,true,true,false⟩ = false := rfl
def appointment (q : Qualifications) (taught divineCondition : Bool) :=
  qualified q && taught && divineCondition
theorem appointment_requires_teaching (q : Qualifications) :
    appointment q false true = false := by simp [appointment]
theorem appointment_requires_condition (q : Qualifications) (t : Bool) :
    appointment q t false = false := by simp [appointment]
theorem appointment_requires_qualification (q : Qualifications) (t d : Bool)
    (h : appointment q t d = true) : qualified q = true := by
  unfold appointment at h
  cases hq : qualified q <;> simp [hq] at h ⊢

/-- Preserve the lexical difference between the counsel (great) and
    implementation (hard). An unresolved category escalates, not self-certifies. -/
inductive CaseKind where | small | great | hard | unresolved deriving DecidableEq
inductive Route where | localJudge | moses deriving DecidableEq
def route : CaseKind → Route
  | .small => .localJudge
  | _ => .moses
theorem small_local : route .small = .localJudge := rfl
theorem great_counsel_escalates : route .great = .moses := rfl
theorem hard_implementation_escalates : route .hard = .moses := rfl
theorem great_hard_distinct : CaseKind.great ≠ CaseKind.hard := by decide
theorem unresolved_escalates : route .unresolved = .moses := rfl

/-- Abstract load model illustrating 18:18,22, not historical case counts. -/
def aloneLoad (localCases hardCases : Nat) := localCases + hardCases
def delegatedLoad (_localCases hardCases : Nat) := hardCases
theorem delegation_never_increases (l h : Nat) : delegatedLoad l h ≤ aloneLoad l h := by
  unfold delegatedLoad aloneLoad
  omega
theorem delegation_strict_with_local (l h : Nat) (pos : 0 < l) :
    delegatedLoad l h < aloneLoad l h := by
  unfold delegatedLoad aloneLoad
  omega
theorem hard_cases_retained (h : Nat) : delegatedLoad 0 h = aloneLoad 0 h := by
  simp [delegatedLoad, aloneLoad]
theorem capacity_restored (l h c : Nat) (aloneOver : c < aloneLoad l h)
    (hardFits : h ≤ c) : delegatedLoad l h ≤ c ∧ c < aloneLoad l h :=
  ⟨hardFits, aloneOver⟩

end ScriptureLean.Exodus.MannaSabbathDelegatedJudgment
