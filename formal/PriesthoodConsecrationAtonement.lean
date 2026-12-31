import Std
namespace ScriptureLean.Exodus.PriesthoodConsecrationAtonement

inductive Person where | aaron | nadab | abihu | eleazar | ithamar | other deriving DecidableEq
def namedPriest : Person → Bool
  | .other => false | _ => true
theorem aaron_named : namedPriest .aaron = true := rfl
theorem four_sons_named : namedPriest .nadab = true ∧ namedPriest .abihu = true ∧ namedPriest .eleazar = true ∧ namedPriest .ithamar = true := by decide
theorem unnamed_not_certified : namedPriest .other = false := rfl

/-- The named representations have different loci and roles. -/
inductive Locus where | shoulder | heart | forehead deriving DecidableEq
inductive Burden where | namesMemorial | judgment | sacredGiftIniquity deriving DecidableEq
def carries : Burden → List Locus
  | .namesMemorial => [.shoulder,.heart] | .judgment => [.heart] | .sacredGiftIniquity => [.forehead]
theorem names_on_shoulders : Locus.shoulder ∈ carries .namesMemorial := by decide
theorem names_on_heart : Locus.heart ∈ carries .namesMemorial := by decide
theorem judgment_on_heart : carries .judgment = [.heart] := rfl
theorem gift_iniquity_forehead : carries .sacredGiftIniquity = [.forehead] := rfl
theorem gift_burden_distinct_from_judgment : carries .sacredGiftIniquity ≠ carries .judgment := by decide
def shoulderNames : Nat × Nat := (6,6)
def breastpieceRows : List Nat := [3,3,3,3]
theorem shoulder_twelve_names : shoulderNames.1 + shoulderNames.2 = 12 := rfl
theorem breastpiece_twelve_stones : breastpieceRows.sum = 12 := rfl
theorem equal_representation_counts : shoulderNames.1 + shoulderNames.2 = breastpieceRows.sum := rfl

/-- A scoped precondition check for service, not a guarantee of immunity. -/
structure ServicePreparation where
  garments : Bool
  handsWashed : Bool
  feetWashed : Bool
  deriving DecidableEq
def serviceReady (s : ServicePreparation) : Bool := s.garments && s.handsWashed && s.feetWashed
theorem no_garments_blocks (s : ServicePreparation) (h : s.garments = false) : serviceReady s = false := by simp [serviceReady,h]
theorem no_hand_wash_blocks (s : ServicePreparation) (h : s.handsWashed = false) : serviceReady s = false := by simp [serviceReady,h]
theorem no_foot_wash_blocks (s : ServicePreparation) (h : s.feetWashed = false) : serviceReady s = false := by simp [serviceReady,h]
theorem named_guard_all_present : serviceReady ⟨true,true,true⟩ = true := rfl

inductive Rite where | bull | firstRam | secondRam deriving DecidableEq
inductive RiteRole where | purificationOffering | wholeBurntOffering | installationRam deriving DecidableEq
def riteRole : Rite → RiteRole
  | .bull => .purificationOffering | .firstRam => .wholeBurntOffering | .secondRam => .installationRam
theorem bull_purification : riteRole .bull = .purificationOffering := rfl
theorem first_ram_whole : riteRole .firstRam = .wholeBurntOffering := rfl
theorem second_ram_installation : riteRole .secondRam = .installationRam := rfl
theorem rams_distinct_roles : riteRole .firstRam ≠ riteRole .secondRam := by decide
inductive BloodLocus where | horns | base | surroundingAltar | rightEar | rightThumb | rightToe | garments | persons deriving DecidableEq
def application : Rite → List BloodLocus
  | .bull => [.horns,.base]
  | .firstRam => [.surroundingAltar]
  | .secondRam => [.rightEar,.rightThumb,.rightToe,.surroundingAltar,.garments,.persons]
theorem bull_horns_and_base : application .bull = [.horns,.base] := rfl
theorem first_ram_around_altar : application .firstRam = [.surroundingAltar] := rfl
theorem second_ram_right_ear : BloodLocus.rightEar ∈ application .secondRam := by decide
theorem second_ram_right_thumb : BloodLocus.rightThumb ∈ application .secondRam := by decide
theorem second_ram_right_toe : BloodLocus.rightToe ∈ application .secondRam := by decide
theorem second_ram_garments : BloodLocus.garments ∈ application .secondRam := by decide
theorem no_bull_garment_application : BloodLocus.garments ∉ application .bull := by decide

inductive InstallationStep where | wash | clothe | anoint | bull | firstRam | secondRam deriving DecidableEq
def rank : InstallationStep → Nat
  | .wash => 0 | .clothe => 1 | .anoint => 2 | .bull => 3 | .firstRam => 4 | .secondRam => 5
