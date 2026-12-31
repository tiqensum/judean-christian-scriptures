import Std
namespace ScriptureLean.Exodus.CovenantRenewalMercyConstruction

/-- Explicit attributes in the proclamation; not a general theory of judgment. -/
inductive Attribute where
  | compassion | graciousness | slowAnger | steadfastLove | faithfulness
  | bearsIniquity | bearsTransgression | bearsSin | doesNotClear | visitsIniquity
  deriving DecidableEq
def proclaimed : List Attribute :=
  [.compassion,.graciousness,.slowAnger,.steadfastLove,.faithfulness,
   .bearsIniquity,.bearsTransgression,.bearsSin,.doesNotClear,.visitsIniquity]
theorem compassion_proclaimed : Attribute.compassion ∈ proclaimed := by decide
theorem graciousness_proclaimed : Attribute.graciousness ∈ proclaimed := by decide
theorem slow_anger_proclaimed : Attribute.slowAnger ∈ proclaimed := by decide
theorem steadfast_love_proclaimed : Attribute.steadfastLove ∈ proclaimed := by decide
theorem faithfulness_proclaimed : Attribute.faithfulness ∈ proclaimed := by decide
theorem bearing_and_non_clearance_named :
  Attribute.bearsIniquity ∈ proclaimed ∧ Attribute.doesNotClear ∈ proclaimed := by decide
theorem all_three_offense_terms_named :
  Attribute.bearsIniquity ∈ proclaimed ∧ Attribute.bearsTransgression ∈ proclaimed ∧ Attribute.bearsSin ∈ proclaimed := by decide
theorem visitation_distinct : Attribute.visitsIniquity ≠ Attribute.bearsIniquity := by decide

/-- Separate objects of the commission, first tablets and renewed words. -/
inductive Tablet where | first | replacement deriving DecidableEq
inductive Material where | stone deriving DecidableEq
def material (_ : Tablet) : Material := .stone
def tabletCount (_ : Tablet) : Nat := 2
def broken : Tablet → Bool | .first => true | .replacement => false
theorem both_sets_stone : material .first = material .replacement := rfl
theorem replacement_two : tabletCount .replacement = 2 := rfl
theorem replacement_not_first : Tablet.replacement ≠ .first := by decide
theorem first_broken : broken .first = true := rfl
/-- 34:1 is a divine writing promise; 34:27 is a command to Moses.
    34:28 has an unexpressed subject; no identification forced by this model. -/
inductive SpeechAct where | divinePromise | commandToMoses deriving DecidableEq
inductive WritingLocus where | verse1 | verse27 deriving DecidableEq
def writingAct : WritingLocus → SpeechAct | .verse1 => .divinePromise | .verse27 => .commandToMoses
theorem writing_promise_distinct_from_command : writingAct .verse1 ≠ writingAct .verse27 := by decide

/-- Exodus 34:12–16 warning relation, not deterministic claim about every covenant. -/
inductive Warning where | covenantWithInhabitants | worshipOtherGods | eatSacrifice | intermarriage | enticeSons
  deriving DecidableEq
def warningTrace : List Warning := [.covenantWithInhabitants,.worshipOtherGods,.eatSacrifice,.intermarriage,.enticeSons]
theorem covenant_warning_named : Warning.covenantWithInhabitants ∈ warningTrace := by decide
theorem worship_warning_named : Warning.worshipOtherGods ∈ warningTrace := by decide
theorem sacrifice_warning_named : Warning.eatSacrifice ∈ warningTrace := by decide
theorem marriage_warning_named : Warning.intermarriage ∈ warningTrace := by decide
theorem enticement_warning_named : Warning.enticeSons ∈ warningTrace := by decide

/-- Named weekly pattern, even during the harvest and plowing. -/
inductive Labor where | plowing | harvest | sanctuary deriving DecidableEq
def licensedDay (d : Fin 7) : Bool := decide (d.val < 6)
def namedWorkGuard (d : Fin 7) (_ : Labor) : Bool := licensedDay d
theorem plowing_not_seventh : namedWorkGuard ⟨6,by decide⟩ .plowing = false := by decide
theorem harvest_not_seventh : namedWorkGuard ⟨6,by decide⟩ .harvest = false := by decide
theorem sanctuary_not_seventh : namedWorkGuard ⟨6,by decide⟩ .sanctuary = false := by decide
theorem named_work_same_day_guard (d : Fin 7) (a b : Labor) :
    namedWorkGuard d a = namedWorkGuard d b := rfl
def appearancesPerYear : Nat := 3
theorem three_appearances : appearancesPerYear = 3 := rfl

/-- The episode's narrated sequence; the veil is put on after speaking. -/
inductive Stage where | beforeYhwh | speaksToIsrael | afterSpeech deriving DecidableEq
def veilOn : Stage → Bool | .beforeYhwh => false | .speaksToIsrael => false | .afterSpeech => true
theorem veil_removed_before_yhwh : veilOn .beforeYhwh = false := rfl
theorem speech_precedes_veil : veilOn .speaksToIsrael = false := rfl
theorem veil_after_speech : veilOn .afterSpeech = true := rfl
theorem visibility_then_cover : veilOn .speaksToIsrael ≠ veilOn .afterSpeech := by decide
inductive FacialSubject where | moses | yhwh deriving DecidableEq
def shiningFaceSubject : FacialSubject := .moses
theorem shining_face_moses : shiningFaceSubject = .moses := rfl
theorem shining_face_not_yhwh : shiningFaceSubject ≠ .yhwh := by decide
structure Perception where
  radiance : Bool
  selfAware : Bool
  othersObserve : Bool
  deriving DecidableEq
