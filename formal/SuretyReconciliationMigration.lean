import Init
namespace ScriptureLean.Genesis.SuretyReconciliationMigration

def Identifies {α β γ : Type} (obs : α → β) (target : α → γ) : Prop :=
  ∀ x y, obs x = obs y → target x = target y

theorem nonidentification {α β γ : Type} (obs : α → β) (target : α → γ)
    (x y : α) (h : obs x = obs y) (hne : target x ≠ target y) :
    ¬ Identifies obs target := fun hi => hne (hi x y h)

inductive CupOrigin | planted | stolen deriving DecidableEq
structure CupCase where
  found : Bool
  origin : CupOrigin
  priorWrong : Bool
  deriving DecidableEq

theorem possession_not_identification_of_theft :
    ¬ Identifies CupCase.found CupCase.origin :=
  nonidentification _ _ ⟨true,.planted,false⟩ ⟨true,.stolen,false⟩ rfl (by decide)
theorem present_evidence_not_identification_of_prior_wrong :
    ¬ Identifies CupCase.found CupCase.priorWrong :=
  nonidentification _ _ ⟨true,.planted,false⟩ ⟨true,.planted,true⟩ rfl (by decide)

structure Inquiry where
  observedCup : Bool
  assertsDivination : Bool
  usedDivination : Bool
  deriving DecidableEq

theorem assertion_not_identification_of_method :
    ¬ Identifies Inquiry.assertsDivination Inquiry.usedDivination :=
  nonidentification _ _ ⟨true,true,false⟩ ⟨true,true,true⟩ rfl (by decide)
theorem finding_compatible_with_prior_placement :
    ∃ c : CupCase, c.found = true ∧ c.origin = .planted :=
  ⟨⟨true,.planted,false⟩,rfl,rfl⟩

inductive Person | judah | benjamin deriving DecidableEq
def actualCupBearer := Person.benjamin
def proposedBearer := Person.judah

theorem substitute_distinct_from_cup_bearer : proposedBearer ≠ actualCupBearer := by decide

structure Liability where
  borrower : Person
  guarantor : Person
  returned : Bool
  accepted : Bool
  deriving DecidableEq

def guaranteedDefault (s : Liability) := s.accepted && !s.returned
theorem fulfillment_precludes_guaranteed_default (s : Liability) (h : s.returned = true) :
    guaranteedDefault s = false := by simp [guaranteedDefault,h]
theorem accepted_surety_exposes_guarantor_on_default :
    guaranteedDefault ⟨.benjamin,.judah,false,true⟩ = true := rfl

structure Offer where
  offered : Bool
  accepted : Bool
  transferExecuted : Bool
  deriving DecidableEq

theorem offer_not_identification_of_execution :
    ¬ Identifies Offer.offered Offer.transferExecuted :=
  nonidentification _ _ ⟨true,false,false⟩ ⟨true,true,true⟩ rfl (by decide)

def burden (detained : Person) (p : Person) : Nat := if detained = p then 1 else 0
theorem substitution_reallocates_burden :
    burden .benjamin .benjamin = 1 ∧ burden .judah .benjamin = 0 ∧
    burden .judah .judah = 1 := by decide
theorem substitution_preserves_single_burden :
    burden .benjamin .benjamin + burden .benjamin .judah =
    burden .judah .benjamin + burden .judah .judah := by decide

structure Conduct where
  couldDepart : Bool
  stayedWithBrother : Bool
  personallyOffers : Bool
  deriving DecidableEq
theorem permitted_departure_compatible_with_solidarity :
    ∃ c : Conduct, c.couldDepart = true ∧ c.stayedWithBrother = true :=
  ⟨⟨true,true,true⟩,rfl,rfl⟩

structure Relation where
  fatherDistress : Bool
  sonAbsent : Bool
  fatherDies : Bool
  deriving DecidableEq
theorem distress_prediction_not_identification_of_outcome :
    ¬ Identifies (fun r : Relation => (r.fatherDistress,r.sonAbsent)) Relation.fatherDies :=
  nonidentification _ _ ⟨true,true,false⟩ ⟨true,true,true⟩ rfl (by decide)

structure Agency where
  humanSold : Bool
  divineSent : Bool
  humanIntendedHarm : Bool
  intendedPreservation : Bool
  deriving DecidableEq

