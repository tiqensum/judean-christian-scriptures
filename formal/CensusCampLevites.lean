import ScriptureLean.Studies.Leviticus.BookReconciliation
namespace ScriptureLean.Studies.Numbers.CensusCampLevites

inductive Witness where | hebrew | swete deriving DecidableEq, Repr
inductive Tribe where
  | reuben | simeon | gad | judah | issachar | zebulun | ephraim | manasseh | benjamin | dan | asher | naphtali | levi
  deriving DecidableEq, Repr
def countedTribes : List Tribe :=
  [.reuben,.simeon,.gad,.judah,.issachar,.zebulun,.ephraim,.manasseh,.benjamin,.dan,.asher,.naphtali]
def chapterOneOrder : Witness → List Tribe
  | .hebrew => countedTribes
  | .swete => [.reuben,.simeon,.judah,.issachar,.zebulun,.ephraim,.manasseh,.benjamin,.gad,.dan,.asher,.naphtali]
def censusOne (w : Witness) : Tribe → Nat
  | .reuben => 46500 | .simeon => 59300 | .gad => 45650
  | .judah => 74600 | .issachar => 54400 | .zebulun => 57400
  | .ephraim => 40500 | .manasseh => if w = .hebrew then 32200 else 32300
  | .benjamin => 35400 | .dan => 62700 | .asher => 41500 | .naphtali => 53400
  | .levi => 0
def censusTwo (w : Witness) (t : Tribe) : Nat :=
  match w,t with
  | .swete,.manasseh => 32400 | .swete,.dan => 62500
  | _,_ => censusOne .hebrew t
def sumBy (f : Tribe → Nat) (ts : List Tribe) : Nat := (ts.map f).sum
def statedMilitaryTotal (_ : Witness) : Nat := 603550
theorem military_twelve : countedTribes.length = 12 := rfl
theorem levi_not_military : Tribe.levi ∉ countedTribes := by decide
theorem hebrew_one_total : sumBy (censusOne .hebrew) countedTribes = statedMilitaryTotal .hebrew := by decide
theorem swete_one_component_total : sumBy (censusOne .swete) countedTribes = 603650 := by decide
theorem swete_one_total_mismatch : sumBy (censusOne .swete) countedTribes ≠ statedMilitaryTotal .swete := by decide
theorem order_differs : chapterOneOrder .hebrew ≠ chapterOneOrder .swete := by decide
theorem gad_hebrew_third : (chapterOneOrder .hebrew)[2]? = some .gad := rfl
theorem gad_swete_ninth : (chapterOneOrder .swete)[8]? = some .gad := rfl
theorem census_one_manasseh_differs : censusOne .hebrew .manasseh ≠ censusOne .swete .manasseh := by decide
theorem hebrew_same_counts (t : Tribe) : censusOne .hebrew t = censusTwo .hebrew t := by cases t <;> rfl
theorem swete_manasseh_changes : censusOne .swete .manasseh = 32300 ∧ censusTwo .swete .manasseh = 32400 := by decide
theorem swete_dan_changes : censusOne .swete .dan = 62700 ∧ censusTwo .swete .dan = 62500 := by decide

inductive Camp where | judah | reuben | ephraim | dan deriving DecidableEq, Repr
def campTribes : Camp → List Tribe
  | .judah => [.judah,.issachar,.zebulun]
  | .reuben => [.reuben,.simeon,.gad]
  | .ephraim => [.ephraim,.manasseh,.benjamin]
  | .dan => [.dan,.asher,.naphtali]
def campSum (w : Witness) (c : Camp) := sumBy (censusTwo w) (campTribes c)
def statedCamp : Camp → Nat
  | .judah => 186400 | .reuben => 151450 | .ephraim => 108100 | .dan => 157600
def statedCampTotal : Nat := statedCamp .judah + statedCamp .reuben + statedCamp .ephraim + statedCamp .dan
theorem hebrew_camp_exact (c : Camp) : campSum .hebrew c = statedCamp c := by cases c <;> decide
theorem swete_judah_exact : campSum .swete .judah = statedCamp .judah := by decide
theorem swete_reuben_exact : campSum .swete .reuben = statedCamp .reuben := by decide
theorem swete_ephraim_component_total : campSum .swete .ephraim = 108300 := by decide
theorem swete_dan_component_total : campSum .swete .dan = 157400 := by decide
theorem swete_ephraim_mismatch : campSum .swete .ephraim ≠ statedCamp .ephraim := by decide
theorem swete_dan_mismatch : campSum .swete .dan ≠ statedCamp .dan := by decide
theorem stated_camps_reconcile_total : statedCampTotal = 603550 := by decide
theorem swete_two_component_total : sumBy (censusTwo .swete) countedTribes = statedMilitaryTotal .swete := by decide
theorem swete_two_grand_total_not_sufficient_for_subtotals :
    sumBy (censusTwo .swete) countedTribes = statedMilitaryTotal .swete ∧
      campSum .swete .ephraim ≠ statedCamp .ephraim ∧ campSum .swete .dan ≠ statedCamp .dan := by decide
inductive Direction where | east | south | west | north | southEast | southWest deriving DecidableEq, Repr
def campDirection (w : Witness) : Camp → Direction
  | .judah => if w = .hebrew then .east else .southEast
  | .reuben => if w = .hebrew then .south else .southWest
  | .ephraim => .west | .dan => .north
