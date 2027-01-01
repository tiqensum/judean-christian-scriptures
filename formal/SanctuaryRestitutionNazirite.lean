import ScriptureLean.Studies.Numbers.CensusCampLevites
namespace ScriptureLean.Studies.Numbers.SanctuaryRestitutionNazirite
open ScriptureLean.Studies.Numbers.CensusCampLevites

def lowerAge : Witness → Nat | .hebrew => 30 | .swete => 25
def serviceAgeEligible (w : Witness) (n : Nat) : Bool :=
  decide (lowerAge w ≤ n ∧ n ≤ 50)
theorem age_hebrew_lower : lowerAge .hebrew = 30 := rfl
theorem age_swete_lower : lowerAge .swete = 25 := rfl
theorem age_twenty_five_diverges : serviceAgeEligible .hebrew 25 = false ∧ serviceAgeEligible .swete 25 = true := by decide
theorem age_thirty_both : serviceAgeEligible .hebrew 30 = true ∧ serviceAgeEligible .swete 30 = true := by decide
theorem age_fifty_both : serviceAgeEligible .hebrew 50 = true ∧ serviceAgeEligible .swete 50 = true := by decide
theorem age_fifty_one_neither (w : Witness) : serviceAgeEligible w 51 = false := by cases w <;> decide
theorem swete_age_contains_hebrew (n : Nat) (h : serviceAgeEligible .hebrew n = true) :
    serviceAgeEligible .swete n = true := by
  change decide (30 ≤ n ∧ n ≤ 50) = true at h
  change decide (25 ≤ n ∧ n ≤ 50) = true
  have hp : 30 ≤ n ∧ n ≤ 50 := of_decide_eq_true h
  exact decide_eq_true ⟨Nat.le_trans (by decide : 25 ≤ 30) hp.1, hp.2⟩
def serviceCount (w : Witness) : Clan → Nat
  | .kohath => if w = .hebrew then 2750 else 2250
  | .gershon => 2630 | .merari => 3200
def serviceSum (w : Witness) : Nat := serviceCount w .kohath + serviceCount w .gershon + serviceCount w .merari
def statedService (_ : Witness) : Nat := 8580
theorem service_hebrew_sum : serviceSum .hebrew = statedService .hebrew := by decide
theorem service_swete_sum : serviceSum .swete = 8080 := by decide
theorem service_swete_mismatch : serviceSum .swete ≠ statedService .swete := by decide
theorem service_swete_gap : statedService .swete - serviceSum .swete = 500 := by decide
theorem service_kohath_count_differs : serviceCount .hebrew .kohath ≠ serviceCount .swete .kohath := by decide
theorem same_aggregate_not_same_components :
    statedService .hebrew = statedService .swete ∧ serviceSum .hebrew ≠ serviceSum .swete := by decide
theorem census_not_transport_count : statedLevites .hebrew ≠ statedService .hebrew := by decide
-- 4:15,19–20: named custody sequence, not blanket authorization.
def kohathTransportGate (covered assigned : Bool) : Bool := covered && assigned
theorem covered_not_sufficient_without_assignment : kohathTransportGate true false = false := rfl
theorem assignment_not_sufficient_without_cover : kohathTransportGate false true = false := rfl
theorem covered_assigned_gate : kohathTransportGate true true = true := rfl
theorem transport_requires_both (c a : Bool) (h : kohathTransportGate c a = true) :
    c = true ∧ a = true := by cases c <;> cases a <;> simp_all [kohathTransportGate]
inductive Duty where | coveringHoly | carryingAssignedHoly | textiles | framework deriving DecidableEq, Repr
inductive Custodian where | aaronSons | kohath | gershon | merari deriving DecidableEq, Repr
def duty : Custodian → Duty
  | .aaronSons => .coveringHoly | .kohath => .carryingAssignedHoly | .gershon => .textiles | .merari => .framework
theorem covering_not_carrying : duty .aaronSons ≠ duty .kohath := by decide
theorem textiles_not_framework : duty .gershon ≠ duty .merari := by decide
inductive Supervisor where | eleazar | ithamar deriving DecidableEq, Repr
def namedSupervisor : Clan → Option Supervisor
  | .kohath => none | .gershon => some .ithamar | .merari => some .ithamar
-- Eleazar oversees the whole dwelling (4:16); this function records only the clan-specific Ithamar clauses.
theorem gershon_ithamar : namedSupervisor .gershon = some .ithamar := rfl
theorem merari_ithamar : namedSupervisor .merari = some .ithamar := rfl
inductive OuterAltarAction where | removeAsh | putCover deriving DecidableEq, Repr
def altarAction : Witness → OuterAltarAction | .hebrew => .removeAsh | .swete => .putCover
def basinExplicit : Witness → Bool | .hebrew => false | .swete => true
theorem outer_altar_action_differs : altarAction .hebrew ≠ altarAction .swete := by decide
theorem basin_addition : basinExplicit .hebrew = false ∧ basinExplicit .swete = true := by decide

inductive Impurity where | skinAffliction | discharge | corpse | other deriving DecidableEq, Repr
inductive Sex where | male | female deriving DecidableEq, Repr
def namedCampRemoval (_ : Sex) : Impurity → Bool
  | .skinAffliction | .discharge | .corpse => true | .other => false
theorem removal_scope_same (i : Impurity) : namedCampRemoval .male i = namedCampRemoval .female i := rfl
theorem corpse_case_named : namedCampRemoval .female .corpse = true := rfl
theorem other_case_not_asserted : namedCampRemoval .male .other = false := rfl
inductive Recipient where | wrongedPerson | kin | priest deriving DecidableEq, Repr
def reparationRecipient (person kin : Bool) : Recipient :=
  if person then .wrongedPerson else if kin then .kin else .priest
