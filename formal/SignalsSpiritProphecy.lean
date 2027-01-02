import ScriptureLean.Studies.Numbers.DedicationConsecrationGuidance
namespace ScriptureLean.Studies.Numbers.SignalsSpiritProphecy
open ScriptureLean.Studies.Numbers.CensusCampLevites
open ScriptureLean.Studies.Numbers.DedicationConsecrationGuidance
-- 10:2–10. Named signal protocols: no general authorization inferred.
inductive Call where | bothPlain | onePlain | firstAlarm | secondAlarm | thirdAlarm | fourthAlarm deriving DecidableEq, Repr
inductive Recipient where | congregation | chiefs | east | south | southwest | west | north deriving DecidableEq, Repr
def recipient (w : Witness) : Call → Option Recipient
  | .bothPlain => some .congregation | .onePlain => some .chiefs | .firstAlarm => some .east
  | .secondAlarm => some (if w = .hebrew then .south else .southwest)
  | .thirdAlarm => if w = .swete then some .west else none
  | .fourthAlarm => if w = .swete then some .north else none
theorem both_assembly (w : Witness) : recipient w .bothPlain = some .congregation := rfl
theorem one_chiefs (w : Witness) : recipient w .onePlain = some .chiefs := rfl
theorem assembly_distinct (w : Witness) : recipient w .bothPlain ≠ recipient w .onePlain := by change some Recipient.congregation ≠ some Recipient.chiefs; decide
theorem first_alarm_east (w : Witness) : recipient w .firstAlarm = some .east := rfl
theorem second_alarm_hebrew : recipient .hebrew .secondAlarm = some .south := rfl
theorem second_alarm_swete : recipient .swete .secondAlarm = some .southwest := rfl
theorem second_alarm_differs : recipient .hebrew .secondAlarm ≠ recipient .swete .secondAlarm := by decide
theorem third_alarm_swete_only : recipient .hebrew .thirdAlarm = none ∧ recipient .swete .thirdAlarm = some .west := by decide
theorem fourth_alarm_swete_only : recipient .hebrew .fourthAlarm = none ∧ recipient .swete .fourthAlarm = some .north := by decide
def alarm (c : Call) : Bool := match c with | .bothPlain | .onePlain => false | _ => true
theorem assembly_no_alarm : alarm .bothPlain = false := rfl
theorem chiefs_no_alarm : alarm .onePlain = false := rfl
theorem march_alarms (c : Call) (h : alarm c = true) : c ≠ .bothPlain ∧ c ≠ .onePlain := by cases c <;> simp_all [alarm]
def trumpetAssigned : Role → Bool := priesthoodAssigned
theorem priest_trumpet : trumpetAssigned .aaronite = true := rfl
theorem levite_not_named_trumpeter : trumpetAssigned .leviteCustodian = false := rfl
-- 10:14–25. Chapter 2 camp ordering remains when Levite transport is refined.
inductive Stage where | judah | framework | reuben | holyCargo | ephraim | dan deriving DecidableEq, Repr
def march : List Stage := [.judah,.framework,.reuben,.holyCargo,.ephraim,.dan]
def campProjection : Stage → Option Camp
  | .judah => some .judah | .framework | .holyCargo => none | .reuben => some .reuben | .ephraim => some .ephraim | .dan => some .dan
def priorProjection : MarchStage → Option Camp
  | .judah => some .judah | .reuben => some .reuben | .tentLevites => none | .ephraim => some .ephraim | .dan => some .dan