theorem wash_before_clothe : rank .wash < rank .clothe := by decide
theorem clothe_before_anoint : rank .clothe < rank .anoint := by decide
theorem bull_before_first_ram : rank .bull < rank .firstRam := by decide
theorem first_before_second_ram : rank .firstRam < rank .secondRam := by decide
inductive MealParticipant where | priest | outsider deriving DecidableEq
def mayEat (p : MealParticipant) (overnight : Bool) : Bool :=
  match p with | .outsider => false | .priest => !overnight
theorem priest_fresh_meal : mayEat .priest false = true := rfl
theorem outsider_not_meal (b : Bool) : mayEat .outsider b = false := rfl
theorem leftover_not_meal (p : MealParticipant) : mayEat p true = false := by cases p <;> rfl

inductive Cycle where | installation | altarPurification | dailyBurnt | dailyIncense | yearlyIncenseAtonement deriving DecidableEq
inductive Schedule where | sevenDays | morningEvening | annually deriving DecidableEq
def schedule : Cycle → Schedule
  | .installation => .sevenDays | .altarPurification => .sevenDays
  | .dailyBurnt => .morningEvening | .dailyIncense => .morningEvening | .yearlyIncenseAtonement => .annually
theorem installation_seven_days : schedule .installation = .sevenDays := rfl
theorem altar_purification_seven_days : schedule .altarPurification = .sevenDays := rfl
theorem daily_burnt_twice : schedule .dailyBurnt = .morningEvening := rfl
theorem daily_incense_twice : schedule .dailyIncense = .morningEvening := rfl
theorem annual_atonement_distinct : schedule .yearlyIncenseAtonement ≠ schedule .dailyIncense := by decide

/-- Different named uses of the k-p-r root; no claim of universal mechanism. -/
inductive Target where | installationPersons | altar | incenseHorns | censusLife deriving DecidableEq
inductive Means where | consecrationMealRite | purificationOffering | annualBlood | ransomMoney deriving DecidableEq
def namedMeans : Target → Means
  | .installationPersons => .consecrationMealRite | .altar => .purificationOffering
  | .incenseHorns => .annualBlood | .censusLife => .ransomMoney
theorem persons_installation_means : namedMeans .installationPersons = .consecrationMealRite := rfl
theorem altar_purification_means : namedMeans .altar = .purificationOffering := rfl
theorem horns_annual_blood : namedMeans .incenseHorns = .annualBlood := rfl
theorem census_ransom_money : namedMeans .censusLife = .ransomMoney := rfl
theorem census_not_horns_means : namedMeans .censusLife ≠ namedMeans .incenseHorns := by decide

inductive Wealth where | rich | poor deriving DecidableEq
def eligible (age : Nat) (enumerated : Bool) : Bool := enumerated && decide (20 ≤ age)
def ransomGerah (w : Wealth) : Nat := 10
theorem census_age_twenty : eligible 20 true = true := by decide
theorem census_under_twenty (n : Nat) (h : n < 20) : eligible n true = false := by simp [eligible, Nat.not_le.mpr h]
theorem census_not_enumerated (n : Nat) : eligible n false = false := rfl
theorem rich_poor_equal : ransomGerah .rich = ransomGerah .poor := rfl
theorem half_shekel_ten_gerah (w : Wealth) : 2 * ransomGerah w = 20 := by cases w <;> decide

inductive AltarUse where | prescribedIncense | strangeIncense | burnt | grain | libation deriving DecidableEq
def regularIncenseAllowed : AltarUse → Bool
  | .prescribedIncense => true | _ => false
theorem prescribed_incense_allowed : regularIncenseAllowed .prescribedIncense = true := rfl
theorem strange_incense_excluded : regularIncenseAllowed .strangeIncense = false := rfl
theorem burnt_excluded : regularIncenseAllowed .burnt = false := rfl
theorem grain_excluded : regularIncenseAllowed .grain = false := rfl
theorem libation_excluded : regularIncenseAllowed .libation = false := rfl

inductive Product where | consecrationOil | holyIncense deriving DecidableEq
inductive Use where | namedSacredUse | personalReplica deriving DecidableEq
def formulaAllowed (_ : Product) : Use → Bool | .namedSacredUse => true | .personalReplica => false
theorem oil_replica_excluded : formulaAllowed .consecrationOil .personalReplica = false := rfl
theorem incense_replica_excluded : formulaAllowed .holyIncense .personalReplica = false := rfl
theorem oil_named_use_allowed : formulaAllowed .consecrationOil .namedSacredUse = true := rfl
theorem incense_named_use_allowed : formulaAllowed .holyIncense .namedSacredUse = true := rfl

inductive Wording where | dwellAmong | beCalledAmong deriving DecidableEq
inductive Edition where | hebrew | swete deriving DecidableEq
def dwelling (e : Edition) : Wording := match e with | .hebrew => .dwellAmong | .swete => .beCalledAmong
theorem dwelling_predicates_distinct : dwelling .hebrew ≠ dwelling .swete := by decide

end ScriptureLean.Exodus.PriesthoodConsecrationAtonement