def reparationFifths (n : Nat) := n * 5 + n
def restitutionComplete (confessed paid ram : Bool) : Bool := confessed && paid && ram
theorem direct_recipient_if_available (k : Bool) : reparationRecipient true k = .wrongedPerson := rfl
theorem kin_when_person_unavailable : reparationRecipient false true = .kin := rfl
theorem priest_when_no_person_or_kin : reparationRecipient false false = .priest := rfl
theorem reparation_fifth_agrees (n : Nat) :
    reparationFifths n = ScriptureLean.Studies.Leviticus.AppointedTimesEquitableLaw.restitutionFifths n := by
  rw [ScriptureLean.Studies.Leviticus.AppointedTimesEquitableLaw.restitution_six_for_five]
  rfl
theorem confession_alone_not_complete : restitutionComplete true false false = false := rfl
theorem payment_not_ram_substitute : restitutionComplete true true false = false := rfl
theorem ram_not_payment_substitute : restitutionComplete true false true = false := rfl
theorem complete_named_elements : restitutionComplete true true true = true := rfl

-- 5:14 poses both possible conditions with the same jealousy report. This is not a diagnostic rule.
inductive Conduct where | defiled | notDefiled deriving DecidableEq, Repr
def jealousyReferral (jealous : Bool) (_ : Conduct) : Bool := jealous
inductive DescribedOutcome where | conditionalCurse | clearedAndSeed deriving DecidableEq, Repr
def describedOutcome : Conduct → DescribedOutcome
  | .defiled => .conditionalCurse | .notDefiled => .clearedAndSeed
theorem both_conditions_same_referral : jealousyReferral true .defiled = jealousyReferral true .notDefiled := rfl
theorem jealousy_does_not_entail_defilement :
    ∃ c : Conduct, jealousyReferral true c = true ∧ c ≠ .defiled := by
  exact ⟨.notDefiled, rfl, by decide⟩
theorem described_conditions_differ : describedOutcome .defiled ≠ describedOutcome .notDefiled := by decide
-- 5:24 and 5:26–27 both mention giving the water; no multiplicity/timing inference.
def waterMention (v : Nat) : Bool := v == 24 || v == 26 || v == 27
theorem water_mentioned_before_offering_verse : waterMention 24 = true := rfl
theorem water_mentioned_after_memorial_verse : waterMention 26 = true := rfl
theorem water_mention_not_single_row : waterMention 24 = true ∧ waterMention 26 = true ∧ waterMention 27 = true := by decide

inductive VowStage where | active | defiled | restoredRestart | completedDays | terminalRiteComplete deriving DecidableEq, Repr
def vowEntry (_ : Sex) (vowed : Bool) := vowed
theorem vow_entry_both (b : Bool) : vowEntry .male b = vowEntry .female b := rfl
-- Only wine is explicitly permissioned in 6:20 after the rite, not a complete food code.
def wineAllowed : VowStage → Bool
  | .terminalRiteComplete => true | _ => false
def razorDuringActive : Bool := false
def corpseApproachDuringActive : Bool := false
theorem wine_active_prohibited : wineAllowed .active = false := rfl
theorem days_completed_not_yet_wine : wineAllowed .completedDays = false := rfl
theorem wine_after_rite : wineAllowed .terminalRiteComplete = true := rfl
theorem razor_active_prohibited : razorDuringActive = false := rfl
theorem corpse_approach_active_prohibited : corpseApproachDuringActive = false := rfl
inductive Relative where | father | mother | brother | sister | other deriving DecidableEq, Repr
def namedCorpseException (_ : Relative) : Bool := false
theorem close_family_no_exception (r : Relative) : namedCorpseException r = false := rfl
def afterSuddenDeath (s : VowStage) : VowStage :=
  match s with | .active => .defiled | _ => s
def daySevenShaving : Nat := 7
def dayEightBirds : Nat := 8
def previousDaysCredit (defiled : Bool) (n : Nat) := if defiled then 0 else n
theorem sudden_death_interrupts : afterSuddenDeath .active = .defiled := rfl
theorem shaving_earlier_than_birds : daySevenShaving + 1 = dayEightBirds := rfl
theorem defilement_resets_prior_days (n : Nat) : previousDaysCredit true n = 0 := rfl
theorem no_defilement_preserves_credit (n : Nat) : previousDaysCredit false n = n := rfl
inductive OfferKind where | purification | ascending | reparation | wellBeing deriving DecidableEq, Repr
def interruptionOffers : List OfferKind := [.purification,.ascending,.reparation]
def completionOffers : List OfferKind := [.ascending,.purification,.wellBeing]
theorem interruption_not_completion : interruptionOffers ≠ completionOffers := by decide
theorem reparation_named_at_interruption : OfferKind.reparation ∈ interruptionOffers := by decide
theorem well_being_named_at_completion : OfferKind.wellBeing ∈ completionOffers := by decide
theorem reparation_not_named_in_completion_list : OfferKind.reparation ∉ completionOffers := by decide
inductive BlessingRole where | speakers | giver deriving DecidableEq, Repr
inductive Agent where | aaronAndSons | yhwh deriving DecidableEq, Repr
def blessingRole : BlessingRole → Agent | .speakers => .aaronAndSons | .giver => .yhwh
theorem blessing_speakers_aaron_sons : blessingRole .speakers = .aaronAndSons := rfl
theorem blessing_giver_yhwh : blessingRole .giver = .yhwh := rfl
theorem blessing_speech_not_giver_identity : blessingRole .speakers ≠ blessingRole .giver := by decide
end ScriptureLean.Studies.Numbers.SanctuaryRestitutionNazirite
