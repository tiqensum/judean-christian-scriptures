import ScriptureLean.Studies.Genesis.AtonementReconciliation

/-!
# Messiah convergence: person, agency, mortality, mediation and inheritance.
Conditional discriminators, not a creedal ontology. No source interpretation is a
kernel axiom. Distinguish personal identity, shared nature, designation, role and
time. Tests of model inconsistency do not prove the source bridges themselves.
-/
namespace ScriptureLean.MessiahConvergence

def bits : List Bool := [false,true]

-- John 1, Col 1, Heb 1: distinguishing original creation scope, actual
-- personal agency rather than purpose/typology, and an existence-time bridge.
structure OriginBridge where
  originalDomain : Bool
  personalAgency : Bool
  agencyRequiresExistence : Bool
  noPrebirthExistence : Bool
  deriving DecidableEq, Repr
structure OriginTrial where
  earlyAction : Bool
  earlyExistence : Bool
  deriving DecidableEq, Repr
def originAllowed (b : OriginBridge) (t : OriginTrial) :=
  (!(b.originalDomain && b.personalAgency) || t.earlyAction) &&
  (!b.agencyRequiresExistence || !t.earlyAction || t.earlyExistence) &&
  (!b.noPrebirthExistence || !t.earlyExistence)
def originBridges : List OriginBridge := bits.flatMap fun a => bits.flatMap fun b =>
  bits.flatMap fun c => bits.map fun d => ⟨a,b,c,d⟩
def originTrials : List OriginTrial := bits.flatMap fun a => bits.map fun b => ⟨a,b⟩
def originViable (b : OriginBridge) := originTrials.filter (originAllowed b)
def originConflict (b : OriginBridge) := (originViable b).isEmpty
theorem origin_bridge_count : originBridges.length = 16 := by decide
theorem origin_trial_count : originTrials.length = 4 := by decide
theorem exact_origin_conflict :
    originBridges.all (fun b => originConflict b ==
      (b.originalDomain && b.personalAgency && b.agencyRequiresExistence && b.noPrebirthExistence)) = true := by decide
theorem nonoriginal_domain_countermodel :
    originAllowed ⟨false,true,true,true⟩ ⟨false,false⟩ = true := by decide
theorem nonpersonal_agency_countermodel :
    originAllowed ⟨true,false,true,true⟩ ⟨false,false⟩ = true := by decide
theorem no_existence_bridge_countermodel :
    originAllowed ⟨true,true,false,true⟩ ⟨true,false⟩ = true := by decide
theorem personal_preexistence_countermodel :
    originAllowed ⟨true,true,true,false⟩ ⟨true,true⟩ = true := by decide
theorem original_personal_agency_implies_early_existence
    (original personal acts existsEarly : Prop)
    (scope : original → personal → acts) (existence : acts → existsEarly)
    (ho : original) (hp : personal) : existsEarly :=
  existence (scope ho hp)

-- Glory before the world: actual personal possession is different from
-- foreordained possession. The distinction is a test, not an exegesis.
structure GloryTrial where
  beforeWorldAscribed : Bool
  actualPossession : Bool
  existsBeforeWorld : Bool
  deriving DecidableEq, Repr
def gloryAllowed (g : GloryTrial) :=
  g.beforeWorldAscribed && (!g.actualPossession || g.existsBeforeWorld)
theorem actual_glory_requires_early_subject (g : GloryTrial)
    (ha : g.actualPossession = true) (hg : gloryAllowed g = true) :
    g.existsBeforeWorld = true := by
  cases g with
  | mk a p e => cases a <;> cases p <;> cases e <;> simp_all [gloryAllowed]
theorem prospective_glory_countermodel :
    gloryAllowed ⟨true,false,false⟩ = true := by decide
theorem actual_prior_glory_countermodel :
    gloryAllowed ⟨true,true,true⟩ = true := by decide

-- Two personal interlocutors are not numerically identical if the relation
-- is irreflexive. Sharing a title (or nature) is a separate claim.
structure AgencyTrial where
  samePerson : Bool
  divineDesignations : Bool
  sharedNature : Bool
  deriving DecidableEq, Repr
def agencyAllowed (t : AgencyTrial) := !t.samePerson && t.divineDesignations
def agencyTrials : List AgencyTrial := bits.flatMap fun a => bits.flatMap fun b => bits.map fun c => ⟨a,b,c⟩
def agencyViable := agencyTrials.filter agencyAllowed
theorem agency_designations_not_person_identity : agencyViable.length = 2 := by decide
theorem distinct_persons_compatible_shared_nature :
    agencyAllowed ⟨false,true,true⟩ = true := by decide
theorem distinct_persons_compatible_unshared_nature :
    agencyAllowed ⟨false,true,false⟩ = true := by decide
theorem irreflexive_sending_distinguishes_agents {Agent : Type}
    (sends : Agent → Agent → Prop) (f s : Agent)
    (irreflexive : ∀ x, ¬ sends x x) (sent : sends f s) : f ≠ s := by
  intro h
  subst s
  exact irreflexive f sent

-- A real death conflicts only with deathlessness in the same subject/time/
-- respect under a no-death definition. Temporal/nature scopes remain open.
structure MortalityTrial where
  died : Bool
  deathlessAtDeathSameRespect : Bool
  deathlessAfterRaising : Bool
  deathlessOtherRespect : Bool
  deriving DecidableEq, Repr
