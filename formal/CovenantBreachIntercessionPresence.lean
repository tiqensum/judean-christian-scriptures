import Std
namespace ScriptureLean.Exodus.CovenantBreachIntercessionPresence

inductive Artisan where | bezalel | oholiab | otherWise deriving DecidableEq
inductive Gift where | spiritOfGod | wisdom deriving DecidableEq
def namedEndowment : Artisan → Option Gift
  | .bezalel => some .spiritOfGod | .oholiab => none | .otherWise => some .wisdom
theorem bezalel_spirit : namedEndowment .bezalel = some .spiritOfGod := rfl
theorem wise_heart_wisdom : namedEndowment .otherWise = some .wisdom := rfl
inductive Skill where | wisdom | understanding | knowledge | workmanship deriving DecidableEq
def bezalelScope : List Skill := [.wisdom,.understanding,.knowledge,.workmanship]
theorem wisdom_named : Skill.wisdom ∈ bezalelScope := by decide
theorem understanding_named : Skill.understanding ∈ bezalelScope := by decide
theorem knowledge_named : Skill.knowledge ∈ bezalelScope := by decide
theorem workmanship_named : Skill.workmanship ∈ bezalelScope := by decide

/-- Named weekly work pattern, not a universal calendar. -/
def weeklyWorkPermitted (day : Fin 7) : Bool := decide (day.val < 6)
theorem six_work_days (d : Fin 7) (h : d.val < 6) : weeklyWorkPermitted d = true := by simp [weeklyWorkPermitted,h]
theorem seventh_not_work : weeklyWorkPermitted ⟨6,by decide⟩ = false := by decide
def workGuard (day : Fin 7) (commissioned : Bool) : Bool := weeklyWorkPermitted day && commissioned
theorem commission_does_not_override_seventh (c : Bool) : workGuard ⟨6,by decide⟩ c = false := by cases c <;> rfl
inductive Party where | yhwh | israel | moses deriving DecidableEq
def sabbathParties : Party × Party := (.yhwh,.israel)
theorem sign_between_named_parties : sabbathParties = (.yhwh,.israel) := rfl

/-- Distinct explicit narrative and reported claims in 32:1–24. -/
inductive Claim where | peopleRequest | aaronShapes | peopleWorship | aaronReport deriving DecidableEq
inductive Agent where | people | aaron | moses | yhwh deriving DecidableEq
def actor : Claim → Agent
  | .peopleRequest => .people | .aaronShapes => .aaron | .peopleWorship => .people | .aaronReport => .aaron
theorem request_people : actor .peopleRequest = .people := rfl
theorem fabrication_aaron : actor .aaronShapes = .aaron := rfl
theorem worship_people : actor .peopleWorship = .people := rfl
inductive EvidenceMode where | narrated | reportedSpeech deriving DecidableEq
def mode : Claim → EvidenceMode
  | .aaronReport => .reportedSpeech | _ => .narrated
theorem aaron_report_not_narration : mode .aaronReport ≠ mode .aaronShapes := by decide
theorem request_not_aaron_fabrication : actor .peopleRequest ≠ actor .aaronShapes := by decide

inductive Appeal where | deliverance | egyptianInterpretation | ancestralOath deriving DecidableEq
def mosesAppeals : List Appeal := [.deliverance,.egyptianInterpretation,.ancestralOath]
theorem deliverance_appeal : Appeal.deliverance ∈ mosesAppeals := by decide
theorem reputational_appeal : Appeal.egyptianInterpretation ∈ mosesAppeals := by decide
theorem oath_appeal : Appeal.ancestralOath ∈ mosesAppeals := by decide

/-- Separate requested total destruction, narrated relenting and subsequent accountability.
    This record does not assert causal necessity or a universal theory of divine change. -/
structure Disposition where
  announcedDestruction : Bool
  relentedOnDestruction : Bool
  laterAccountability : Bool
  deriving DecidableEq
def narrative : Disposition := ⟨true,true,true⟩
theorem announced_destruction : narrative.announcedDestruction = true := rfl
theorem relenting_recorded : narrative.relentedOnDestruction = true := rfl
theorem later_accountability_recorded : narrative.laterAccountability = true := rfl
theorem relenting_coexists_with_accountability : narrative.relentedOnDestruction = true ∧ narrative.laterAccountability = true := by decide
def sparedFromAnnouncedDestruction (d : Disposition) : Bool := d.announcedDestruction && d.relentedOnDestruction
theorem sparing_does_not_entail_no_accountability : ∃ d : Disposition, sparedFromAnnouncedDestruction d = true ∧ d.laterAccountability = true := ⟨narrative,by decide⟩

