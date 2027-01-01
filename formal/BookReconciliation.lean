import ScriptureLean.Studies.Leviticus.ExodusReconciliationOfferingKinds
import ScriptureLean.Studies.Leviticus.PurificationReparation
import ScriptureLean.Studies.Leviticus.ConsecrationPresence
import ScriptureLean.Studies.Leviticus.HolinessDistinction
import ScriptureLean.Studies.Leviticus.ExaminationRestoration
import ScriptureLean.Studies.Leviticus.AtonementBloodLife
import ScriptureLean.Studies.Leviticus.HolinessJusticePriesthood
import ScriptureLean.Studies.Leviticus.AppointedTimesEquitableLaw
import ScriptureLean.Studies.Leviticus.JubileeCovenantValuation

namespace ScriptureLean.Studies.Leviticus.BookReconciliation
open ScriptureLean.Leviticus ScriptureLean.Studies.Leviticus

/-- All equalities compare specified modeled cases; no identity of legal procedures. -/
theorem fifth_arithmetic_agrees (u : Nat) :
    PurificationReparation.totalFifths u =
      AppointedTimesEquitableLaw.restitutionFifths u ∧
    AppointedTimesEquitableLaw.restitutionFifths u =
      JubileeCovenantValuation.redemptionWithFifth u := by
  rw [PurificationReparation.restitution_ratio, AppointedTimesEquitableLaw.restitution_six_for_five,
      JubileeCovenantValuation.added_fifth_exact]
  omega

theorem flour_case_no_own_blood_named_atonement_forgiveness :
    PurificationReparation.offeredBlood .flour = false ∧
    PurificationReparation.explicitAtonement .flour = true ∧
    PurificationReparation.explicitForgiveness .flour = true :=
  ⟨PurificationReparation.flour_no_own_blood, PurificationReparation.flour_atonement,
   PurificationReparation.flour_forgiveness⟩

theorem acceptance_not_universal_atonement_and_flour_named_forgiveness :
    (∃ c : ExodusReconciliationOfferingKinds.NamedClaims,
      c.acceptable = true ∧ c.atonementExplicit = false) ∧
    PurificationReparation.explicitForgiveness .flour = true :=
  ⟨ExodusReconciliationOfferingKinds.aroma_not_sufficient_for_explicit_atonement,
   PurificationReparation.flour_forgiveness⟩

theorem altar_target_not_person_and_blood_witnesses_distinct :
    ConsecrationPresence.isPerson ConsecrationPresence.altarPurified = false ∧
    AtonementBloodLife.lifeReading .hebrew ≠ AtonementBloodLife.lifeReading .swete ∧
    AtonementBloodLife.bloodPhrase .hebrew ≠ AtonementBloodLife.bloodPhrase .swete :=
  ⟨ConsecrationPresence.altar_is_not_a_person, AtonementBloodLife.life_reading_difference,
   AtonementBloodLife.blood_phrase_difference⟩

theorem purity_not_sacred_and_service_not_food :
    (∃ a b : HolinessDistinction.Classification, a.purity = b.purity ∧ a.sacred ≠ b.sacred) ∧
    HolinessJusticePriesthood.priestlyEligibility true .presentOfferings = .barred ∧
    HolinessJusticePriesthood.priestlyEligibility true .eatMostHoly = .allowed :=
  ⟨HolinessDistinction.same_purity_not_same_sacred,
   HolinessJusticePriesthood.service_restriction_not_food_exclusion⟩

theorem two_contact_restoration_models_agree (b s : Bool) :
    ExaminationRestoration.contactClean b s = AppointedTimesEquitableLaw.contactRestored b s := by
  cases b <;> cases s <;> decide

theorem camp_access_not_tent_access_and_unappointed_inner_entry_denied :
    (ExaminationRestoration.campAdmitted .campOutsideTent &&
     ExaminationRestoration.tentWaiting .campOutsideTent) = true ∧
    AtonementBloodLife.entryGate true false true = false :=
  ⟨ExaminationRestoration.camp_entry_distinct_tent_wait,
   AtonementBloodLife.entry_rejects_unappointed⟩

theorem means_changes_birth_offering_not_named_result_and_vow_basis :
    HolinessDistinction.prescribedPair true ≠ HolinessDistinction.prescribedPair false ∧
    HolinessDistinction.namedPurificationResult (HolinessDistinction.prescribedPair true) =
      HolinessDistinction.namedPurificationResult (HolinessDistinction.prescribedPair false) ∧
    JubileeCovenantValuation.valuationBasis true = .priestAccordingToMeans :=
  ⟨HolinessDistinction.means_changes_pair, HolinessDistinction.named_result_same,
   JubileeCovenantValuation.poor_means_adjusted⟩

theorem named_residency_rules_agree (m d : Nat)
    (c : AppointedTimesEquitableLaw.CaseKind) (j : Bool) :
    AtonementBloodLife.annualObligation .native m d = AtonementBloodLife.annualObligation .sojourner m d ∧
    AppointedTimesEquitableLaw.statedOutcome .native c = AppointedTimesEquitableLaw.statedOutcome .sojourner c ∧
    JubileeCovenantValuation.debtServantReleased .israelite j = JubileeCovenantValuation.debtServantReleased .resident j :=
  ⟨AtonementBloodLife.annual_obligation_scope_equal m d,
   AppointedTimesEquitableLaw.one_rule_for_resident_and_native c,
   JubileeCovenantValuation.holder_independent_release j⟩

theorem discipline_and_nonannulment_compatible :
    JubileeCovenantValuation.explicitlyLinked .disobedience .discipline = true ∧
    JubileeCovenantValuation.covenantAnnulledInExile = false :=
  ⟨JubileeCovenantValuation.disobedience_discipline_link, JubileeCovenantValuation.exile_not_annulment⟩

theorem equal_love_not_identical_property_class :
    HolinessJusticePriesthood.loveRequired .native = HolinessJusticePriesthood.loveRequired .sojourner ∧
    JubileeCovenantValuation.jubileeDisposition .ancestralField ≠ JubileeCovenantValuation.jubileeDisposition .walledHouse :=
  ⟨HolinessJusticePriesthood.love_scope_equal, JubileeCovenantValuation.field_and_walled_house_differ⟩

end ScriptureLean.Studies.Leviticus.BookReconciliation
