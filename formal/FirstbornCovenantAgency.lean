import Std

namespace ScriptureLean.Exodus.FirstbornCovenantAgency

-- Explicit observation models. Their theorems are conditional on the represented data.
inductive Sign | staff | hand | water deriving DecidableEq, Repr
def signOrder : List Sign := [.staff, .hand, .water]
theorem distinct_sign_sequence :
    signOrder = [.staff, .hand, .water] ∧ signOrder.Nodup := by decide

def offeredSigns (firstHeeded secondHeeded : Bool) : List Sign :=
  if firstHeeded then [.staff] else if secondHeeded then [.staff,.hand] else signOrder
theorem responsive_signs_preserve_order (a b : Bool) :
    (offeredSigns a b).isPrefixOf signOrder = true := by cases a <;> cases b <;> decide
theorem rejected_first_two_allow_third :
    offeredSigns false false = [.staff,.hand,.water] := rfl
theorem heeding_first_does_not_require_third :
    offeredSigns true false = [.staff] := rfl

inductive Role | sender | commissioned | spokesman | audience deriving DecidableEq, Repr
structure SpeechEdge where
  fromRole : Role
  toRole : Role
  deriving DecidableEq, Repr
def transmission : List SpeechEdge :=
  [⟨.sender,.commissioned⟩,⟨.commissioned,.spokesman⟩,⟨.spokesman,.audience⟩]
theorem speech_relay_keeps_roles_distinct :
    transmission.length = 3 ∧ Role.sender ≠ .commissioned ∧ Role.commissioned ≠ .spokesman := by decide
structure CommissionModel where
  source : Role
  messenger : Role
  hasAuthority : Bool
  sameBeing : Bool
  deriving DecidableEq
def relayObservation (m : CommissionModel) := (m.source,m.messenger,m.hasAuthority)
theorem representative_authority_alone_leaves_identity_underdetermined :
    ∃ a b : CommissionModel, relayObservation a = relayObservation b ∧ a.sameBeing ≠ b.sameBeing :=
  ⟨⟨.sender,.commissioned,true,true⟩,⟨.sender,.commissioned,true,false⟩,rfl,by decide⟩

inductive Referent | israelCollective | pharaohSon | reubenIndividual deriving DecidableEq, Repr
structure SonshipNotice where
  subject : Referent
  firstborn : Bool
  deriving DecidableEq
def notices : List SonshipNotice := [⟨.israelCollective,true⟩,⟨.pharaohSon,true⟩,⟨.reubenIndividual,true⟩]
theorem firstborn_usage_has_distinct_referents :
    (notices.map SonshipNotice.subject).Nodup ∧
    notices.all (fun n => n.firstborn) = true := by decide

inductive PossibleTarget | moses | child deriving DecidableEq
structure LodgeReport where
  target : PossibleTarget
  circumcision : Bool
  threatCeases : Bool
  deriving DecidableEq
def lodgeProjection (r : LodgeReport) := (r.circumcision,r.threatCeases)
theorem lodge_action_and_cessation_do_not_select_target :
    ∃ a b : LodgeReport, lodgeProjection a = lodgeProjection b ∧ a.target ≠ b.target :=
  ⟨⟨.moses,true,true⟩,⟨.child,true,true⟩,rfl,by decide⟩

inductive Phase | announcement | initialAudience | responseToBurden | deliverancePromise deriving DecidableEq, Repr
inductive HeartNotice | predictedDivineStrengthening | voicedRefusal deriving DecidableEq, Repr
def heartNotices : List (Phase × HeartNotice) :=
  [(.announcement,.predictedDivineStrengthening),(.initialAudience,.voicedRefusal)]
theorem prediction_and_voiced_refusal_are_separate_records :
    heartNotices.length = 2 ∧ HeartNotice.predictedDivineStrengthening ≠ .voicedRefusal := by decide
structure HardeningModel where
  priorAnnouncement : Bool
  voicedRefusal : Bool
  divineStrengtheningBeforeAudience : Bool
  deriving DecidableEq
def hardeningProjection (m : HardeningModel) := (m.priorAnnouncement,m.voicedRefusal)
theorem announcement_and_refusal_alone_leave_occurrence_timing_open :
    ∃ a b : HardeningModel, hardeningProjection a = hardeningProjection b ∧
      a.divineStrengtheningBeforeAudience ≠ b.divineStrengtheningBeforeAudience :=
  ⟨⟨true,true,true⟩,⟨true,true,false⟩,rfl,by decide⟩

-- Unit-work abstraction: each available work unit makes at most one brick.
-- Gathering competes for the same finite work budget; no empirical rate is asserted.
structure WorkDay where
  budget : Nat
  gathering : Nat
  bricks : Nat
def feasible (d : WorkDay) : Prop := d.gathering + d.bricks ≤ d.budget
def hits (d : WorkDay) (quota : Nat) : Prop := quota ≤ d.bricks
theorem quota_requires_gathering_plus_target_within_budget
    (d : WorkDay) (q : Nat) (h : feasible d) (hq : hits d q) :
    d.gathering + q ≤ d.budget := by
  unfold feasible at h
  unfold hits at hq
  omega
