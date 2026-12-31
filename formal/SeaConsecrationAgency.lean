import Std

namespace ScriptureLean.Exodus.SeaConsecrationAgency

/- Firstborn rules: only the cases explicitly discriminated in 13:12–15.
Consecration, redemption and sacrifice are different predicates. -/
inductive FirstbornKind where | humanSon | donkey | sacrificialMale
  deriving DecidableEq, Repr
inductive Disposition where | redeem | substituteFlockAnimal | breakNeck | sacrifice
  deriving DecidableEq, Repr
def allowed (kind : FirstbornKind) (d : Disposition) : Bool :=
  match kind,d with
  | .humanSon,.redeem => true
  | .donkey,.substituteFlockAnimal => true
  | .donkey,.breakNeck => true
  | .sacrificialMale,.sacrifice => true
  | _,_ => false
theorem son_must_be_redeemed (d : Disposition) (h : allowed .humanSon d = true) :
    d = .redeem := by cases d <;> simp_all [allowed]
theorem human_sacrifice_not_admitted : allowed .humanSon .sacrifice = false := by decide
theorem donkey_alternatives :
    allowed .donkey .substituteFlockAnimal = true ∧ allowed .donkey .breakNeck = true := by decide
theorem donkey_not_direct_sacrifice : allowed .donkey .sacrifice = false := by decide
theorem sacrifice_distinct_from_redemption : Disposition.sacrifice ≠ .redeem := by decide

/- Root, use, speaker/subject and scope. These records represent textual
attributions, not a reconstructed hidden causal mechanism. -/
inductive Root where | qashah | chazaq | haphak | kabed
  deriving DecidableEq, Repr
inductive Subject where | yhwh | pharaoh | heart
  deriving DecidableEq, Repr
inductive Mode where | retrospective | prediction | narration | announced
  deriving DecidableEq, Repr
inductive Scope where | refusal | pharaohHeart | pharaohServantsHeart | egyptHeart | glory
  deriving DecidableEq, Repr
structure Attribution where
  chapter : Nat
  verse : Nat
  root : Root
  subject : Subject
  mode : Mode
  scope : Scope
  deriving DecidableEq, Repr
def trace : List Attribution := [
  ⟨13,15,.qashah,.pharaoh,.retrospective,.refusal⟩,
  ⟨14,4,.chazaq,.yhwh,.prediction,.pharaohHeart⟩,
  ⟨14,5,.haphak,.heart,.narration,.pharaohServantsHeart⟩,
  ⟨14,8,.chazaq,.yhwh,.narration,.pharaohHeart⟩,
  ⟨14,17,.chazaq,.yhwh,.announced,.egyptHeart⟩]
def Attribution.reference (e : Attribution) : Nat × Nat := (e.chapter,e.verse)
def refs (es : List Attribution) := es.map Attribution.reference
theorem pharaoh_qashah_retrospective :
    refs (trace.filter (fun e => e.subject == .pharaoh && e.root == .qashah)) = [(13,15)] := by decide
theorem divine_chazaq_narration :
    refs (trace.filter (fun e => e.subject == .yhwh && e.mode == .narration)) = [(14,8)] := by decide
theorem heart_change_distinct_root :
    refs (trace.filter (fun e => e.root == .haphak)) = [(14,5)] := by decide
theorem expanded_egypt_scope :
    refs (trace.filter (fun e => e.scope == .egyptHeart)) = [(14,17)] := by decide
theorem announced_not_narrated :
    refs (trace.filter (fun e => e.mode == .announced)) = [(14,17)] := by decide
theorem glory_not_heart_attribution :
    (trace.filter (fun e => e.scope == .glory)).isEmpty = true := by decide
def before (a b : Nat × Nat) : Bool :=
  a.1 < b.1 || (a.1 == b.1 && a.2 < b.2)
theorem prediction_change_narration_order :
    before (14,4) (14,5) && before (14,5) (14,8) = true := by decide

/- The route decision accounts for return risk instead of minimizing distance. -/
structure Route where
  distance : Nat
  returnRisk : Nat
def admissible (maxRisk : Nat) (r : Route) : Prop := r.returnRisk ≤ maxRisk
theorem shorter_route_need_not_be_admissible :
    ∃ short long : Route, short.distance < long.distance ∧
      ¬ admissible 1 short ∧ admissible 1 long := by
  exact ⟨⟨1,2⟩,⟨2,1⟩,by decide,by simp [admissible],by simp [admissible]⟩

