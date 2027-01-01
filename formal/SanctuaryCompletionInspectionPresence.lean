import Std
namespace ScriptureLean.Exodus.SanctuaryCompletionInspectionPresence

/-- Named Hebrew construction dimensions; not a proof of geometry from a new edition. -/
structure Size where
  lengthHalfCubit : Nat
  widthHalfCubit : Nat
  heightHalfCubit : Nat
  deriving DecidableEq
def arkSize : Size := ⟨5,3,3⟩
def coverSize : Nat × Nat := (5,3)
def tableSize : Size := ⟨4,2,3⟩
def incenseSize : Size := ⟨2,2,4⟩
def burntSize : Size := ⟨10,10,6⟩
theorem ark_dimensions : arkSize = ⟨5,3,3⟩ := rfl
theorem cover_matches_ark_footprint : coverSize = (arkSize.lengthHalfCubit,arkSize.widthHalfCubit) := rfl
theorem table_dimensions : tableSize = ⟨4,2,3⟩ := rfl
theorem incense_altar_square : incenseSize.lengthHalfCubit = incenseSize.widthHalfCubit := rfl
theorem burnt_altar_square : burntSize.lengthHalfCubit = burntSize.widthHalfCubit := rfl
theorem altars_different_footprints : incenseSize.lengthHalfCubit ≠ burntSize.lengthHalfCubit := by decide
theorem altar_heights_distinct : incenseSize.heightHalfCubit ≠ burntSize.heightHalfCubit := by decide

/-- Branch and vessel counts retained in the Hebrew execution. -/
def branchesPerSide : Nat := 3
def lampCount : Nat := 7
def cherubCount : Nat := 2
theorem six_side_branches : 2 * branchesPerSide = 6 := by decide
theorem seven_lamps : lampCount = 7 := rfl
theorem side_branches_plus_central_lamp_count : 2 * branchesPerSide + 1 = lampCount := by decide
theorem two_cherubim : cherubCount = 2 := rfl
inductive Object where | ark | table | lampstand | incenseAltar | burntAltar | basin
  deriving DecidableEq
inductive Metal where | gold | bronze deriving DecidableEq
def finish : Object → Metal
  | .ark | .table | .lampstand | .incenseAltar => .gold
  | .burntAltar | .basin => .bronze
theorem incense_gold : finish .incenseAltar = .gold := rfl
theorem burnt_bronze : finish .burntAltar = .bronze := rfl
theorem basin_bronze : finish .basin = .bronze := rfl
theorem altar_finishes_distinct : finish .incenseAltar ≠ finish .burntAltar := by decide

/-- Census arithmetic: one half-shekel per enrolled head. Using the accounting
    convention of 3000 shekels per talent implied by the recorded silver total. -/
def censusHeads : Nat := 603550
def silverTalents : Nat := 100
def silverShekels : Nat := 1775
def shekelsPerTalent : Nat := 3000
def silverTotal : Nat := silverTalents * shekelsPerTalent + silverShekels
def sockets : Nat := 100
theorem census_even : censusHeads % 2 = 0 := by decide
theorem census_half_total : censusHeads / 2 = 301775 := by decide
theorem silver_total : silverTotal = 301775 := by decide
theorem census_silver_reconciles : 2 * silverTotal = censusHeads := by decide
theorem one_talent_each_socket : silverTalents = sockets := rfl
theorem residual_silver : silverTotal - sockets * shekelsPerTalent = silverShekels := by decide
theorem socket_count_consistent_with_frame : 40 + 40 + 16 + 4 = sockets := by decide
/-- Preserve rather than normalize edition-specific inventory amounts. -/
inductive Edition where | hebrew | swete deriving DecidableEq
def goldRemainder : Edition → Nat | .hebrew => 730 | .swete => 720
def bronzeRemainder : Edition → Nat | .hebrew => 2400 | .swete => 1500
theorem gold_remainder_difference : goldRemainder .hebrew - goldRemainder .swete = 10 := by decide
theorem bronze_remainder_difference : bronzeRemainder .hebrew - bronzeRemainder .swete = 900 := by decide
theorem gold_witnesses_unequal : goldRemainder .hebrew ≠ goldRemainder .swete := by decide
theorem bronze_witnesses_unequal : bronzeRemainder .hebrew ≠ bronzeRemainder .swete := by decide

/-- Report of completion, inspection, blessing, assembly and filling are distinct
    narrative stages; blessing does not assert material or causal equivalence. -/
inductive Stage where | workCompleted | delivered | inspected | blessed | raised | assembled | cloudCovered | accessRestricted
  deriving DecidableEq
