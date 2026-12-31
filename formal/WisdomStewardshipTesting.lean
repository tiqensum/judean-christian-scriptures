import Init

namespace ScriptureLean.Genesis.WisdomStewardshipTesting

def Identifies {α β γ : Type} (obs : α → β) (target : α → γ) : Prop :=
  ∀ x y, obs x = obs y → target x = target y

theorem nonidentification {α β γ : Type} (obs : α → β) (target : α → γ)
    (x y : α) (h : obs x = obs y) (hne : target x ≠ target y) :
    ¬ Identifies obs target := fun hi => hne (hi x y h)

theorem correlated_repetition {α β γ : Type} (obs : α → β) (target : α → γ)
    (x y : α) (h : obs x = obs y) (hne : target x ≠ target y) :
    ¬ Identifies (fun v => (obs v, obs v)) target := by
  apply nonidentification _ _ x y
  · rw [h]
  · exact hne

inductive Symbol | goodCows | goodEars | badCows | badEars
  deriving DecidableEq
inductive Phase | abundance | famine
  deriving DecidableEq
def decode : Symbol → Phase × Nat
  | .goodCows | .goodEars => (.abundance, 7)
  | .badCows | .badEars => (.famine, 7)

theorem abundance_symbols_correspond : decode .goodCows = decode .goodEars := rfl
theorem famine_symbols_correspond : decode .badCows = decode .badEars := rfl
theorem distinct_phases_same_duration :
    (decode .goodCows).2 = (decode .badCows).2 ∧
    (decode .goodCows).1 ≠ (decode .badCows).1 := by decide

def forecast := [decode .goodCows, decode .badCows]
theorem ordered_forecast_matches_report :
    forecast = [(Phase.abundance, 7), (Phase.famine, 7)] := rfl

structure Administration where
  levyUnit : Nat
  annualNeed : Nat
  deriving DecidableEq
def stock (a : Administration) := 7 * a.levyUnit
def demand (a : Administration) := 7 * a.annualNeed

theorem fifth_of_exact_divisible_harvest (q : Nat) : (5*q)/5 = q := by
  simp
theorem sufficient_stock_under_uniform_assumptions (a : Administration)
    (h : a.annualNeed ≤ a.levyUnit) : demand a ≤ stock a :=
  Nat.mul_le_mul_left 7 h
theorem levy_alone_does_not_guarantee_sufficiency :
    ∃ a : Administration, stock a < demand a := ⟨⟨1,2⟩, by decide⟩
theorem same_forecast_distinct_stock :
    ¬ Identifies (fun _ : Administration => forecast) stock :=
  nonidentification _ _ ⟨0,1⟩ ⟨1,1⟩ rfl (by decide)

structure Distribution where
  total : Nat
  received : Nat
  deriving DecidableEq
theorem stock_not_identification_of_access :
    ¬ Identifies Distribution.total Distribution.received :=
  nonidentification _ _ ⟨7,0⟩ ⟨7,1⟩ rfl (by decide)

structure Delegation where
  managesStores : Bool
  holdsThrone : Bool
  deriving DecidableEq
theorem delegated_administration_not_sovereignty :
    ∃ d : Delegation, d.managesStores = true ∧ d.holdsThrone = false :=
  ⟨⟨true,false⟩,rfl,rfl⟩

inductive RuachPossessor | pharaoh | god deriving DecidableEq
def ruachLabel (_ : RuachPossessor) := "ruach"
theorem shared_lexeme_not_identification_of_possessor :
    ¬ Identifies ruachLabel id :=
  nonidentification _ _ RuachPossessor.pharaoh .god rfl (by decide)

structure Wisdom where
  disclosed : Bool
  administers : Bool
  deriving DecidableEq
theorem disclosure_and_administration_compatible :
    ∃ w : Wisdom, w.disclosed = true ∧ w.administers = true := ⟨⟨true,true⟩,rfl,rfl⟩

structure Encounter where
  josephIdentifies : Bool
  brothersIdentify : Bool
  identityDisclosed : Bool
  deriving DecidableEq
