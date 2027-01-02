import ScriptureLean.Studies.Numbers.SignalsSpiritProphecy
namespace ScriptureLean.Studies.Numbers.WitnessIntercessionAccountability
open ScriptureLean.Studies.Numbers.CensusCampLevites
-- 13:2–20: twelve named tribal representatives and requested dimensions.
def spyOrder : List Tribe := [.reuben,.simeon,.judah,.issachar,.ephraim,.benjamin,.zebulun,.manasseh,.dan,.asher,.naphtali,.gad]
theorem twelve_spies : spyOrder.length = 12 := rfl
theorem spy_tribes_unique : spyOrder.Nodup := by decide
theorem spy_tribes_same_set (t : Tribe) : t ∈ spyOrder ↔ t ∈ countedTribes := by cases t <;> decide
theorem levi_not_listed : Tribe.levi ∉ spyOrder := by decide
inductive Question where | strength | number | landQuality | fortifications | fertility | trees | fruit deriving DecidableEq, Repr
def questions : List Question := [.strength,.number,.landQuality,.fortifications,.fertility,.trees,.fruit]
theorem strength_requested : Question.strength ∈ questions := by decide
theorem fruit_requested : Question.fruit ∈ questions := by decide
-- 13:27–33 separates common report and incompatible feasibility claims.
structure Report where
  fruitShown : Bool
  strongPeople : Bool
  fortifiedCities : Bool
  canEnter : Bool
  deriving DecidableEq, Repr
def calebReport : Report := ⟨true,true,true,true⟩
def otherReport : Report := ⟨true,true,true,false⟩
def observations (r : Report) := (r.fruitShown,r.strongPeople,r.fortifiedCities)
theorem shared_report_observations : observations calebReport = observations otherReport := rfl
theorem opposed_feasibility : calebReport.canEnter ≠ otherReport.canEnter := by decide
theorem observations_do_not_determine_feasibility :
    ∃ a b : Report, observations a = observations b ∧ a.canEnter ≠ b.canEnter :=
  ⟨calebReport,otherReport,rfl,by decide⟩
theorem no_deterministic_observation_only_feasibility :
    ¬ ∃ f : Bool × Bool × Bool → Bool, f (observations calebReport) = calebReport.canEnter ∧
      f (observations otherReport) = otherReport.canEnter := by
  intro ⟨f,ha,hb⟩
  rw [← shared_report_observations] at hb
  rw [ha] at hb
  contradiction
-- 13:33: attributed claims and witness omissions, not genealogy adjudication.
def anakNephilimClause : Witness → Bool | .hebrew => true | .swete => false
def ownEyesExplicit : Witness → Bool | .hebrew => true | .swete => false
theorem anak_clause_witness_differs : anakNephilimClause .hebrew ≠ anakNephilimClause .swete := by decide
theorem own_eyes_witness_differs : ownEyesExplicit .hebrew ≠ ownEyesExplicit .swete := by decide
inductive Perspective where | selfEstimate | attributedOtherEstimate deriving DecidableEq, Repr
def reportedEstimate (_ : Perspective) : String := "like grasshoppers"
theorem same_simile_distinct_perspective : reportedEstimate .selfEstimate = reportedEstimate .attributedOtherEstimate ∧
  Perspective.selfEstimate ≠ Perspective.attributedOtherEstimate := by decide
-- 14:6–10, 36–38. Named survivors versus the adverse report; no inference from votes alone.
def faithfulNamed : Tribe → Bool | .judah | .ephraim => true | _ => false
def dissenters := spyOrder.filter faithfulNamed
def adverseGroup := spyOrder.filter (fun t => !faithfulNamed t)
theorem two_named_faithful : dissenters.length = 2 := by decide
theorem ten_other_representatives : adverseGroup.length = 10 := by decide
theorem group_partition_count : dissenters.length + adverseGroup.length = spyOrder.length := by decide
theorem numerical_majority_other : dissenters.length < adverseGroup.length := by decide
theorem judah_faithful_named : faithfulNamed .judah = true := rfl
theorem ephraim_faithful_named : faithfulNamed .ephraim = true := rfl
-- 14:12,19–35 forgiveness and continued consequences attested together.
structure Outcome where
  pardon : Bool
  immediateDestructionOfWhole : Bool
  entryDeniedNamedAdultGroup : Bool
  childEntry : Bool
  deriving DecidableEq, Repr
def declaredOutcome : Outcome := ⟨true,false,true,true⟩
theorem pardon_explicit : declaredOutcome.pardon = true := rfl
theorem continued_entry_consequence : declaredOutcome.entryDeniedNamedAdultGroup = true := rfl
theorem pardon_with_consequence : declaredOutcome.pardon = true ∧ declaredOutcome.entryDeniedNamedAdultGroup = true := by decide
theorem pardon_not_total_annihilation : declaredOutcome.pardon = true ∧ declaredOutcome.immediateDestructionOfWhole = false := by decide
theorem no_entailment_pardon_erases_entry_consequence :
    ¬ (declaredOutcome.pardon = true → declaredOutcome.entryDeniedNamedAdultGroup = false) := by decide
theorem children_distinguished : declaredOutcome.childEntry = true ∧ declaredOutcome.entryDeniedNamedAdultGroup = true := by decide
-- Only named census/complaint/exception predicates, not all persons universally.
def namedDenial (counted complained excepted : Bool) (age : Nat) :=
  counted && complained && !excepted && decide (20 ≤ age)
