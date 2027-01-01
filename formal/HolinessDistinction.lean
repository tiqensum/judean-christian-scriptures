namespace ScriptureLean.Studies.Leviticus.HolinessDistinction

/-- Named events in Lev 9:24 and 10:1–2; no universal causal rule. -/
inductive Event where | inauguration | foreignFire
  deriving DecidableEq
inductive Consumed where | altarOffering | priests
  deriving DecidableEq
def consumed : Event → Consumed
  | .inauguration => .altarOffering
  | .foreignFire => .priests
def commanded : Event → Bool
  | .inauguration => true
  | .foreignFire => false

theorem inauguration_consumes_offering : consumed .inauguration = .altarOffering := rfl
theorem foreign_fire_consumes_priests : consumed .foreignFire = .priests := rfl
theorem objects_consumed_differ : consumed .inauguration ≠ consumed .foreignFire := by decide
theorem foreign_fire_not_commanded : commanded .foreignFire = false := rfl

/-- Lev 10:9–11 names two distinctions and a teaching duty.
    A distinction is not a theorem equating its opposing classes. -/
inductive SacredStatus where | holy | common
  deriving DecidableEq
inductive PurityStatus where | clean | unclean
  deriving DecidableEq
structure Classification where
  sacred : SacredStatus
  purity : PurityStatus
def distinctAxes : Classification → Classification → Prop :=
  fun a b => a.sacred = b.sacred ∧ a.purity ≠ b.purity

theorem same_sacred_not_same_purity :
    ∃ a b : Classification, distinctAxes a b :=
  ⟨⟨.common, .clean⟩, ⟨.common, .unclean⟩, rfl, by decide⟩
theorem same_purity_not_same_sacred :
    ∃ a b : Classification, a.purity = b.purity ∧ a.sacred ≠ b.sacred :=
  ⟨⟨.holy, .clean⟩, ⟨.common, .clean⟩, rfl, by decide⟩

structure NearService where
  wineConsumed : Prop
  entersTent : Prop
def serviceRestriction (s : NearService) : Prop := s.entersTent → ¬ s.wineConsumed
theorem entering_restricts_wine {s} (h : serviceRestriction s) (e : s.entersTent) :
    ¬ s.wineConsumed := h e
theorem rule_does_not_assert_prior_wine : ∃ s : NearService, serviceRestriction s ∧ ¬ s.wineConsumed :=
  ⟨⟨False, True⟩, fun _ h => h, fun h => h⟩

/-- Lev 10:12–15 distinguishes named portions, place and participants.
    Swete 10:14 calls the place holy and identifies Aaron's household. -/
inductive PlaceTerm where | holy | clean
  deriving DecidableEq
inductive Portion where | grain | sharedBreastLimb
  deriving DecidableEq
inductive Edition where | hebrew | swete
def designatedPlace : Edition → Portion → PlaceTerm
  | _, .grain => .holy
  | .hebrew, .sharedBreastLimb => .clean
  | .swete, .sharedBreastLimb => .holy
theorem hebrew_grain_holy : designatedPlace .hebrew .grain = .holy := rfl
theorem hebrew_shared_clean : designatedPlace .hebrew .sharedBreastLimb = .clean := rfl
theorem swete_shared_holy : designatedPlace .swete .sharedBreastLimb = .holy := rfl
theorem shared_place_terms_differ :
    designatedPlace .hebrew .sharedBreastLimb ≠ designatedPlace .swete .sharedBreastLimb := by decide
theorem grain_place_terms_agree : designatedPlace .hebrew .grain = designatedPlace .swete .grain := rfl

/-- Scoped account of Lev 10:16–20, separating narrated response from command. -/
structure Hearing where
  priorInstruction : Prop
  circumstancePresented : Prop
  mosesAccepted : Prop
  addedDivineOracle : Prop
def narratedHearing : Hearing := ⟨True, True, True, False⟩
theorem instruction_preserved : narratedHearing.priorInstruction := trivial
theorem circumstance_presented : narratedHearing.circumstancePresented := trivial
theorem moses_acceptance_recorded : narratedHearing.mosesAccepted := trivial
theorem acceptance_not_additional_oracle : ¬ narratedHearing.addedDivineOracle := by intro h; exact h

/-- Land and water criteria formalize the named textual conjunctions, not taxonomy. -/
def landEligible (splitHoof cud : Bool) : Bool := splitHoof && cud
def waterEligible (fins scales : Bool) : Bool := fins && scales
theorem land_both : landEligible true true = true := rfl
theorem land_hoof_alone_insufficient : landEligible true false = false := rfl
theorem land_cud_alone_insufficient : landEligible false true = false := rfl
theorem land_neither : landEligible false false = false := rfl
theorem water_both : waterEligible true true = true := rfl
theorem water_fin_alone_insufficient : waterEligible true false = false := rfl
theorem water_scale_alone_insufficient : waterEligible false true = false := rfl
theorem water_neither : waterEligible false false = false := rfl
theorem land_requires_both (a b : Bool) (h : landEligible a b = true) : a = true ∧ b = true := by
  cases a <;> cases b <;> simp [landEligible] at *
