import Init
namespace HouseholdProvidenceCovenant
-- Explicit finite abstractions for inference checks, not a claim of historical or theological authority.
inductive Daughter where | leah | rachel deriving DecidableEq, Repr
structure Agreement where
  intended : Daughter
  promisedYears : Nat
  servedYears : Nat
  delivered : Daughter
  localCustomClaimed : Bool
  deriving DecidableEq
def promisedRachel : Agreement := ⟨.rachel,7,7,.leah,true⟩
def performed (a : Agreement) : Prop := a.servedYears = a.promisedYears
def deliveredAsAgreed (a : Agreement) : Prop := a.delivered = a.intended
instance (a : Agreement) : Decidable (performed a) := inferInstanceAs (Decidable (a.servedYears = a.promisedYears))
instance (a : Agreement) : Decidable (deliveredAsAgreed a) := inferInstanceAs (Decidable (a.delivered = a.intended))
theorem service_completed_substitution_unfulfilled :
    performed promisedRachel ∧ ¬ deliveredAsAgreed promisedRachel := by decide
theorem local_custom_does_not_change_recipient :
    promisedRachel.localCustomClaimed = true ∧ ¬ deliveredAsAgreed promisedRachel := by decide
theorem second_service_and_total_years :
    (7 : Nat) + 7 = 14 ∧ (14 : Nat) + 6 = 20 := by decide
theorem exact_delivery_requires_matching_recipient (a : Agreement) (h : deliveredAsAgreed a) :
    a.delivered = a.intended := h

-- The relational description "loved more" is compatible with nonzero love for both.
theorem relative_preference_not_zero_affection :
    ∃ leah rachel : Nat, 0 < leah ∧ leah < rachel := by
  exact ⟨1,2,by decide,by decide⟩
inductive HouseholdWoman where | leah | rachel | bilhah | zilpah deriving DecidableEq
structure BirthAccount where
  biologicalMother : HouseholdWoman
  namedBy : HouseholdWoman
  reportedDivineGift : Bool
-- Genesis 30:5–6 attributes the birth to Bilhah and naming to Rachel.
theorem naming_role_not_biological_mother :
    ∃ birth : BirthAccount, birth.namedBy ≠ birth.biologicalMother ∧ birth.reportedDivineGift = true := by
  exact ⟨⟨.bilhah,.rachel,true⟩,by decide,rfl⟩
theorem claimed_reason_not_normative_endorsement :
    ¬ (∀ claimedReason divineMandate : Bool, claimedReason = true → divineMandate = true) := by
  intro h; have q := h true false rfl; cases q
theorem remembered_action_compatible_prior_awareness :
    ∃ priorAware actsNow : Bool, priorAware = true ∧ actsNow = true := by
  exact ⟨true,true,rfl,rfl⟩

inductive Species where | sheep | goat deriving DecidableEq, Repr
inductive Coat where | marked | dark | plain deriving DecidableEq, Repr
-- Abstracts "speckled/spotted" into marked and uses the explicit inspection criterion.
def wageEligible : Species → Coat → Bool
  | .goat, .marked => true
  | .sheep, .dark => true
  | _, _ => false
def failedInspection (s : Species) (c : Coat) : Bool := !(wageEligible s c)
theorem agreed_wage_examples :
    wageEligible .goat .marked = true ∧ wageEligible .sheep .dark = true := by decide
theorem plain_goat_fails_inspection : failedInspection .goat .plain = true := by decide
theorem inspection_criterion_complement (s : Species) (c : Coat) :
    failedInspection s c = true ↔ wageEligible s c = false := by
  cases s <;> cases c <;> decide
-- A controlled countermodel: the same observations permit distinct causal mechanisms.
inductive BreedingModel where | exposure | latent deriving DecidableEq
def markedBirth : BreedingModel → Bool → Bool
  | .exposure, rods => rods
  | .latent, _ => true
abbrev observationallySame : Prop := markedBirth .exposure true = markedBirth .latent true
abbrev removalEffectDiffers : Prop := markedBirth .exposure false ≠ markedBirth .latent false
theorem observed_markings_compatible_two_models :
    observationallySame := by decide
theorem same_observation_different_intervention :
    observationallySame ∧ removalEffectDiffers := by decide
structure BreedingReport where
  observedMarkings : Bool
  reportedDivineAttribution : Bool
  deriving DecidableEq
def reportWith (m : BreedingModel) : BreedingReport := ⟨markedBirth m true,true⟩
theorem divine_attribution_not_unique_biological_mechanism :
    reportWith .exposure = reportWith .latent ∧ (reportWith .exposure).reportedDivineAttribution = true ∧ removalEffectDiffers := by decide
theorem plant_association_not_identified_cause :
    ¬ (∀ observedAssociation establishedCausation : Bool, observedAssociation = true → establishedCausation = true) := by
  intro h; have q := h true false rfl; cases q

structure DepartureTrial where
  commandReturn : Bool
  wivesAgreed : Bool
  noticeGiven : Bool
  theft : Bool
def departure : DepartureTrial := ⟨true,true,false,true⟩
theorem consent_and_concealment_coexist :
    departure.wivesAgreed = true ∧ departure.noticeGiven = false := by decide
theorem return_command_does_not_erase_separate_theft :
    departure.commandReturn = true ∧ departure.theft = true := by decide
theorem return_authorization_not_theft_authorization :
    ¬ (∀ returnAuthorized theftAuthorized : Bool, returnAuthorized = true → theftAuthorized = true) := by
  intro h; have q := h true false rfl; cases q
structure SearchTrial where
  objectPresent : Bool
  concealment : Bool
def discover (s : SearchTrial) : Bool := s.objectPresent && !s.concealment
def hidden : SearchTrial := ⟨true,true⟩
def absent : SearchTrial := ⟨false,false⟩
theorem unsuccessful_search_compatible_actual_possession :
    discover hidden = false ∧ hidden.objectPresent = true := by decide
theorem identical_search_result_distinct_actual_state :
    discover hidden = discover absent ∧ hidden.objectPresent ≠ absent.objectPresent := by decide
theorem divine_warning_compatible_speech_without_harm :
    ∃ spoke harmed : Bool, spoke = true ∧ harmed = false := by
  exact ⟨true,false,rfl,rfl⟩
theorem ignorance_not_verification_of_innocence :
    ¬ (∀ ignorant noTheft : Bool, ignorant = true → noTheft = true) := by
  intro h; have q := h true false rfl; cases q

-- A reciprocal prohibition on crossing for harm is not a prohibition on all crossings.
def prohibitedCrossing (crossing harmful : Bool) : Bool := crossing && harmful
theorem nonharmful_crossing_not_prohibited :
    prohibitedCrossing true false = false := by decide
theorem reciprocal_harmful_crossing_prohibited :
    prohibitedCrossing true true = true := by decide
theorem accountability_not_conditioned_on_human_observer :
    ∃ humanPresent divineWitness : Bool, humanPresent = false ∧ divineWitness = true := by
  exact ⟨false,true,rfl,rfl⟩
end HouseholdProvidenceCovenant
