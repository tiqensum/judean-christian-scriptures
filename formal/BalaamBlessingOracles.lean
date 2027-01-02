import ScriptureLean.Studies.Numbers.PurificationMeribahSerpent
namespace ScriptureLean.Studies.Numbers.BalaamBlessingOracles
-- Scoped projections of named speeches and episodes, not a universal theory of revelation.
inductive VisitStage where | firstAnswer | secondAnswer | messengerAnswer deriving DecidableEq, Repr
inductive TravelDirective where | prohibited | conditional | instructed deriving DecidableEq, Repr
def travelDirective : VisitStage → TravelDirective
 | .firstAnswer => .prohibited | .secondAnswer => .conditional | .messengerAnswer => .instructed
def cursePermission (_ : VisitStage) := false
def wordConstraint : VisitStage → Bool | .firstAnswer => false | _ => true
theorem first_travel_refused : travelDirective .firstAnswer = .prohibited := rfl
theorem conditional_second_answer : travelDirective .secondAnswer = .conditional := rfl
theorem messenger_travel_instruction : travelDirective .messengerAnswer = .instructed := rfl
theorem initial_and_later_directive_distinct : travelDirective .firstAnswer ≠ travelDirective .secondAnswer := by decide
theorem second_word_constraint : wordConstraint .secondAnswer = true := rfl
theorem messenger_word_constraint : wordConstraint .messengerAnswer = true := rfl
theorem no_named_curse_permission (s : VisitStage) : cursePermission s = false := rfl
def angerReportedAfterDeparture := true
theorem permission_and_reported_anger : travelDirective .secondAnswer = .conditional ∧ angerReportedAfterDeparture = true := by decide
-- The conditional directive and subsequent anger are retained together. No motive is supplied.
inductive Encounter where | field | vineyard | narrowPath | openedEyes deriving DecidableEq, Repr
inductive Observer where | donkey | balaam deriving DecidableEq, Repr
def sightReported : Encounter → Observer → Bool
 | .openedEyes, .balaam => true
 | .openedEyes, .donkey => false -- no new donkey sight reported at this stage
 | _, .donkey => true
 | _, .balaam => false
def strikesReported : Encounter → Bool | .openedEyes => false | _ => true
def roadResponse : Encounter → Nat | .field => 1 | .vineyard => 2 | .narrowPath => 3 | .openedEyes => 0
theorem donkey_first_sees : sightReported .field .donkey = true := rfl
theorem donkey_second_sees : sightReported .vineyard .donkey = true := rfl
theorem donkey_third_sees : sightReported .narrowPath .donkey = true := rfl
theorem balaam_first_not_reported_sees : sightReported .field .balaam = false := rfl
theorem reports_same_encounter_differ : sightReported .field .donkey ≠ sightReported .field .balaam := by decide
-- No encounter-only function can recover the two observer-specific reports.
theorem no_encounter_only_sight (f : Encounter → Bool) :
 ¬ (∀ e o, f e = sightReported e o) := by
 intro h
 have a := h .field .donkey
 have b := h .field .balaam
 simp [sightReported] at a b
 rw [a] at b
 contradiction
theorem balaam_later_sees : sightReported .openedEyes .balaam = true := rfl
theorem balaam_sight_changes : sightReported .field .balaam ≠ sightReported .openedEyes .balaam := by decide
theorem three_strikes_reported : ([Encounter.field,.vineyard,.narrowPath].filter strikesReported).length = 3 := rfl
theorem responses_distinct : roadResponse .field ≠ roadResponse .vineyard ∧ roadResponse .vineyard ≠ roadResponse .narrowPath := by decide
def priorHabitualDeviationAdmitted := false
def ignoranceConfessed := true
theorem prior_habit_denied : priorHabitualDeviationAdmitted = false := rfl
theorem ignorance_explicit : ignoranceConfessed = true := rfl
-- Satan here is the messenger's named adversarial function, not a proper-name axiom.
inductive MessengerFunction where | opposition | speechInstruction deriving DecidableEq, Repr
def messengerFunctions : List MessengerFunction := [.opposition,.speechInstruction]
theorem opposing_function_present : MessengerFunction.opposition ∈ messengerFunctions := by decide
theorem directing_function_present : MessengerFunction.speechInstruction ∈ messengerFunctions := by decide
inductive Commission where | curseRequest | noSpeechRequest | constrainedBlessing deriving DecidableEq, Repr
inductive OracleOutcome where | blessing | curse deriving DecidableEq, Repr
inductive Oracle where | first | second | third deriving DecidableEq, Repr
def patronRequest (_ : Oracle) := Commission.curseRequest
def narratedOutcome (_ : Oracle) := OracleOutcome.blessing
def altarCount (_ : Oracle) : Nat := 7
def bullCount (_ : Oracle) : Nat := 7
def ramCount (_ : Oracle) : Nat := 7
def namedSpiritReport (swete : Bool) : Oracle → Bool
 | .first => swete
 | .second => false
 | .third => true
