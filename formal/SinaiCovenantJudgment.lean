import Std

namespace ScriptureLean.Exodus.SinaiCovenantJudgment

/-- Ex 19:4–8: prior deliverance, conditional covenant language,
    and the narrated response are independently represented. -/
structure CovenantState where
  delivered : Bool
  hears : Bool
  keeps : Bool
  pledged : Bool
  deriving DecidableEq

def meetsCondition (s : CovenantState) := s.hears && s.keeps

theorem condition_requires_both (s : CovenantState) :
    meetsCondition s = true ↔ s.hears = true ∧ s.keeps = true := by
  simp [meetsCondition]
theorem prior_deliverance_not_sufficient :
    meetsCondition ⟨true,false,false,false⟩ = false := rfl
theorem pledge_not_performance :
    meetsCondition ⟨true,true,false,true⟩ = false := rfl
theorem same_pledge_different_truth :
    (⟨true,true,true,true⟩ : CovenantState).pledged =
      (⟨true,true,false,true⟩ : CovenantState).pledged ∧
    meetsCondition ⟨true,true,true,true⟩ ≠ meetsCondition ⟨true,true,false,true⟩ := by decide

/-- Ex 19:5–6: universal possession and distinct assigned role are compatible.
    Scope is descriptive of the covenant address, not a theory of individual salvation. -/
inductive Group where | israel | other deriving DecidableEq
def belongs (_ : Group) := true
def addressedRole : Group → Bool | .israel => true | .other => false
theorem possession_both : belongs .israel = true ∧ belongs .other = true := by decide
theorem distinct_address : addressedRole .israel ≠ addressedRole .other := by decide
theorem role_with_universal_possession (g : Group) :
    addressedRole g = true → belongs g = true := by intro _; rfl

/-- Ex 19:12,20–24: access under the renewed warning at Sinai.
    The horn/departure variant at 19:13 is deliberately not harmonized. -/
inductive Person where | moses | aaron | priest | people deriving DecidableEq
def summoned : Person → Bool
  | .moses => true | .aaron => true | _ => false
def sanctificationRequired : Person → Bool
  | .priest => true | .people => true | _ => false
theorem moses_summoned : summoned .moses = true := rfl
theorem aaron_summoned : summoned .aaron = true := rfl
theorem priests_not_permitted_to_break_through : summoned .priest = false := rfl
theorem people_not_permitted_to_break_through : summoned .people = false := rfl
theorem priest_sanctification_not_identical_to_access :
    sanctificationRequired .priest = true ∧ summoned .priest = false := by decide

/-- Ex 20:19–20: the people's death fear and the stated purpose of fear
    are distinguished by objects and context, not an absolute lexical split. -/
inductive FearContext where | fearOfDeath | fearOfGod deriving DecidableEq
inductive Response where | reassure | deterSin deriving DecidableEq
def response : FearContext → Response
  | .fearOfDeath => .reassure | .fearOfGod => .deterSin
theorem reassurance_context : response .fearOfDeath = .reassure := rfl
theorem deterrence_context : response .fearOfGod = .deterSin := rfl
theorem objectives_distinct : response .fearOfDeath ≠ response .fearOfGod := by decide

/-- Ex 20:8–11: the commanded rest includes people and livestock under the
    addressed household's authority, not only the addressee. -/
inductive Household where | self | son | daughter | maleServant | femaleServant | livestock | sojourner
  deriving DecidableEq
def restRequired (_ : Household) := true
theorem household_rest_all (h : Household) : restRequired h = true := rfl
theorem servants_included : restRequired .maleServant = true ∧ restRequired .femaleServant = true := by decide
theorem sojourner_included : restRequired .sojourner = true := rfl

/-- Ex 21:2–11,26–27: distinct named release provisions. No claim about
    the voluntariness of an enslaved person's constrained choice. -/
inductive ReleaseTrigger where | seventhYear | unmetThree | eyeDestroyed | toothLost | other
  deriving DecidableEq
def namedRelease : ReleaseTrigger → Bool
  | .seventhYear | .unmetThree | .eyeDestroyed | .toothLost => true
  | .other => false
theorem seventh_release : namedRelease .seventhYear = true := rfl
theorem unmet_three_release : namedRelease .unmetThree = true := rfl
theorem eye_release : namedRelease .eyeDestroyed = true := rfl
theorem tooth_release : namedRelease .toothLost = true := rfl
theorem injury_release_distinct_from_year : ReleaseTrigger.eyeDestroyed ≠ ReleaseTrigger.seventhYear := by decide

/-- Ex 21:12–14,18–19: distinguish deliberate treachery, unintended
    killing and nonfatal injury recovery in the named fact patterns. -/
inductive InjuryCase where | premeditatedFatal | unintendedFatal | recoveredNonfatal
  deriving DecidableEq
inductive Disposition where | capital | refuge | lostTimeAndHealing
  deriving DecidableEq
def disposition : InjuryCase → Disposition
  | .premeditatedFatal => .capital
  | .unintendedFatal => .refuge
  | .recoveredNonfatal => .lostTimeAndHealing
theorem intent_changes_disposition :
    disposition .premeditatedFatal ≠ disposition .unintendedFatal := by decide
theorem unintended_refuge : disposition .unintendedFatal = .refuge := rfl
theorem recovery_compensation : disposition .recoveredNonfatal = .lostTimeAndHealing := rfl

/-- Ex 21:22–23: Hebrew harm branch and Swete formation branch are
    independent witness predicates; no equivalence asserted. -/
inductive Penalty where | fine | proportional deriving DecidableEq
def hebrewBranch (harm : Bool) : Penalty := if harm then .proportional else .fine
def sweteBranch (formed : Bool) : Penalty := if formed then .proportional else .fine
theorem hb_no_harm : hebrewBranch false = .fine := rfl
theorem hb_harm : hebrewBranch true = .proportional := rfl
theorem swete_unformed : sweteBranch false = .fine := rfl
theorem swete_formed : sweteBranch true = .proportional := rfl
theorem predicates_not_interchangeable :
    hebrewBranch true ≠ sweteBranch false ∧ hebrewBranch false ≠ sweteBranch true := by decide

/-- Ex 21:28–32,35–36: distinguish the stated prior-danger warning
    and failure to restrain from the generic goring or property case.
    False means an unmet model premise, not adjudication of every case. -/
def aggravated (priorDanger warned restrained : Bool) := priorDanger && warned && !restrained
theorem warned_unrestrained : aggravated true true false = true := rfl
theorem restraint_breaks_condition (p w : Bool) : aggravated p w true = false := by simp [aggravated]
theorem missing_warning_breaks_condition (p r : Bool) : aggravated p false r = false := by simp [aggravated]
theorem no_prior_danger_breaks_condition (w r : Bool) : aggravated false w r = false := by simp [aggravated]
inductive OwnerOutcome where | clearInNamedCase | deathSubjectToRansom | splitValue | replaceOx
  deriving DecidableEq
def fatalOxOwner (aggravatedCase : Bool) : OwnerOutcome :=
  if aggravatedCase then .deathSubjectToRansom else .clearInNamedCase
def propertyOxOwner (knownUnrestrained : Bool) : OwnerOutcome :=
  if knownUnrestrained then .replaceOx else .splitValue
theorem fatal_owner_distinction : fatalOxOwner true ≠ fatalOxOwner false := by decide
theorem property_owner_distinction : propertyOxOwner true ≠ propertyOxOwner false := by decide
theorem property_and_fatal_not_flattened : propertyOxOwner true ≠ fatalOxOwner true := by decide

end ScriptureLean.Exodus.SinaiCovenantJudgment