inductive IntercessionStep where | announced | appeal | relent | secondAppeal | answer | visitation deriving DecidableEq
def ordinal : IntercessionStep → Nat
  | .announced => 0 | .appeal => 1 | .relent => 2 | .secondAppeal => 3 | .answer => 4 | .visitation => 5
theorem announcement_before_appeal : ordinal .announced < ordinal .appeal := by decide
theorem appeal_before_relenting : ordinal .appeal < ordinal .relent := by decide
theorem second_appeal_after_relenting : ordinal .relent < ordinal .secondAppeal := by decide
theorem second_appeal_before_answer : ordinal .secondAppeal < ordinal .answer := by decide
theorem answer_before_visitation : ordinal .answer < ordinal .visitation := by decide

/-- Textual conditional request and reply: not a complete account of atonement. -/
def offeredErasure (forgiven : Bool) : Bool := !forgiven
def replyErasure (sinned : Bool) : Bool := sinned
theorem requested_erasure_if_not_forgiven : offeredErasure false = true := rfl
theorem no_erasure_requested_if_forgiven : offeredErasure true = false := rfl
theorem reply_targets_sinning : replyErasure true = true := rfl
theorem no_sin_not_named_in_reply : replyErasure false = false := rfl
theorem request_reply_distinct_conditions : offeredErasure false = true ∧ replyErasure false = false := by decide

inductive PresenceMode where | messengerGoes | yhwhAmong | faceGoes deriving DecidableEq
inductive JourneyStatement where | messengerPromised | midstWithheld | facePromised deriving DecidableEq
def presenceStatement : JourneyStatement → PresenceMode × Bool
  | .messengerPromised => (.messengerGoes,true)
  | .midstWithheld => (.yhwhAmong,false)
  | .facePromised => (.faceGoes,true)
theorem messenger_promised : presenceStatement .messengerPromised = (.messengerGoes,true) := rfl
theorem midst_withheld : presenceStatement .midstWithheld = (.yhwhAmong,false) := rfl
theorem face_promised : presenceStatement .facePromised = (.faceGoes,true) := rfl
theorem messenger_and_presence_distinct_claims : presenceStatement .messengerPromised ≠ presenceStatement .facePromised := by decide

/-- Scope distinguishes speech relation from visual object. -/
inductive Event where | tentSpeech | requestedGlory | faceLimit | backSight deriving DecidableEq
inductive Mode where | directSpeech | requestedSight | forbiddenSight | permittedSight deriving DecidableEq
def accessMode : Event → Mode
  | .tentSpeech => .directSpeech | .requestedGlory => .requestedSight
  | .faceLimit => .forbiddenSight | .backSight => .permittedSight
theorem face_to_face_speech : accessMode .tentSpeech = .directSpeech := rfl
theorem glory_requested : accessMode .requestedGlory = .requestedSight := rfl
theorem face_visual_limit : accessMode .faceLimit = .forbiddenSight := rfl
theorem back_permitted : accessMode .backSight = .permittedSight := rfl
theorem speech_distinct_from_sight : accessMode .tentSpeech ≠ accessMode .faceLimit := by decide
theorem back_distinct_from_face : accessMode .backSight ≠ accessMode .faceLimit := by decide
structure Encounter where
  directSpeech : Bool
  seesFace : Bool
  lives : Bool
  deriving DecidableEq
def satisfiesVisualLimit (e : Encounter) : Bool := !(e.seesFace && e.lives)
theorem visual_limit_excludes_face_and_life (e : Encounter) (h : satisfiesVisualLimit e = true) : ¬ (e.seesFace = true ∧ e.lives = true) := by
  intro hBoth
  rcases hBoth with ⟨hf,hl⟩
  simp [satisfiesVisualLimit,hf,hl] at h
theorem speech_and_visual_limit_consistent : ∃ e : Encounter, e.directSpeech = true ∧ e.lives = true ∧ satisfiesVisualLimit e = true := ⟨⟨true,false,true⟩,by decide⟩
inductive Edition where | hebrew | swete deriving DecidableEq
inductive RequestObject where | way | self | glory deriving DecidableEq
def request13 : Edition → RequestObject | .hebrew => .way | .swete => .self
def request18 : Edition → RequestObject | .hebrew => .glory | .swete => .self
theorem way_self_variant : request13 .hebrew ≠ request13 .swete := by decide
theorem glory_self_variant : request18 .hebrew ≠ request18 .swete := by decide
theorem greek_requests_same_object : request13 .swete = request18 .swete := rfl

end ScriptureLean.Exodus.CovenantBreachIntercessionPresence