theorem water_requires_both (a b : Bool) (h : waterEligible a b = true) : a = true ∧ b = true := by
  cases a <;> cases b <;> simp [waterEligible] at *

/-- Cases of contact, carrying, and consumption in Lev 11:24–25, 39–40. -/
inductive Exposure where | touch | carry | eatCarcass
  deriving DecidableEq
def untilEvening (_ : Exposure) : Bool := true
def garmentWash : Exposure → Bool
  | .touch => false
  | .carry | .eatCarcass => true
theorem contact_until_evening : untilEvening .touch = true := rfl
theorem carrying_until_evening : untilEvening .carry = true := rfl
theorem carrying_washes_garments : garmentWash .carry = true := rfl
theorem eating_carcass_washes_garments : garmentWash .eatCarcass = true := rfl
theorem distinct_washing_obligations : garmentWash .touch ≠ garmentWash .carry := by decide

def permittedAnimalCarcassContact (animalPermitted deadContact : Bool) : Bool :=
  animalPermitted && deadContact
theorem permitted_animal_dead_contact_impurity : permittedAnimalCarcassContact true true = true := rfl

inductive Material where | woodOrFabric | earthenware | ovenStand | waterCollection
  deriving DecidableEq
inductive Disposition where | washAndWait | breakObject | cleanException
  deriving DecidableEq
def disposition : Material → Disposition
  | .woodOrFabric => .washAndWait
  | .earthenware | .ovenStand => .breakObject
  | .waterCollection => .cleanException
theorem wood_or_fabric_wash_wait : disposition .woodOrFabric = .washAndWait := rfl
theorem earthen_break : disposition .earthenware = .breakObject := rfl
theorem oven_break : disposition .ovenStand = .breakObject := rfl
theorem water_collection_exception : disposition .waterCollection = .cleanException := rfl
theorem different_materials_different_disposition :
    disposition .woodOrFabric ≠ disposition .earthenware := by decide

def seedImpure (water carcass : Bool) : Bool := water && carcass
theorem dry_seed_contact_clean : seedImpure false true = false := rfl
theorem wetted_seed_contact_unclean : seedImpure true true = true := rfl
theorem moisture_without_contact_not_this_case : seedImpure true false = false := rfl

/-- Lev 12:2–8: separate periods, access condition, and means-specific offerings. -/
inductive Child where | male | female
  deriving DecidableEq
def firstPeriod : Child → Nat
  | .male => 7
  | .female => 14
def furtherPeriod : Child → Nat
  | .male => 33
  | .female => 66
def totalDays (c : Child) := firstPeriod c + furtherPeriod c
def periodComplete (c : Child) (elapsed : Nat) : Prop := totalDays c ≤ elapsed
theorem male_first_seven : firstPeriod .male = 7 := rfl
theorem female_first_fourteen : firstPeriod .female = 14 := rfl
theorem male_total_forty : totalDays .male = 40 := rfl
theorem female_total_eighty : totalDays .female = 80 := rfl
theorem eight_day_does_not_complete_period : ¬ periodComplete .male 8 := by simp [periodComplete, totalDays, firstPeriod, furtherPeriod]
theorem male_named_completion : periodComplete .male 40 := by simp [periodComplete, totalDays, firstPeriod, furtherPeriod]
theorem female_named_completion : periodComplete .female 80 := by simp [periodComplete, totalDays, firstPeriod, furtherPeriod]
theorem female_forty_incomplete : ¬ periodComplete .female 40 := by simp [periodComplete, totalDays, firstPeriod, furtherPeriod]
inductive OfferingPair where | lambAndBird | twoBirds
  deriving DecidableEq
def prescribedPair (canAffordLamb : Bool) : OfferingPair :=
  if canAffordLamb then .lambAndBird else .twoBirds
def namedPurificationResult (_ : OfferingPair) : Bool := true
theorem sufficient_means_pair : prescribedPair true = .lambAndBird := rfl
theorem limited_means_pair : prescribedPair false = .twoBirds := rfl
theorem means_changes_pair : prescribedPair true ≠ prescribedPair false := by decide
theorem named_result_same : namedPurificationResult (prescribedPair true) =
    namedPurificationResult (prescribedPair false) := rfl

end ScriptureLean.Studies.Leviticus.HolinessDistinction