def ordinal : Stage → Nat
  | .workCompleted => 0 | .delivered => 1 | .inspected => 2 | .blessed => 3
  | .raised => 4 | .assembled => 5 | .cloudCovered => 6 | .accessRestricted => 7
theorem completion_before_delivery : ordinal .workCompleted < ordinal .delivered := by decide
theorem delivery_before_inspection : ordinal .delivered < ordinal .inspected := by decide
theorem inspection_before_blessing : ordinal .inspected < ordinal .blessed := by decide
theorem blessing_before_raising : ordinal .blessed < ordinal .raised := by decide
theorem assembly_before_cloud : ordinal .assembled < ordinal .cloudCovered := by decide
theorem cloud_before_access_restriction : ordinal .cloudCovered < ordinal .accessRestricted := by decide
structure Review where
  claimedComplete : Bool
  inspected : Bool
  conforms : Bool
  deriving DecidableEq
def approvedByReview (r : Review) : Bool := r.inspected && r.conforms
theorem claimed_completion_not_sufficient :
    ∃ r : Review, r.claimedComplete = true ∧ approvedByReview r = false := ⟨⟨true,false,false⟩,by decide⟩
theorem inspection_required (r : Review) (h : approvedByReview r = true) :
    r.inspected = true := by cases r with | mk c i f => cases i <;> cases f <;> simp_all [approvedByReview]
theorem conformity_required (r : Review) (h : approvedByReview r = true) :
    r.conforms = true := by cases r with | mk c i f => cases i <;> cases f <;> simp_all [approvedByReview]
def reportedReview : Review := ⟨true,true,true⟩
theorem reported_review_pass : approvedByReview reportedReview = true := rfl

/-- Placement and washing in this assembly account; no general access rule for
    all later episodes inferred. -/
inductive Location where | withinVeil | northOutsideVeil | southOutsideVeil | beforeVeil | entrance | betweenTentAltar
  deriving DecidableEq
def placement : Object → Location
  | .ark => .withinVeil | .table => .northOutsideVeil | .lampstand => .southOutsideVeil
  | .incenseAltar => .beforeVeil | .burntAltar => .entrance | .basin => .betweenTentAltar
theorem ark_within_veil : placement .ark = .withinVeil := rfl
theorem table_north : placement .table = .northOutsideVeil := rfl
theorem lamp_south : placement .lampstand = .southOutsideVeil := rfl
theorem incense_before_veil : placement .incenseAltar = .beforeVeil := rfl
theorem burnt_at_entrance : placement .burntAltar = .entrance := rfl
theorem basin_between : placement .basin = .betweenTentAltar := rfl
theorem lamp_table_opposite : placement .table ≠ placement .lampstand := by decide
inductive Occasion where | enterTent | drawNearAltar deriving DecidableEq
def washHands (_ : Occasion) : Bool := true
def washFeet (_ : Occasion) : Bool := true
theorem entry_hands_feet : washHands .enterTent = true ∧ washFeet .enterTent = true := by decide
theorem altar_hands_feet : washHands .drawNearAltar = true ∧ washFeet .drawNearAltar = true := by decide

/-- Movement is conditional on lifting of the cloud, not merely on existence
    of the visible sign. Entry denial is the specific filling episode. -/
def journeyAuthorized (cloudLifted : Bool) : Bool := cloudLifted
theorem lift_permits_departure : journeyAuthorized true = true := rfl
theorem unlifted_wait : journeyAuthorized false = false := rfl
theorem departure_requires_lift (b : Bool) (h : journeyAuthorized b = true) : b = true := h
structure FillingEpisode where
  cloudOverTent : Bool
  gloryFillsTent : Bool
  mosesAbleToEnter : Bool
  deriving DecidableEq
def filling : FillingEpisode := ⟨true,true,false⟩
theorem cloud_over_tent : filling.cloudOverTent = true := rfl
theorem glory_fills_tent : filling.gloryFillsTent = true := rfl
theorem moses_entry_blocked : filling.mosesAbleToEnter = false := rfl
theorem visible_presence_not_entry_permission :
    ∃ e : FillingEpisode, e.cloudOverTent = true ∧ e.gloryFillsTent = true ∧ e.mosesAbleToEnter = false := ⟨filling,by decide⟩
inductive Time where | day | night deriving DecidableEq
inductive Sign where | cloud | fire deriving DecidableEq
def visibleSign : Time → Sign | .day => .cloud | .night => .fire
theorem day_cloud : visibleSign .day = .cloud := rfl
theorem night_fire : visibleSign .night = .fire := rfl
theorem signs_distinguished : visibleSign .day ≠ visibleSign .night := by decide
end ScriptureLean.Exodus.SanctuaryCompletionInspectionPresence
