import ScriptureLean.Studies.Numbers.CensusCampLevites
import ScriptureLean.Studies.Numbers.SanctuaryRestitutionNazirite
import ScriptureLean.Studies.Numbers.DedicationConsecrationGuidance
import ScriptureLean.Studies.Numbers.SignalsSpiritProphecy
import ScriptureLean.Studies.Numbers.WitnessIntercessionAccountability
import ScriptureLean.Studies.Numbers.AuthorityMediationInheritance
import ScriptureLean.Studies.Numbers.PurificationMeribahSerpent
import ScriptureLean.Studies.Numbers.BalaamBlessingOracles
import ScriptureLean.Studies.Numbers.PeorCensusSuccession
import ScriptureLean.Studies.Numbers.AppointedOfferingsVows
import ScriptureLean.Studies.Numbers.AccountabilityInheritanceJourney
import ScriptureLean.Studies.Numbers.BoundariesRefugeInheritance
namespace ScriptureLean.Studies.Numbers.NumbersBookReconciliation
theorem tribal_units_match_census : BoundariesRefugeInheritance.westHalfUnits + BoundariesRefugeInheritance.eastHalfUnits = 2 * CensusCampLevites.countedTribes.length := by decide
theorem tribal_dedication_and_allocation : DedicationConsecrationGuidance.leaders.length = CensusCampLevites.countedTribes.length := by decide
theorem military_censuses_distinct : CensusCampLevites.statedMilitaryTotal .hebrew = 603550 ∧ PeorCensusSuccession.statedSecondTotal .hebrew = 601730 := by decide
theorem first_census_swete_gap : CensusCampLevites.sumBy (CensusCampLevites.censusOne .swete) CensusCampLevites.countedTribes = 603650 := by decide
theorem second_census_swete_gap : PeorCensusSuccession.componentTotal .swete = 570930 := by decide
theorem levite_service_without_tribal_portion : CensusCampLevites.leviteServiceAssigned .leviteCustodian = true ∧ AuthorityMediationInheritance.landShareDenied .leviteCustodian = true ∧ BoundariesRefugeInheritance.leviteCities = 48 := by decide
theorem no_automatic_priesthood : CensusCampLevites.leviteServiceAssigned .leviteCustodian = true ∧ AuthorityMediationInheritance.priestClaimLicensed .leviteCustodian = false := by decide
theorem named_authority_continuity : PeorCensusSuccession.publicLeadershipCommission .joshua = true ∧ PeorCensusSuccession.priestlyInquiryRole .eleazar = true ∧ BoundariesRefugeInheritance.overallOfficials = ["Eleazar","Joshua"] := by decide
theorem priestly_transfer_and_commission : PurificationMeribahSerpent.vestmentHolder true = .eleazar ∧ PeorCensusSuccession.priestlyInquiryRole .eleazar = true := by decide
theorem kinsman_and_congregation_distinct : BoundariesRefugeInheritance.congregationAdjudicates = true ∧ BoundariesRefugeInheritance.pendingProtection false = true := by decide
theorem zelophehad_entitlement_and_retention : PeorCensusSuccession.inheritanceFallback false true false false false = some .daughter ∧ BoundariesRefugeInheritance.inheritanceRetained = true := by decide
theorem daughter_names_connected : PeorCensusSuccession.namedDaughters = BoundariesRefugeInheritance.daughtersEarlier := by decide
theorem inheritance_lot_and_relative_size : PeorCensusSuccession.landByLotNamed = true ∧ PeorCensusSuccession.landByNumberNamed = true ∧ AccountabilityInheritanceJourney.lotNamed = true ∧ AccountabilityInheritanceJourney.relativeSizeNamed = true := by decide
theorem passover_and_departure : AppointedOfferingsVows.fixedDate .passover = (1,14) ∧ AccountabilityInheritanceJourney.departureDate = (1,15) := by decide
theorem speech_remains_scoped : AccountabilityInheritanceJourney.speechObligationReported = true ∧ AppointedOfferingsVows.vowStatus .married .annulLater = .laterActWithLiability := by decide
theorem purification_time_distinguished : SanctuaryRestitutionNazirite.daySevenShaving = 7 ∧ SignalsSpiritProphecy.prescribedDays = 7 ∧ AccountabilityInheritanceJourney.outsideCampDays = 7 := by decide
theorem named_exception_and_witness : WitnessIntercessionAccountability.dissenters.length = 2 ∧ PeorCensusSuccession.namedExceptions.length = 2 := by decide
theorem balaam_report_not_reconstructed : BalaamBlessingOracles.namedSpiritReport false .third = true ∧ AccountabilityInheritanceJourney.balaamNamedPeorIn25 = false ∧ AccountabilityInheritanceJourney.balaamNamedPeorIn31 = true := by decide
theorem named_purification_and_residence : PurificationMeribahSerpent.ashStatute .residentSojourner = true ∧ BoundariesRefugeInheritance.refugeNamed .sojourner = true := by decide
theorem chronology_not_identity : AccountabilityInheritanceJourney.hebrewEdgeCount = 41 ∧ AccountabilityInheritanceJourney.sweteEdgeCount = 42 ∧ BoundariesRefugeInheritance.daughtersHebrew ≠ BoundariesRefugeInheritance.daughtersSwete := by decide
end ScriptureLean.Studies.Numbers.NumbersBookReconciliation
