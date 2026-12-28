import Std
namespace ScriptureLean.HeavenlyContinuity
-- Scope: one candidate member of the original heavenly assembly, at
-- creation, the questioned historical event, and the later comparison.
-- Continued existence of the order is fixed, not identity of all members.
structure Bridges where
  createdComplete : Bool
  forward : Bool
  sameMember : Bool
  comparisonComplete : Bool
  noAcquisition : Bool
  deriving DecidableEq, Repr
structure Trial where
  early : Bool
  event : Bool
  later : Bool
  memberNow : Bool
  deriving DecidableEq, Repr
def bits : List Bool := [false,true]
def bridges : List Bridges := bits.flatMap fun c => bits.flatMap fun f =>
  bits.flatMap fun m => bits.flatMap fun d => bits.map fun r => ⟨c,f,m,d,r⟩
def trials : List Trial := bits.flatMap fun e => bits.flatMap fun x =>
  bits.flatMap fun n => bits.map fun k => ⟨e,x,n,k⟩
def allowed (b : Bridges) (t : Trial) : Bool :=
  (!b.createdComplete || t.early) &&
  (!b.forward || !t.early || t.event) &&
  (!b.forward || !t.event || t.later) &&
  (!b.sameMember || t.memberNow) &&
  (!b.comparisonComplete || !t.memberNow || t.later) &&
  (!b.noAcquisition || !t.later || t.event)
def viable (b : Bridges) := trials.filter (allowed b)
def closes (b : Bridges) := !(viable b).isEmpty && (viable b).all (fun t => t.event)
def predicted (b : Bridges) := (b.createdComplete && b.forward) ||
  (b.sameMember && b.comparisonComplete && b.noAcquisition)
theorem nonempty_all_bundles : bridges.all (fun b => !(viable b).isEmpty) = true := by decide
theorem exact_two_historical_routes : bridges.all (fun b => closes b == predicted b) = true := by decide
theorem creation_route : closes ⟨true,true,false,false,false⟩ = true := by decide
theorem continuity_route : closes ⟨false,false,true,true,true⟩ = true := by decide
-- Even full individual retention and forward permanence allow acquisition.
-- Christ is the independently attested control of same person acquiring
-- incorruptibility; not evidence that an angel actually did so.
theorem retention_and_forward_do_not_backdate :
    allowed ⟨false,true,true,true,false⟩ ⟨false,false,true,true⟩ = true := by decide
theorem order_preserved_not_member_retained :
    allowed ⟨false,true,false,true,true⟩ ⟨false,false,false,false⟩ = true := by decide
theorem creation_complete_without_forward_not_enough :
    allowed ⟨true,false,true,true,false⟩ ⟨true,false,true,true⟩ = true := by decide
-- A concrete two-member order which persists with changed membership.
inductive Agent where | first | second deriving DecidableEq, Repr
def memberBefore (x : Agent) : Bool := x == .first
def memberAfter (x : Agent) : Bool := x == .second
theorem continued_order_not_identical_members :
    memberBefore .first = true ∧ memberAfter .second = true ∧
    memberAfter .first = false := by decide

-- General time-indexed transfer, not only finite models.
theorem from_creation_and_permanence {A : Type}
    (original : A → Prop) (complete : A → Nat → Prop)
    (created : ∀ a, original a → complete a 0)
    (forward : ∀ a s t, s ≤ t → complete a s → complete a t) :
    ∀ a t, original a → complete a t :=
  fun a t h => forward a 0 t (Nat.zero_le t) (created a h)

theorem from_later_and_no_acquisition {A : Type}
    (member complete : A → Nat → Prop) (e n : Nat)
    (retained : ∀ a, member a e → member a n)
    (later : ∀ a, member a n → complete a n)
    (backward : ∀ a, e ≤ n → complete a n → complete a e)
    (earlier : e ≤ n) :
    ∀ a, member a e → complete a e :=
  fun a h => backward a earlier (later a (retained a h))

theorem historical_completion_excludes_both_actions {A : Type}
    (original : A → Prop) (complete sin marries : A → Nat → Prop)
    (hist : ∀ a t, original a → complete a t)
    (noSin : ∀ a t, complete a t → ¬ sin a t)
    (noMarriage : ∀ a t, complete a t → ¬ marries a t) :
    ∀ a t, original a → ¬ sin a t ∧ ¬ marries a t :=
  fun a t h => ⟨noSin a t (hist a t h),noMarriage a t (hist a t h)⟩

-- Jude: keeping one's assigned sphere, God's keeping for judgment, and
-- keeping oneself in love are distinct relations, not a single Boolean.
structure Office where
  appointed : Bool
  keptAssignment : Bool
  reservedForJudgment : Bool
  completedAtEvent : Bool
  deriving DecidableEq, Repr
def faithfulOffice : Office := ⟨true,true,false,true⟩
def forfeitedOffice : Office := ⟨true,false,true,false⟩
theorem prior_appointment_not_proof_of_completion :
    forfeitedOffice.appointed = true ∧ forfeitedOffice.completedAtEvent = false := by decide
theorem kept_for_judgment_not_kept_assignment :
    forfeitedOffice.reservedForJudgment = true ∧ forfeitedOffice.keptAssignment = false := by decide
theorem office_and_completion_not_identical :
    faithfulOffice.appointed = forfeitedOffice.appointed ∧
    faithfulOffice.completedAtEvent ≠ forfeitedOffice.completedAtEvent := by decide
theorem culpable_departure_excludes_completed_state {A : Type}
    (complete departure sin : A → Prop)
    (culpable : ∀ a, departure a → sin a)
    (noSin : ∀ a, complete a → ¬ sin a)
    (a : A) (left : departure a) : ¬ complete a :=
  fun h => noSin a h (culpable a left)
-- No identity of Genesis fathers or Jude agents is presupposed.
def signature := bridges.map (fun b =>
  (trials.map fun t => if allowed b t then 1 else 0).foldl (fun n bit => n*2+bit) 0)
def counts := bridges.map (fun b => (viable b).length)
theorem exact_signature : signature = [65535, 53199, 48059, 35723, 21845, 17733, 4369, 257, 62211, 49923, 45827, 33539, 20737, 16641, 4353, 257, 255, 207, 187, 139, 85, 69, 17, 1, 3, 3, 3, 3, 1, 1, 1, 1] := by decide
theorem exact_counts : counts = [16, 12, 12, 8, 8, 6, 4, 2, 8, 6, 7, 5, 4, 3, 3, 2, 8, 6, 6, 4, 4, 3, 2, 1, 2, 2, 2, 2, 1, 1, 1, 1] := by decide
#eval signature
#eval counts
#print axioms exact_two_historical_routes
#print axioms from_creation_and_permanence
#print axioms historical_completion_excludes_both_actions
end ScriptureLean.HeavenlyContinuity