inductive Instruction where | stand | advance
  deriving DecidableEq, Repr
structure Command where
  verse : Nat
  act : Instruction
  deriving DecidableEq, Repr
def commands : List Command := [⟨13,.stand⟩,⟨15,.advance⟩]
theorem stand_then_advance : commands.map (fun c => c.act) = [.stand,.advance] := by decide
theorem different_stages_not_same_command :
    (commands.map (fun c => c.verse)) = [13,15] := by decide

/- Source, representative and sign are typed roles. Co-occurrence of
movement or of trust objects does not identify the referents. -/
inductive Role where | divineSource | messenger | visiblePillar | servant
  deriving DecidableEq, Repr
inductive Position where | ahead | behind
  deriving DecidableEq, Repr
def relocation : List (Role × Position) := [(.messenger,.behind),(.visiblePillar,.behind)]
theorem messenger_and_pillar_same_position :
    relocation.map Prod.snd = [.behind,.behind] := by decide
theorem shared_position_not_role_identity :
    ∃ a b : Role × Position, a ∈ relocation ∧ b ∈ relocation ∧ a.2 = b.2 ∧ a.1 ≠ b.1 := by
  exact ⟨(.messenger,.behind),(.visiblePillar,.behind),by decide,by decide,rfl,by decide⟩
def trustObjects : List Role := [.divineSource,.servant]
theorem trusted_roles_distinct :
    trustObjects.length = 2 ∧ Role.divineSource ≠ .servant := by decide

/- Episode scope: 14:28 restricts the no-survivor statement to the force
that entered the sea; explicit membership of Pharaoh is not recorded. -/
structure ForceMember where
  enteredSea : Bool
  survived : Bool
def conforms (m : ForceMember) : Prop := m.enteredSea = true → m.survived = false
theorem entrant_not_survivor (m : ForceMember) (h : conforms m) (he : m.enteredSea = true) :
    m.survived = false := h he
theorem nonentrant_result_underdetermined :
    ∃ a b : ForceMember, conforms a ∧ conforms b ∧ a.enteredSea = false ∧
      b.enteredSea = false ∧ a.survived ≠ b.survived := by
  refine ⟨⟨false,true⟩,⟨false,false⟩,?_,?_,rfl,rfl,by decide⟩ <;> simp [conforms]
theorem salvation_then_witness :
    before (14,30) (14,31) = true := by decide
theorem belief_then_murmuring :
    before (14,31) (15,24) = true := by decide

/- 1 Cor 10:1–5: common experience is compatible with unequal later
approval. The finite witnesses are logical counterexamples, not headcounts. -/
structure ReceptionState where
  crossed : Bool
  approved : Bool
def receptionStates : List ReceptionState := [⟨true,true⟩,⟨true,false⟩]
theorem shared_crossing : receptionStates.all (fun s => s.crossed) = true := by decide
theorem shared_crossing_not_universal_approval :
    receptionStates.all (fun s => s.crossed) = true ∧
      receptionStates.all (fun s => s.approved) = false := by decide

/- Exod 15:26 names a particular disease scope and a conjunction of
conditions. The promise gives no converse from absence of disease. -/
structure CovenantResponse where
  hears : Bool
  doesRight : Bool
  attends : Bool
  keeps : Bool
  egyptDisease : Bool
  otherDisease : Bool
def obedient (s : CovenantResponse) : Bool := s.hears && s.doesRight && s.attends && s.keeps
def promise (s : CovenantResponse) : Prop := obedient s = true → s.egyptDisease = false
theorem named_promise (s : CovenantResponse) (hp : promise s) (ho : obedient s = true) :
    s.egyptDisease = false := hp ho
theorem no_converse_from_absence :
    ∃ s : CovenantResponse, promise s ∧ s.egyptDisease = false ∧ obedient s = false := by
  exact ⟨⟨false,true,true,true,false,false⟩,by simp [promise,obedient],rfl,rfl⟩
theorem other_disease_not_in_promise :
    ∃ s : CovenantResponse, promise s ∧ obedient s = true ∧ s.otherDisease = true := by
  exact ⟨⟨true,true,true,true,false,true⟩,by simp [promise,obedient],rfl,rfl⟩

end ScriptureLean.Exodus.SeaConsecrationAgency