def mortalityAllowed (t : MortalityTrial) :=
  t.died && !t.deathlessAtDeathSameRespect && t.deathlessAfterRaising
theorem actual_death_and_later_deathlessness :
    mortalityAllowed ⟨true,false,true,false⟩ = true := by decide
theorem same_respect_deathlessness_conflict :
    mortalityAllowed ⟨true,true,true,true⟩ = false := by decide
theorem distinct_respect_model_not_excluded :
    mortalityAllowed ⟨true,false,true,true⟩ = true := by decide
theorem deathlessness_same_respect_excludes_death
    (died deathless : Prop) (h : deathless → ¬ died) (hd : died) : ¬ deathless :=
  fun hi => h hi hd

-- Received authority does not settle prior authority or intrinsic nature.
structure AuthorityTrial where
  grant : Bool
  authorityNow : Bool
  authorityEarlier : Bool
  deriving DecidableEq, Repr
def authorityAllowed (t : AuthorityTrial) := t.grant && t.authorityNow
theorem grant_compatible_prior_authority :
    authorityAllowed ⟨true,true,true⟩ = true := by decide
theorem grant_compatible_new_authority :
    authorityAllowed ⟨true,true,false⟩ = true := by decide

-- Christ raised and a participant with received reconciliation and
-- continuance are stipulated. Four independently switchable bridges:
-- risen -> deathless -> enduring priesthood -> living intercession ->
-- completed personal receipt. Do not infer these bridges from names alone.
structure ConvergenceBridge where
  risenDeathless : Bool
  deathlessPriest : Bool
  priestIntercedes : Bool
  intercessionCompletes : Bool
  deriving DecidableEq, Repr
structure ConvergenceTrial where
  deathless : Bool
  enduringPriest : Bool
  intercedes : Bool
  completed : Bool
  deriving DecidableEq, Repr
def convergeAllowed (b : ConvergenceBridge) (t : ConvergenceTrial) :=
  (!b.risenDeathless || t.deathless) &&
  (!b.deathlessPriest || !t.deathless || t.enduringPriest) &&
  (!b.priestIntercedes || !t.enduringPriest || t.intercedes) &&
  (!b.intercessionCompletes || !t.intercedes || t.completed)
def convergenceBridges : List ConvergenceBridge := bits.flatMap fun a => bits.flatMap fun b =>
  bits.flatMap fun c => bits.map fun d => ⟨a,b,c,d⟩
def convergenceTrials : List ConvergenceTrial := bits.flatMap fun a => bits.flatMap fun b =>
  bits.flatMap fun c => bits.map fun d => ⟨a,b,c,d⟩
def convergenceViable (b : ConvergenceBridge) := convergenceTrials.filter (convergeAllowed b)
def forcesReceipt (b : ConvergenceBridge) := !(convergenceViable b).isEmpty && (convergenceViable b).all (fun t => t.completed)
theorem convergence_bridge_count : convergenceBridges.length = 16 := by decide
theorem convergence_trial_count : convergenceTrials.length = 16 := by decide
theorem all_convergence_combinations_consistent :
    convergenceBridges.all (fun b => !(convergenceViable b).isEmpty) = true := by decide
theorem exact_convergence_dependency :
    convergenceBridges.all (fun b => forcesReceipt b ==
     (b.risenDeathless && b.deathlessPriest && b.priestIntercedes && b.intercessionCompletes)) = true := by decide
theorem no_deathlessness_bridge_countermodel :
    convergeAllowed ⟨false,true,true,true⟩ ⟨false,false,false,false⟩ = true := by decide
theorem no_priesthood_bridge_countermodel :
    convergeAllowed ⟨true,false,true,true⟩ ⟨true,false,false,false⟩ = true := by decide
theorem no_intercession_bridge_countermodel :
    convergeAllowed ⟨true,true,false,true⟩ ⟨true,true,false,false⟩ = true := by decide
theorem no_receipt_bridge_countermodel :
    convergeAllowed ⟨true,true,true,false⟩ ⟨true,true,true,false⟩ = true := by decide

-- Compose the prior personal-inheritance dependency with living mediation.
-- Received, continuing, deceased recipient stipulated; the final receipt
-- bridge is explicitly assumed, not derived from a claim about all humanity.
theorem living_mediator_and_personal_inheritance
    {Person : Type} (due received continues deadBefore personalReceipt bodyAlive raised : Person → Prop)
    (christRisen christDeathless enduringPriest intercedes : Prop)
    (hRisen : christRisen)
    (life : christRisen → christDeathless)
    (priest : christDeathless → enduringPriest)
    (mediation : enduringPriest → intercedes)
    (fulfillment : ∀ x, intercedes → due x → received x → continues x → personalReceipt x)
    (embodiment : ∀ x, personalReceipt x → bodyAlive x)
    (revival : ∀ x, deadBefore x → bodyAlive x → raised x)
    (x : Person) (hd : due x) (hr : received x) (hc : continues x) (hx : deadBefore x) :
    raised x :=
  revival x hx (embodiment x (fulfillment x (mediation (priest (life hRisen))) hd hr hc))

end ScriptureLean.MessiahConvergence