theorem first_blessing : narratedOutcome .first = .blessing := rfl
theorem second_blessing : narratedOutcome .second = .blessing := rfl
theorem third_blessing : narratedOutcome .third = .blessing := rfl
theorem no_curse_reported (o : Oracle) : narratedOutcome o ≠ .curse := by cases o <;> decide
theorem three_named_blessings : ([Oracle.first,.second,.third].filter (fun o => narratedOutcome o == .blessing)).length = 3 := rfl
theorem named_altar_count (o : Oracle) : altarCount o = 7 := rfl
theorem named_bull_count (o : Oracle) : bullCount o = 7 := rfl
theorem named_ram_count (o : Oracle) : ramCount o = 7 := rfl
theorem three_rounds_altar_count : ([Oracle.first,.second,.third].map altarCount).sum = 21 := rfl
theorem spirit_first_witness_difference : namedSpiritReport false .first ≠ namedSpiritReport true .first := by decide
theorem spirit_third_both : namedSpiritReport false .third = true ∧ namedSpiritReport true .third = true := by decide
-- 24:1 describes the earlier habit retrospectively; third departure from it explicit.
def omenSeekingReported : Oracle → Bool | .first | .second => true | .third => false
theorem third_omens_abandoned : omenSeekingReported .third = false := rfl
theorem same_blessing_different_omen_reports : narratedOutcome .first = narratedOutcome .third ∧ omenSeekingReported .first ≠ omenSeekingReported .third := by decide
-- Reward offer is separate from the content authorization.
def rewardPromised := true
def rewardCanOverrideWord := false
theorem reward_not_word_override : rewardPromised = true ∧ rewardCanOverrideWord = false := by decide
def authorizedUtterance (matchesPlacedWord : Bool) := matchesPlacedWord
theorem matching_word_licensed : authorizedUtterance true = true := rfl
theorem contrary_word_not_licensed : authorizedUtterance false = false := rfl
def utteranceWithOffer (_ : Bool) (wordMatches : Bool) := authorizedUtterance wordMatches
theorem offer_independent_license (wordMatches : Bool) :
 utteranceWithOffer true wordMatches = utteranceWithOffer false wordMatches := rfl
def patronSatisfied : Oracle → Bool | _ => false
theorem patron_mismatch (o : Oracle) : patronSatisfied o = false ∧ narratedOutcome o = .blessing := by cases o <;> decide
-- Witness divergence in the fourth oracle sequence remains explicit.
inductive Witness where | hebrew | swete deriving DecidableEq, Repr
inductive KingName where | agag | gog deriving DecidableEq, Repr
inductive RulerTerm where | sceptre | human deriving DecidableEq, Repr
def kingComparison : Witness → KingName | .hebrew => .agag | .swete => .gog
def rulerTerm : Witness → RulerTerm | .hebrew => .sceptre | .swete => .human
theorem king_name_witness_difference : kingComparison .hebrew ≠ kingComparison .swete := by decide
theorem ruler_term_witness_difference : rulerTerm .hebrew ≠ rulerTerm .swete := by decide
def starMentioned (_ : Witness) := true
theorem star_shared_but_ruler_term_differs : starMentioned .hebrew = starMentioned .swete ∧ rulerTerm .hebrew ≠ rulerTerm .swete := by decide
end ScriptureLean.Studies.Numbers.BalaamBlessingOracles
