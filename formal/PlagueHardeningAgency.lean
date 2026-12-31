import Std

/- Checkpoint 058. Hebrew narrative subject, root and discourse mode are
distinct observations. The trace does not assign an unexpressed causal agent. -/
namespace ScriptureLean.Exodus.PlagueHardeningAgency

inductive Root where | chazaq | kabed | qashah
  deriving DecidableEq, Repr
inductive Subject where | yhwh | pharaoh | heart
  deriving DecidableEq, Repr
inductive Mode where | prediction | narration | reportedState
  deriving DecidableEq, Repr
inductive Stem where | qal | piel | hiphil | adjectival
  deriving DecidableEq, Repr
structure Event where
  chapter : Nat
  verse : Nat
  root : Root
  subject : Subject
  mode : Mode
  stem : Stem
  deriving DecidableEq, Repr

def trace : List Event := [
  ⟨4,21,.chazaq,.yhwh,.prediction,.piel⟩,
  ⟨7,3,.qashah,.yhwh,.prediction,.hiphil⟩,
  ⟨7,13,.chazaq,.heart,.narration,.qal⟩,
  ⟨7,14,.kabed,.heart,.reportedState,.adjectival⟩,
  ⟨7,22,.chazaq,.heart,.narration,.qal⟩,
  ⟨8,11,.kabed,.pharaoh,.narration,.hiphil⟩,
  ⟨8,15,.chazaq,.heart,.narration,.qal⟩,
  ⟨8,28,.kabed,.pharaoh,.narration,.hiphil⟩,
  ⟨9,7,.kabed,.heart,.narration,.qal⟩,
  ⟨9,12,.chazaq,.yhwh,.narration,.piel⟩,
  ⟨9,34,.kabed,.pharaoh,.narration,.hiphil⟩,
  ⟨9,35,.chazaq,.heart,.narration,.qal⟩]

def Event.reference (e : Event) : Nat × Nat := (e.chapter,e.verse)
def refs (es : List Event) := es.map Event.reference
def bySubject (s : Subject) := trace.filter (fun e => e.subject == s)
def narrated (s : Subject) := (bySubject s).filter (fun e => e.mode == .narration)
def predicted := trace.filter (fun e => e.mode == .prediction)
def before (a b : Nat × Nat) : Bool :=
  a.1 < b.1 || (a.1 == b.1 && a.2 < b.2)

theorem trace_count : trace.length = 12 := by decide
theorem roots_distinct : Root.chazaq ≠ .kabed ∧ Root.kabed ≠ .qashah ∧ Root.chazaq ≠ .qashah := by decide
theorem prediction_references : refs predicted = [(4,21),(7,3)] := by decide
theorem prediction_divine : predicted.all (fun e => e.subject == .yhwh) = true := by decide
theorem divine_narration_references : refs (narrated .yhwh) = [(9,12)] := by decide
theorem first_divine_narration : (refs (narrated .yhwh)).head? = some (9,12) := by decide
theorem pharaoh_narration_references : refs (narrated .pharaoh) = [(8,11),(8,28),(9,34)] := by decide
theorem heart_narration_references : refs (narrated .heart) = [(7,13),(7,22),(8,15),(9,7),(9,35)] := by decide
theorem heart_state_reference : refs (trace.filter (fun e => e.mode == .reportedState)) = [(7,14)] := by decide
theorem prior_self_hardening :
    (refs (narrated .pharaoh)).filter (fun r => before r (9,12)) = [(8,11),(8,28)] := by decide
theorem subsequent_self_hardening :
    (refs (narrated .pharaoh)).filter (before (9,12)) = [(9,34)] := by decide
theorem prior_voiced_refusal : before (5,2) (7,3) && before (5,2) (9,12) = true := by decide
theorem chazaq_not_single_subject :
    (trace.filter (fun e => e.root == .chazaq)).any (fun e => e.subject == .heart) = true ∧
    (trace.filter (fun e => e.root == .chazaq)).any (fun e => e.subject == .yhwh) = true := by decide
theorem kabed_not_single_subject :
    (trace.filter (fun e => e.root == .kabed)).any (fun e => e.subject == .heart) = true ∧
    (trace.filter (fun e => e.root == .kabed)).any (fun e => e.subject == .pharaoh) = true := by decide
theorem qashah_prediction_only :
    refs (trace.filter (fun e => e.root == .qashah)) = [(7,3)] := by decide
theorem pharaoh_kabed_hiphil :
    (narrated .pharaoh).all (fun e => e.root == .kabed && e.stem == .hiphil) = true := by decide
theorem heart_narration_qal :
    (narrated .heart).all (fun e => e.stem == .qal) = true := by decide

/- An intransitive subject does not identify hidden causation. Two
assignments yield the same grammatical observation. -/
inductive Cause where | divine | human | other
  deriving DecidableEq, Repr
structure Interpretation where
  observed : Event
  inferredCause : Cause
  deriving DecidableEq
def heartEvent : Event := ⟨7,13,.chazaq,.heart,.narration,.qal⟩
theorem subject_does_not_determine_cause :
    ∃ a b : Interpretation, a.observed = heartEvent ∧ b.observed = heartEvent ∧
      a.inferredCause ≠ b.inferredCause := by
  exact ⟨⟨heartEvent,.divine⟩,⟨heartEvent,.human⟩,rfl,rfl,by decide⟩

/- Exodus 9:19–21 distinguishes the response of servants to a warning.
The conditional is bounded to those exposed in the field. -/
inductive Response where | sheltered | remainedInField
  deriving DecidableEq, Repr
def exposed (r : Response) : Bool := r == .remainedInField
theorem sheltered_not_exposed : exposed .sheltered = false := by decide
theorem remaining_exposed : exposed .remainedInField = true := by decide
theorem heterogeneous_response : ∃ r s : Response, exposed r ≠ exposed s :=
  ⟨.sheltered,.remainedInField,by decide⟩

def confessionRef : Nat × Nat := (9,27)
def renewedSinRef : Nat × Nat := (9,34)
def renewedRefusalRef : Nat × Nat := (9,35)
theorem confession_precedes_renewed_sin : before confessionRef renewedSinRef = true := by decide
theorem renewed_sin_precedes_refusal : before renewedSinRef renewedRefusalRef = true := by decide

end ScriptureLean.Exodus.PlagueHardeningAgency
