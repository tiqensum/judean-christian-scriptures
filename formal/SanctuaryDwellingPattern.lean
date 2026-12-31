import Std

namespace ScriptureLean.Exodus.SanctuaryDwellingPattern

/-- Exodus 25:2: the named authorization for receiving an offering from a giver. -/
def receiveContribution (willingHeart : Bool) : Bool := willingHeart
theorem willing_received : receiveContribution true = true := rfl
theorem unwilling_not_authorized : receiveContribution false = false := rfl

/-- Textual relation roles, not ontological identities or limits of divine presence. -/
inductive Role where | speaker | moses | israel deriving DecidableEq
inductive Relation where | dwellingAmong | meeting | speaking | commissionedWords deriving DecidableEq
def roles : Relation → Role × Role
  | .dwellingAmong => (.speaker,.israel)
  | .meeting => (.speaker,.moses)
  | .speaking => (.speaker,.moses)
  | .commissionedWords => (.moses,.israel)
theorem dwelling_among_israel : roles .dwellingAmong = (.speaker,.israel) := rfl
theorem meeting_with_moses : roles .meeting = (.speaker,.moses) := rfl
theorem meeting_speaking_same_roles : roles .meeting = roles .speaking := rfl
theorem meeting_not_collective_dwelling : roles .meeting ≠ roles .dwellingAmong := by decide
theorem commissioned_words_to_israel : roles .commissionedWords = (.moses,.israel) := rfl

/-- Distinguish Swete's wording from the Hebrew; no identity inference. -/
inductive Edition where | hebrew | swete deriving DecidableEq
inductive PresenceWording where | dwellAmong | appearAmong deriving DecidableEq
def presence : Edition → PresenceWording
  | .hebrew => .dwellAmong | .swete => .appearAmong
theorem presence_wording_distinct : presence .hebrew ≠ presence .swete := by decide

/-- Pattern-specific instructions are scoped to the named artifacts. -/
inductive Artifact where | dwelling | furnishing | altar deriving DecidableEq
def patternRequired : Artifact → Bool
  | .dwelling => true | .furnishing => true | .altar => true
theorem dwelling_pattern_required : patternRequired .dwelling = true := rfl
theorem furnishing_pattern_required : patternRequired .furnishing = true := rfl
theorem altar_pattern_required : patternRequired .altar = true := rfl

/-- Dimensions expressed in half-cubits, avoiding a modern conversion. -/
structure Dim where
  length : Nat
  width : Nat
  height : Nat
  deriving DecidableEq
def ark : Dim := ⟨5,3,3⟩
def cover : Nat × Nat := (5,3)
def table : Dim := ⟨4,2,3⟩
def altar : Dim := ⟨10,10,6⟩
theorem ark_cover_matches : (ark.length,ark.width) = cover := rfl
theorem ark_height_equals_width : ark.height = ark.width := rfl
theorem table_dims_differ_from_ark : table ≠ ark := by decide
theorem altar_square : altar.length = altar.width := rfl
theorem altar_height_distinct : altar.height ≠ altar.length := by decide
theorem ark_ring_distribution : 2 + 2 = (4 : Nat) := by decide
theorem lamp_branch_distribution : 3 + 3 = (6 : Nat) := by decide
def lamps : Nat := 7
def branches : Nat := 3 + 3
theorem lamp_count_exceeds_branch_count : lamps = branches + 1 := rfl
theorem almond_cups_model_total : 6 * 3 + 4 = (22 : Nat) := by decide