theorem march_camp_order_preserved : march.filterMap campProjection = orderedMarch.filterMap priorProjection := by decide
theorem framework_precedes_holy_cargo : march[1]? = some .framework ∧ march[3]? = some .holyCargo := by decide
theorem dan_rear : march.getLast? = some .dan := rfl
theorem judah_first : march.head? = some .judah := rfl
theorem camp_membership_preserved : (march.filterMap campProjection).flatMap campTribes = (orderedMarch.filterMap priorProjection).flatMap campTribes := by decide
theorem cloud_departure_agrees (days : Nat) : direction .lifted days = .depart := rfl
theorem cloud_rest_agrees (days : Nat) : direction .rests days = .camp := rfl
-- 11:14–29. Burden-sharing, divine gift, and location are distinct relations.
inductive Person where | moses | tentElder | eldad | medad | joshua deriving DecidableEq, Repr
def listedElder : Person → Bool | .tentElder | .eldad | .medad => true | _ => false
def atTent : Person → Bool | .moses | .tentElder => true | _ => false
def namedElderRuach : Person → Bool := listedElder
def namedElderProphecy : Person → Bool := namedElderRuach
theorem eldad_registered : listedElder .eldad = true := rfl
theorem medad_registered : listedElder .medad = true := rfl
theorem eldad_not_at_tent : atTent .eldad = false := rfl
theorem medad_not_at_tent : atTent .medad = false := rfl
theorem camp_eldad_prophecy : namedElderProphecy .eldad = true := rfl
theorem camp_medad_prophecy : namedElderProphecy .medad = true := rfl
theorem tent_presence_not_necessary : ∃ p : Person, namedElderProphecy p = true ∧ atTent p = false := ⟨.eldad,rfl,rfl⟩
theorem tent_presence_not_sufficient_for_named_elder : ∃ p : Person, atTent p = true ∧ listedElder p = false := ⟨.moses,rfl,rfl⟩
-- Count ambiguity: not asserted which reading of the narrative is correct.
inductive CountReading where | inclusiveRegister | seventyAtTentPlusTwo deriving DecidableEq, Repr
def registeredTotal : CountReading → Nat | .inclusiveRegister => 70 | .seventyAtTentPlusTwo => 72
def tentTotal : CountReading → Nat | .inclusiveRegister => 68 | .seventyAtTentPlusTwo => 70
theorem both_count_readings_two_in_camp (r : CountReading) : tentTotal r + 2 = registeredTotal r := by cases r <;> decide
theorem distinct_count_readings : registeredTotal .inclusiveRegister ≠ registeredTotal .seventyAtTentPlusTwo := by decide
def sharedBurden (eldersAssigned : Bool) : Bool := eldersAssigned
theorem shared_burden_when_assigned : sharedBurden true = true := rfl
theorem sole_burden_before_assignment : sharedBurden false = false := rfl
-- Ruach and pneuma are attested in both contexts; event roles differ by co-text.
inductive RuachContext where | eldersGift | campGift | wishedGift | quailWind deriving DecidableEq, Repr
inductive Effect where | prophetic | hopedProphetic | quailTransport deriving DecidableEq, Repr
def lexicalKey (_ : RuachContext) : Nat := 7307
def textualEffect : RuachContext → Effect
  | .eldersGift | .campGift => .prophetic | .wishedGift => .hopedProphetic | .quailWind => .quailTransport
theorem same_lexeme_gift_wind : lexicalKey .eldersGift = lexicalKey .quailWind := rfl
theorem different_effect_gift_wind : textualEffect .eldersGift ≠ textualEffect .quailWind := by decide
theorem lexical_key_does_not_determine_effect : ∃ a b : RuachContext, lexicalKey a = lexicalKey b ∧ textualEffect a ≠ textualEffect b := ⟨.eldersGift,.quailWind,rfl,by decide⟩
theorem same_effect_in_camp : textualEffect .eldersGift = textualEffect .campGift := rfl
theorem wish_not_attested_actualization : textualEffect .wishedGift ≠ textualEffect .eldersGift := by decide
-- 12:6–8 named contrasts; neither phenomenology nor divine ontology inferred.
inductive Relation where | ordinaryProphet | moses deriving DecidableEq, Repr
inductive Mode where | visionDream | mouthToMouth deriving DecidableEq, Repr
def mode : Relation → Mode | .ordinaryProphet => .visionDream | .moses => .mouthToMouth
def riddleExcluded : Relation → Bool | .moses => true | .ordinaryProphet => false
def faithfulHouseExplicit : Relation → Bool | .moses => true | .ordinaryProphet => false
inductive Seen where | form | glory deriving DecidableEq, Repr
def seen : Witness → Seen | .hebrew => .form | .swete => .glory
theorem modes_distinct : mode .ordinaryProphet ≠ mode .moses := by decide
theorem moses_mouth_to_mouth : mode .moses = .mouthToMouth := rfl
theorem prophet_vision_dream : mode .ordinaryProphet = .visionDream := rfl
theorem moses_riddle_excluded : riddleExcluded .moses = true := rfl
theorem moses_faithful_house : faithfulHouseExplicit .moses = true := rfl
theorem form_glory_difference : seen .hebrew ≠ seen .swete := by decide
-- 12:14–16: seven days outside; camp waits for actual readmission.
def prescribedDays : Nat := 7
def campWait (readmitted : Bool) := !readmitted
theorem seven_days : prescribedDays = 7 := rfl
theorem camp_waits_before_return : campWait false = true := rfl
theorem readmission_clears_wait : campWait true = false := rfl
theorem departure_condition (r : Bool) (h : campWait r = false) : r = true := by cases r <;> simp_all [campWait]
end ScriptureLean.Studies.Numbers.SignalsSpiritProphecy