theorem judah_direction_diverges : campDirection .hebrew .judah ≠ campDirection .swete .judah := by decide
theorem reuben_direction_diverges : campDirection .hebrew .reuben ≠ campDirection .swete .reuben := by decide
inductive MarchStage where | judah | reuben | tentLevites | ephraim | dan deriving DecidableEq, Repr
def orderedMarch : List MarchStage := [.judah,.reuben,.tentLevites,.ephraim,.dan]
theorem first_camp_judah : orderedMarch[0]? = some .judah := rfl
theorem tent_between_camps : orderedMarch[2]? = some .tentLevites := rfl
theorem last_camp_dan : orderedMarch[4]? = some .dan := rfl

-- Membership gates describe named census classes only; no universal census or role authorization.
def militaryEligible (male nonLevi eligibleForHost : Bool) (years : Nat) :=
  male && nonLevi && eligibleForHost && decide (20 ≤ years)
def leviteCountEligible (male levi : Bool) (months : Nat) := male && levi && decide (1 ≤ months)
def firstbornCountEligible (male firstbornIsrael : Bool) (months : Nat) := male && firstbornIsrael && decide (1 ≤ months)
theorem military_twenty : militaryEligible true true true 20 = true := by decide
theorem military_nineteen : militaryEligible true true true 19 = false := by decide
theorem military_excludes_levi (a b : Bool) (n : Nat) : militaryEligible a false b n = false := by cases a <;> rfl
theorem levite_one_month : leviteCountEligible true true 1 = true := by decide
theorem levite_under_month : leviteCountEligible true true 0 = false := by decide
theorem firstborn_one_month : firstbornCountEligible true true 1 = true := by decide
theorem census_scope_distinct :
    leviteCountEligible true true 1 = true ∧ militaryEligible true false true 20 = false := by decide
inductive Role where | aaronite | leviteCustodian | other deriving DecidableEq, Repr
def priesthoodAssigned : Role → Bool | .aaronite => true | _ => false
def leviteServiceAssigned : Role → Bool | .leviteCustodian => true | _ => false
theorem levite_service_not_priest_assignment : leviteServiceAssigned .leviteCustodian = true ∧ priesthoodAssigned .leviteCustodian = false := by decide
theorem aaronite_priesthood_assigned : priesthoodAssigned .aaronite = true := rfl

inductive Clan where | gershon | kohath | merari deriving DecidableEq, Repr
def clanCount (w : Witness) : Clan → Nat
  | .gershon => 7500 | .kohath => 8600 | .merari => if w = .hebrew then 6200 else 6050
def clanSum (w : Witness) := clanCount w .gershon + clanCount w .kohath + clanCount w .merari
def statedLevites (_ : Witness) : Nat := 22000
theorem hebrew_clans_sum : clanSum .hebrew = 22300 := by decide
theorem swete_clans_sum : clanSum .swete = 22150 := by decide
theorem hebrew_clans_disagree : clanSum .hebrew ≠ statedLevites .hebrew := by decide
theorem swete_clans_disagree : clanSum .swete ≠ statedLevites .swete := by decide
theorem merari_witness_differs : clanCount .hebrew .merari ≠ clanCount .swete .merari := by decide
inductive Charge where | textiles | sacredFurnishings | structuralFrames deriving DecidableEq, Repr
def primaryCharge : Clan → Charge | .gershon => .textiles | .kohath => .sacredFurnishings | .merari => .structuralFrames
theorem gershon_kohath_charge_distinct : primaryCharge .gershon ≠ primaryCharge .kohath := by decide
theorem kohath_merari_charge_distinct : primaryCharge .kohath ≠ primaryCharge .merari := by decide
def firstbornTotal : Nat := 22273
def namedExcess : Nat := 273
def sanctuaryShekelsPerExcess : Nat := 5
def namedSilver : Nat := 1365
theorem named_excess_reconciles (w : Witness) : firstbornTotal - statedLevites w = namedExcess := by cases w <;> decide
theorem named_silver_reconciles : namedExcess * sanctuaryShekelsPerExcess = namedSilver := by decide
theorem hebrew_component_excess_not_named : firstbornTotal - clanSum .hebrew ≠ namedExcess := by decide
theorem swete_component_excess_not_named : firstbornTotal - clanSum .swete = 123 ∧ firstbornTotal - clanSum .swete ≠ namedExcess := by decide
theorem use_stated_total_not_silent_component_repair :
    firstbornTotal - statedLevites .hebrew = namedExcess ∧
    firstbornTotal - clanSum .hebrew ≠ namedExcess := by decide
inductive Substitution where | personForFirstborn | livestockForLivestock | silverForExcess deriving DecidableEq, Repr
def substitution (isLivestock excessPerson : Bool) : Substitution :=
  if isLivestock then .livestockForLivestock else if excessPerson then .silverForExcess else .personForFirstborn
theorem persons_substitute_firstborn : substitution false false = .personForFirstborn := rfl
theorem livestock_substitution_separate : substitution true false ≠ substitution false false := by decide
theorem excess_silver_separate : substitution false true = .silverForExcess := rfl

end ScriptureLean.Studies.Numbers.CensusCampLevites