def encounter : Encounter := ⟨true,false,false⟩
theorem asymmetric_identification :
    encounter.josephIdentifies = true ∧ encounter.brothersIdentify = false := ⟨rfl,rfl⟩
theorem identification_not_disclosure :
    ¬ Identifies Encounter.josephIdentifies Encounter.identityDisclosed :=
  nonidentification _ _ ⟨true,false,false⟩ ⟨true,false,true⟩ rfl (by decide)

structure Memory where
  reliefFromToil : Bool
  remembersDreams : Bool
  deriving DecidableEq
theorem relief_compatible_with_recollection :
    ∃ m : Memory, m.reliefFromToil = true ∧ m.remembersDreams = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩

structure TestState where
  youngestPresent : Bool
  authenticKin : Bool
  spying : Bool
  priorWrongdoing : Bool
  deriving DecidableEq
theorem arrival_not_identification_of_kinship :
    ¬ Identifies TestState.youngestPresent TestState.authenticKin :=
  nonidentification _ _ ⟨true,true,false,false⟩ ⟨true,false,false,false⟩ rfl (by decide)
theorem arrival_not_identification_of_spying :
    ¬ Identifies TestState.youngestPresent TestState.spying :=
  nonidentification _ _ ⟨true,true,false,false⟩ ⟨true,true,true,false⟩ rfl (by decide)
theorem arrival_not_identification_of_prior_guilt :
    ¬ Identifies TestState.youngestPresent TestState.priorWrongdoing :=
  nonidentification _ _ ⟨true,true,false,false⟩ ⟨true,true,false,true⟩ rfl (by decide)

def released (total detained : Nat) := total-detained
theorem amended_policy_increases_release : released 10 9 < released 10 1 := by decide
theorem amended_policy_preserves_one_detainee : 1 + released 10 1 = 10 := by decide

inductive ReturnCause | intentional | mistake deriving DecidableEq
structure SilverObservation where
  amount : Nat
  cause : ReturnCause
  recipientGuilty : Bool
  deriving DecidableEq
theorem silver_not_identification_of_causal_provenance :
    ¬ Identifies SilverObservation.amount SilverObservation.cause :=
  nonidentification _ _ ⟨5,.intentional,false⟩ ⟨5,.mistake,false⟩ rfl (by decide)
theorem silver_not_identification_of_recipient_guilt :
    ¬ Identifies SilverObservation.amount SilverObservation.recipientGuilty :=
  nonidentification _ _ ⟨5,.intentional,false⟩ ⟨5,.intentional,true⟩ rfl (by decide)
theorem restitution_and_new_purchase_distinct (old price : Nat) :
    old + price - old = price := Nat.add_sub_cancel_left old price

structure Hospitality where
  fearedHostility : Bool
  intendedWelcome : Bool
  deriving DecidableEq
theorem fear_not_identification_of_host_intent :
    ¬ Identifies Hospitality.fearedHostility Hospitality.intendedWelcome :=
  nonidentification _ _ ⟨true,true⟩ ⟨true,false⟩ rfl (by decide)

structure Agency where
  humanOrder : Bool
  divineAttribution : Bool
  deriving DecidableEq
theorem human_order_and_divine_attribution_compatible :
    ∃ a : Agency, a.humanOrder = true ∧ a.divineAttribution = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩

inductive Bearer | others | self deriving DecidableEq
def reubenPledge := Bearer.others
def judahSurety := Bearer.self
theorem pledge_and_surety_allocate_distinct_bearers : reubenPledge ≠ judahSurety := by decide

structure BirthPlacement where
  seniority : Nat
  inheritance : Bool
  deriving DecidableEq
theorem seniority_not_identification_of_inheritance :
    ¬ Identifies BirthPlacement.seniority BirthPlacement.inheritance :=
  nonidentification _ _ ⟨1,true⟩ ⟨1,false⟩ rfl (by decide)

structure Compassion where
  petition : Bool
  experienced : Bool
  deriving DecidableEq
theorem petition_and_compassion_compatible :
    ∃ c : Compassion, c.petition = true ∧ c.experienced = true := ⟨⟨true,true⟩,rfl,rfl⟩

end ScriptureLean.Genesis.WisdomStewardshipTesting