/-- Panels are modeled by count and stated dimensions; no thickness or seams inferred. -/
def fabricGroups : Nat × Nat := (5,5)
def hairGroups : Nat × Nat := (5,6)
theorem fabric_count : fabricGroups.1 + fabricGroups.2 = 10 := rfl
theorem hair_count : hairGroups.1 + hairGroups.2 = 11 := rfl
theorem hair_length_overhang : 28 + 1 + 1 = (30 : Nat) := by decide
def loopCounts : Nat × Nat := (50,50)
def clasps : Nat := 50
theorem loops_matched : loopCounts.1 = clasps ∧ loopCounts.2 = clasps := by decide
inductive Metal where | gold | silver | bronze deriving DecidableEq
def claspMetal (inner : Bool) : Metal := if inner then .gold else .bronze
theorem clasp_metals_distinct : claspMetal true ≠ claspMetal false := by decide
theorem rear_board_count : 6 + 2 = (8 : Nat) := by decide
theorem side_socket_count : 20 * 2 = (40 : Nat) := by decide
theorem rear_socket_count : 8 * 2 = (16 : Nat) := by decide
theorem named_frame_boards : 20 + 20 + 8 = (48 : Nat) := by decide
theorem named_frame_sockets : (20 + 20 + 8) * 2 = (96 : Nat) := by decide
theorem bar_count : 5 + 5 + 5 = (15 : Nat) := by decide

inductive Direction where | north | south | west deriving DecidableEq
def firstFrameSide : Edition → Direction
  | .hebrew => .south | .swete => .north
def secondFrameSide : Edition → Direction
  | .hebrew => .north | .swete => .south
theorem frame_first_direction_differs : firstFrameSide .hebrew ≠ firstFrameSide .swete := by decide
theorem frame_second_direction_differs : secondFrameSide .hebrew ≠ secondFrameSide .swete := by decide
theorem first_hebrew_second_swete : firstFrameSide .hebrew = secondFrameSide .swete := rfl

/-- Only the placement statements of 26:33–35; not a full access regime. -/
inductive Zone where | holy | holyOfHolies deriving DecidableEq
inductive Furnishing where | ark | cover | table | lamp deriving DecidableEq
def placement : Furnishing → Zone
  | .ark => .holyOfHolies | .cover => .holyOfHolies
  | .table => .holy | .lamp => .holy
theorem ark_inside : placement .ark = .holyOfHolies := rfl
theorem cover_with_ark : placement .cover = placement .ark := rfl
theorem table_outside : placement .table = .holy := rfl
theorem lamp_outside : placement .lamp = .holy := rfl
theorem ark_table_separated : placement .ark ≠ placement .table := by decide
theorem lamp_table_same_zone : placement .lamp = placement .table := rfl
def orientation : Furnishing → Option Direction
  | .table => some .north | .lamp => some .south | _ => none
theorem table_lamp_opposite : orientation .table ≠ orientation .lamp := by decide
theorem inner_outer_screen_posts : (4 : Nat) ≠ 5 := by decide
theorem screen_socket_metals : Metal.silver ≠ Metal.bronze := by decide

/-- Hebrew-native court geometry; not an asserted Swete compass correction. -/
theorem court_gate_width_partition : 15 + 20 + 15 = (50 : Nat) := by decide
theorem court_gate_pillar_partition : 3 + 4 + 3 = (10 : Nat) := by decide
theorem named_court_pillars : 20 + 20 + 10 + 10 = (60 : Nat) := by decide
theorem rectangle_nominal_area : 100 * 50 = (5000 : Nat) := by decide

/-- Named participants of the lamp provision and arrangement, not an exhaustive priestly rule. -/
inductive LampDuty where | supplyOil | arrangeLamp deriving DecidableEq
inductive Participant where | israel | aaronAndSons deriving DecidableEq
def lampDuty : LampDuty → Participant
  | .supplyOil => .israel | .arrangeLamp => .aaronAndSons
theorem israel_supplies_oil : lampDuty .supplyOil = .israel := rfl
theorem priests_arrange_lamp : lampDuty .arrangeLamp = .aaronAndSons := rfl
theorem lamp_duties_distinct : lampDuty .supplyOil ≠ lampDuty .arrangeLamp := by decide

end ScriptureLean.Exodus.SanctuaryDwellingPattern