def descent : Perception := ⟨true,false,true⟩
theorem radiance_before_self_awareness : descent.radiance = true ∧ descent.selfAware = false := by decide
theorem others_observed : descent.othersObserve = true := rfl
theorem self_report_not_required_for_observation :
    ∃ p : Perception, p.radiance = true ∧ p.selfAware = false ∧ p.othersObserve = true := ⟨descent,by decide⟩

/-- Contribution and appointment are distinct predicates; named labor includes skill and willingness. -/
structure Participant where
  willing : Bool
  wiseHeart : Bool
  deriving DecidableEq
def namedGiftGuard (p : Participant) : Bool := p.willing
def namedArtisanGuard (p : Participant) : Bool := p.willing && p.wiseHeart
theorem willing_donor_without_skill_possible :
    ∃ p : Participant, namedGiftGuard p = true ∧ namedArtisanGuard p = false := ⟨⟨true,false⟩,by decide⟩
theorem artisan_guard_implies_willing (p : Participant) (h : namedArtisanGuard p = true) :
    p.willing = true := by cases p with | mk w s => cases w <;> cases s <;> simp_all [namedArtisanGuard]
theorem artisan_guard_implies_skill (p : Participant) (h : namedArtisanGuard p = true) :
    p.wiseHeart = true := by cases p with | mk w s => cases w <;> cases s <;> simp_all [namedArtisanGuard]
inductive Artisan where | bezalel | oholiab | wiseOthers deriving DecidableEq
def teacher : Artisan → Bool | .bezalel => true | .oholiab => true | .wiseOthers => false
theorem bezalel_named_teacher : teacher .bezalel = true := rfl
theorem oholiab_named_teacher : teacher .oholiab = true := rfl
theorem both_named_teachers : teacher .bezalel = true ∧ teacher .oholiab = true := by decide
/-- A scalar abstraction of the observed sufficiency report, not a claim that materials
    are interchangeable or that every need can be measured by one number. -/
def sufficient (needed received : Nat) : Bool := decide (needed ≤ received)
def excess (needed received : Nat) : Nat := received - needed
def requestMore (needed received : Nat) : Bool := !sufficient needed received
theorem excess_implies_sufficiency (n g : Nat) (h : n < g) :
    sufficient n g = true := by simp [sufficient, Nat.le_of_lt h]
theorem no_request_at_sufficiency (n g : Nat) (h : n ≤ g) :
    requestMore n g = false := by simp [requestMore,sufficient,h]
theorem request_when_short (n g : Nat) (h : g < n) :
    requestMore n g = true := by simp [requestMore,sufficient,Nat.not_le_of_gt h]
theorem surplus_possible : ∃ n g : Nat, sufficient n g = true ∧ excess n g > 0 := ⟨2,3,by decide⟩

/-- Hebrew geometry matches instruction counts without equating every edition's clauses. -/
def curtainGroups : List Nat := [5,5]
def goatGroups : List Nat := [5,6]
def lengthInner : Nat := 28
def lengthOuter : Nat := 30
def widthCubits : Nat := 4
def innerClaspCount : Nat := 50
def outerClaspCount : Nat := 50
def sideBoards : Nat := 20
def rearBoards : Nat := 6 + 2
def socketCount (boards : Nat) : Nat := 2 * boards
theorem inner_curtains_ten : curtainGroups.foldl (· + ·) 0 = 10 := by decide
theorem goat_curtains_eleven : goatGroups.foldl (· + ·) 0 = 11 := by decide
theorem outer_longer : lengthInner < lengthOuter := by decide
theorem width_four : widthCubits = 4 := rfl
theorem both_clasp_counts_fifty : innerClaspCount = 50 ∧ outerClaspCount = 50 := by decide
theorem side_sockets_forty : socketCount sideBoards = 40 := by decide
theorem rear_boards_eight : rearBoards = 8 := by decide
theorem rear_sockets_sixteen : socketCount rearBoards = 16 := by decide
inductive Partition where | innerVeil | doorScreen deriving DecidableEq
def supportCount : Partition → Nat | .innerVeil => 4 | .doorScreen => 5
inductive SocketMaterial where | silver | bronze deriving DecidableEq
def socketKind : Partition → SocketMaterial | .innerVeil => .silver | .doorScreen => .bronze
theorem veil_four_supports : supportCount .innerVeil = 4 := rfl
theorem entrance_five_supports : supportCount .doorScreen = 5 := rfl
theorem partition_socket_materials_distinct : socketKind .innerVeil ≠ socketKind .doorScreen := by decide
end ScriptureLean.Exodus.CovenantRenewalMercyConstruction