theorem named_20_counted_complainer : namedDenial true true false 20 = true := by decide
theorem named_19_outside_gate : namedDenial true true false 19 = false := by decide
theorem count_alone_insufficient (n : Nat) : namedDenial true false false n = false := rfl
theorem named_exception (c g : Bool) (n : Nat) : namedDenial c g true n = false := by cases c <;> cases g <;> rfl
theorem denial_requires_conditions (c g e : Bool) (n : Nat) (h : namedDenial c g e n = true) :
  c = true ∧ g = true ∧ e = false ∧ 20 ≤ n := by
  cases c <;> cases g <;> cases e <;> simp_all [namedDenial]
def yearsForDays (d : Nat) : Nat := d
theorem forty_days_forty_years : yearsForDays 40 = 40 := rfl
theorem mapping_one_year_per_day (n : Nat) : yearsForDays (n+1) = yearsForDays n+1 := rfl
-- 14:40–44. Admission of offense does not grant authorization to reverse command.
def namedAscentGate (admitted authorized : Bool) := authorized
theorem admission_without_authorization : namedAscentGate true false = false := rfl
theorem gate_independent_of_admission (a b auth : Bool) : namedAscentGate a auth = namedAscentGate b auth := rfl
theorem authorization_necessary (a auth : Bool) (h : namedAscentGate a auth = true) : auth = true := h
-- 15:4–12 exact quantities in tenths of ephah and twelfths of hin.
inductive Animal where | lamb | ram | bull deriving DecidableEq, Repr
def flour : Animal → Nat | .lamb => 1 | .ram => 2 | .bull => 3
def oil : Animal → Nat | .lamb => 3 | .ram => 4 | .bull => 6
def explicitWine (w : Witness) (a : Animal) : Option Nat :=
  match w,a with | .swete,.bull => none | _,_ => some (oil a)
theorem lamb_quarter_hin : oil .lamb * 4 = 12 := by decide
theorem ram_third_hin : oil .ram * 3 = 12 := by decide
theorem bull_half_hin : oil .bull * 2 = 12 := by decide
theorem lamb_flour_tenth : flour .lamb = 1 := rfl
theorem ram_flour_two_tenths : flour .ram = 2 := rfl
theorem bull_flour_three_tenths : flour .bull = 3 := rfl
theorem bull_wine_hebrew : explicitWine .hebrew .bull = some 6 := rfl
theorem bull_wine_swete_omitted : explicitWine .swete .bull = none := rfl
theorem no_supplied_wine_swete : explicitWine .hebrew .bull ≠ explicitWine .swete .bull := by decide
def totalFlour (a : Animal) (count : Nat) := count * flour a
theorem individual_quantity_scales (a : Animal) (n : Nat) :
  totalFlour a (n+1) = totalFlour a n + flour a := by simp [totalFlour,Nat.add_mul]
inductive Residence where | native | resident deriving DecidableEq, Repr
def offeringRule (_ : Residence) (a : Animal) := (flour a,oil a)
theorem same_offering_rule (a : Animal) : offeringRule .native a = offeringRule .resident a := rfl
-- 15:22–31 named inadvertence and high-handed contempt (not exhaustive intent taxonomy).
inductive Offense where | congregationError | individualError | highHanded deriving DecidableEq, Repr
inductive Remedy where | bullAndGoat | yearlingFemaleGoat | cutOffWithGuilt deriving DecidableEq, Repr
def namedRemedy (_ : Residence) : Offense → Remedy
  | .congregationError => .bullAndGoat | .individualError => .yearlingFemaleGoat | .highHanded => .cutOffWithGuilt
theorem collective_error_distinct (r : Residence) : namedRemedy r .congregationError ≠ namedRemedy r .individualError := by change Remedy.bullAndGoat ≠ Remedy.yearlingFemaleGoat; decide
theorem high_handed_distinct (r : Residence) : namedRemedy r .individualError ≠ namedRemedy r .highHanded := by change Remedy.yearlingFemaleGoat ≠ Remedy.cutOffWithGuilt; decide
theorem same_named_remedy (o : Offense) : namedRemedy .native o = namedRemedy .resident o := rfl
def individualPardonExplicit : Witness → Bool | .hebrew => true | .swete => false
theorem individual_pardon_clause_divergence : individualPardonExplicit .hebrew ≠ individualPardonExplicit .swete := by decide
-- 15:34–36 specific judicial sequence; no inferred general sanction or motive.
inductive CaseStage where | detained | rulingReceived deriving DecidableEq, Repr
def rulingSpecified : CaseStage → Bool | .detained => false | .rulingReceived => true
theorem detention_before_ruling : rulingSpecified .detained = false := rfl
theorem ruling_after_command : rulingSpecified .rulingReceived = true := rfl
def outsideCampExplicit (w : Witness) (v : Nat) : Bool :=
  if v = 35 then w == .hebrew else if v = 36 then true else false
theorem outside_35_difference : outsideCampExplicit .hebrew 35 ≠ outsideCampExplicit .swete 35 := by decide
theorem outside_36_agreement : outsideCampExplicit .hebrew 36 = true ∧ outsideCampExplicit .swete 36 = true := by decide
-- 15:39–40 stated purpose: observation → remembrance → doing; not automatic causality.
inductive ReminderStep where | see | remember | doCommands deriving DecidableEq, Repr
def reminderOrder := [ReminderStep.see,.remember,.doCommands]
theorem see_before_remember : reminderOrder[0]? = some .see ∧ reminderOrder[1]? = some .remember := by decide
theorem remember_before_do : reminderOrder[1]? = some .remember ∧ reminderOrder[2]? = some .doCommands := by decide
end ScriptureLean.Studies.Numbers.WitnessIntercessionAccountability