theorem insufficient_budget_excludes_quota
    (d : WorkDay) (q : Nat) (h : feasible d) (scarcity : d.budget < d.gathering + q) :
    ¬ hits d q := by
  intro hq
  have bound := quota_requires_gathering_plus_target_within_budget d q h hq
  omega
theorem positive_gathering_erases_full_budget_quota (d : WorkDay)
    (h : feasible d) (pos : 0 < d.gathering) : ¬ hits d d.budget := by
  apply insufficient_budget_excludes_quota d d.budget h
  omega
theorem less_gathering_preserves_feasibility
    (d : WorkDay) (g : Nat) (h : feasible d) (le : g ≤ d.gathering) :
    feasible ⟨d.budget,g,d.bricks⟩ := by
  unfold feasible at h
  change g + d.bricks ≤ d.budget
  omega
theorem quota_failure_possible_at_full_work :
    ∃ d : WorkDay, feasible d ∧ d.gathering + d.bricks = d.budget ∧ ¬ hits d d.budget :=
  ⟨⟨10,3,7⟩,by change 3 + 7 ≤ 10; decide,by decide,by change ¬ (10 ≤ 7); decide⟩

inductive Hearing | accepted | notHeeded deriving DecidableEq
def hearingAt : Phase → Option Hearing
  | .announcement => some .accepted
  | .responseToBurden => some .notHeeded
  | _ => none
theorem acceptance_and_later_nonhearing_are_consistent :
    hearingAt .announcement = some .accepted ∧ hearingAt .responseToBurden = some .notHeeded := by decide
structure HearingModel where
  heard : Bool
  burdened : Bool
  rejectsClaimAsFalse : Bool
  deriving DecidableEq
def hearingProjection (m : HearingModel) := (m.heard,m.burdened)
theorem nonhearing_under_burden_does_not_identify_belief :
    ∃ a b : HearingModel, hearingProjection a = hearingProjection b ∧ a.rejectsClaimAsFalse ≠ b.rejectsClaimAsFalse :=
  ⟨⟨false,true,true⟩,⟨false,true,false⟩,rfl,by decide⟩

structure NameModel where
  nameAttestedInNarrative : Bool
  knownByDeliverance : Bool
  deriving DecidableEq
theorem textual_attestation_compatible_with_distinct_experiential_knowledge :
    ∃ a b : NameModel, a.nameAttestedInNarrative = true ∧ b.nameAttestedInNarrative = true ∧
      a.knownByDeliverance ≠ b.knownByDeliverance :=
  ⟨⟨true,true⟩,⟨true,false⟩,rfl,rfl,by decide⟩

inductive PromiseStage | bringOut | rescue | redeem | takeAsPeople | beGod | enterLand | giveInheritance deriving DecidableEq, Repr
def promiseChain : List PromiseStage :=
  [.bringOut,.rescue,.redeem,.takeAsPeople,.beGod,.enterLand,.giveInheritance]
theorem covenant_promises_preserve_seven_distinct_clauses :
    promiseChain.length = 7 ∧ promiseChain.Nodup := by decide
theorem land_gift_is_not_collapsed_into_emancipation :
    promiseChain[0]? = some .bringOut ∧ promiseChain[6]? = some .giveInheritance ∧
    PromiseStage.bringOut ≠ .giveInheritance := by decide
def fulfilledPrefix (n : Nat) := promiseChain.take n
theorem initial_rescue_prefix_does_not_contain_land_gift :
    PromiseStage.giveInheritance ∉ fulfilledPrefix 3 := by decide

inductive Edition | hebrew | swete deriving DecidableEq
def kohathYears : Edition → Nat | .hebrew => 133 | .swete => 130
def amramYears : Edition → Nat | .hebrew => 137 | .swete => 132
theorem genealogical_age_witnesses_remain_distinct :
    kohathYears .hebrew = 133 ∧ kohathYears .swete = 130 ∧
    amramYears .hebrew = 137 ∧ amramYears .swete = 132 := by decide
structure GenerationIntervals where
  first : Nat
  second : Nat
  third : Nat
def totalInterval (g : GenerationIntervals) := g.first + g.second + g.third
theorem lifespans_alone_do_not_determine_generation_interval :
    ∃ a b : GenerationIntervals,
      a.first ≤ 137 ∧ a.second ≤ 133 ∧ a.third ≤ 137 ∧
      b.first ≤ 137 ∧ b.second ≤ 133 ∧ b.third ≤ 137 ∧ totalInterval a ≠ totalInterval b :=
  ⟨⟨30,40,50⟩,⟨50,60,70⟩,by decide,by decide,by decide,by decide,by decide,by decide,by decide⟩

end ScriptureLean.Exodus.FirstbornCovenantAgency