theorem human_sale_and_divine_sending_compatible :
    ∃ a : Agency, a.humanSold = true ∧ a.divineSent = true :=
  ⟨⟨true,true,true,true⟩,rfl,rfl⟩
theorem divergent_purposes_compatible :
    ∃ a : Agency, a.humanIntendedHarm = true ∧ a.intendedPreservation = true :=
  ⟨⟨true,true,true,true⟩,rfl,rfl⟩
theorem preservation_not_identification_of_human_intention :
    ¬ Identifies Agency.intendedPreservation Agency.humanIntendedHarm :=
  nonidentification _ _ ⟨true,true,true,true⟩ ⟨true,true,false,true⟩ rfl (by decide)
theorem famine_elapsed_remaining_match_forecast : 2 + 5 = (7 : Nat) := by decide

structure Disclosure where
  selfIdentifies : Bool
  hearSound : Bool
  seeIdentity : Bool
  deriving DecidableEq
theorem hearing_not_identification_of_direct_witness :
    ¬ Identifies Disclosure.hearSound Disclosure.seeIdentity :=
  nonidentification _ _ ⟨true,true,false⟩ ⟨true,true,true⟩ rfl (by decide)

structure ReportCase where
  reportAlive : Bool
  wagonsVisible : Bool
  josephAlive : Bool
  deriving DecidableEq
theorem testimony_alone_not_identification :
    ¬ Identifies ReportCase.reportAlive ReportCase.josephAlive :=
  nonidentification _ _ ⟨true,false,true⟩ ⟨true,false,false⟩ rfl (by decide)
theorem corroboration_not_automatic_identification :
    ¬ Identifies (fun r : ReportCase => (r.reportAlive,r.wagonsVisible)) ReportCase.josephAlive :=
  nonidentification _ _ ⟨true,true,true⟩ ⟨true,true,false⟩ rfl (by decide)
theorem authenticated_corroboration_conditional (r : ReportCase)
    (h : r.wagonsVisible = true → r.josephAlive = true)
    (v : r.wagonsVisible = true) : r.josephAlive = true := h v

structure Migration where
  authorizedDeparture : Bool
  promisedReturn : Bool
  diedInEgypt : Bool
  buriedInCanaan : Bool
  deriving DecidableEq
theorem descent_compatible_with_promised_return :
    ∃ m : Migration, m.authorizedDeparture = true ∧ m.promisedReturn = true :=
  ⟨⟨true,true,true,true⟩,rfl,rfl⟩
theorem death_compatible_with_burial_return :
    ∃ m : Migration, m.diedInEgypt = true ∧ m.buriedInCanaan = true :=
  ⟨⟨true,true,true,true⟩,rfl,rfl⟩

def hebrewSubtotals : List Nat := [33,16,14,7]
def sweteSubtotals : List Nat := [33,16,18,7]
def censusTotal (xs : List Nat) := xs.foldl (· + ·) 0
theorem hebrew_subtotals_match_report : censusTotal hebrewSubtotals = 70 := by decide
theorem hebrew_traveler_household_scope : 66 + 1 + 1 + 2 = (70 : Nat) := by decide
theorem swete_traveler_plus_reported_egypt_group : 66 + 9 = (75 : Nat) := by decide
theorem swete_subtotals_distinct_from_reported_total :
    censusTotal sweteSubtotals = 74 ∧ censusTotal sweteSubtotals ≠ 75 := by decide
theorem distinct_edition_counts_preserved : (70 : Nat) ≠ 75 := by decide

structure CensusScope where
  descendants : Nat
  wives : Nat
  deriving DecidableEq
theorem descendant_total_not_identification_of_travel_party :
    ¬ Identifies CensusScope.descendants (fun c => c.descendants + c.wives) :=
  nonidentification _ _ ⟨66,0⟩ ⟨66,1⟩ rfl (by decide)

structure Occupation where
  shepherd : Bool
  livestockKeeper : Bool
  deriving DecidableEq
theorem shepherd_report_compatible_with_livestock_report :
    ∃ o : Occupation, o.shepherd = true ∧ o.livestockKeeper = true :=
  ⟨⟨true,true⟩,rfl,rfl⟩
theorem livestock_report_not_identification_of_specific_role :
    ¬ Identifies Occupation.livestockKeeper Occupation.shepherd :=
  nonidentification _ _ ⟨true,true⟩ ⟨false,true⟩ rfl (by decide)

end ScriptureLean.Genesis.SuretyReconciliationMigration
