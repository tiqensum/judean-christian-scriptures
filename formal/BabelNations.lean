import Init
namespace BabelNations
-- The object of Noah's quoted speech, not a claim about hereditary moral status.
inductive Lineage where | canaan | cush | mizraim | put | shem | japheth deriving DecidableEq
def namedInCurse (l : Lineage) : Prop := l = .canaan
def hamLine (l : Lineage) : Prop := l = .canaan ∨ l = .cush ∨ l = .mizraim ∨ l = .put
theorem named_scope : namedInCurse .canaan := rfl
theorem not_all_ham_line_named : ¬ (∀ l, hamLine l → namedInCurse l) := by
  intro h
  have e := h .cush (Or.inr (Or.inl rfl))
  cases e
theorem named_curse_not_personal_guilt :
    ¬ (∀ named guilty : Prop, named → guilty) := by
  intro h; exact h True False trivial

-- A purpose can be thwarted by removing a condition of collaboration.
def canContinue (sharedLanguage alternateChannel : Bool) : Bool :=
  sharedLanguage || alternateChannel
theorem shared_channel_supports_collaboration : canContinue true false = true := by decide
theorem disruption_blocks_without_alternate : canContinue false false = false := by decide
theorem language_diversity_not_universal_barrier : canContinue false true = true := by decide
inductive Phase where | before | after deriving DecidableEq
def enabled (p : Phase) : Prop := p = .before
theorem initial_capacity_not_unconditional :
    enabled .before ∧ ¬ (∀ p, enabled p) := by
  constructor
  · rfl
  · intro h; have e := h .after; cases e

-- Different native languages and comprehension can coexist.
inductive People where | a | b deriving DecidableEq
inductive Tongue where | x | y deriving DecidableEq
def native : People → Tongue | .a => .x | .b => .y
def heard : People → Tongue := native
def comprehends (p : People) : Prop := heard p = native p
theorem comprehension_with_distinct_native_tongues :
    (∀ p, comprehends p) ∧ native .a ≠ native .b := by
  constructor
  · intro p; rfl
  · intro h; cases h

-- The source of the name distinguishes two otherwise similar ambitions.
inductive NameSource where | self | bestowed deriving DecidableEq
def babelSource := NameSource.self
def abramSource := NameSource.bestowed
theorem different_source_of_name : babelSource ≠ abramSource := by decide
inductive Family where | selected | other deriving DecidableEq
def chosen (f : Family) : Prop := f = .selected
def namedInBlessingScope (_ : Family) : Prop := True
theorem election_and_wide_scope_compatible :
    chosen .selected ∧ (∀ f, namedInBlessingScope f) := by
  exact ⟨rfl, fun _ => trivial⟩
theorem scope_not_same_as_election :
    ¬ (∀ f, namedInBlessingScope f → chosen f) := by
  intro h; have e := h .other trivial; cases e
theorem promise_scope_not_individual_outcome :
    ¬ (∀ scope actual : Prop, scope → actual) := by
  intro h; exact h True False trivial
end BabelNations
