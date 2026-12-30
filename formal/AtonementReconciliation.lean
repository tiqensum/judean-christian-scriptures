import ScriptureLean.Studies.Genesis.AccountabilityJudgment

/-!
# Atonement reconciliation: ritual scope, sin-bearing, life and application.
Source anchors and interpretive bridges are distinct. A punishment-bearing model
need not assert personal moral guilt; this module does not rule it out by definition.
-/
namespace ScriptureLean.AtonementReconciliation

structure Rite where
  forgiven : Bool
  localBloodshed : Bool
  economyBlood : Bool
  finalRemoval : Bool
  deriving DecidableEq, Repr

def localRule (r : Rite) : Bool := !r.forgiven || r.localBloodshed
def economyRule (r : Rite) : Bool := !r.forgiven || r.economyBlood
def flourAnchor (r : Rite) : Bool := r.forgiven && !r.localBloodshed

def bits : List Bool := [false,true]
def rites : List Rite := bits.flatMap fun f => bits.flatMap fun l =>
  bits.flatMap fun e => bits.map fun d => ⟨f,l,e,d⟩
def localViable := rites.filter fun r => flourAnchor r && localRule r
def economyViable := rites.filter fun r => flourAnchor r && economyRule r

theorem rite_trial_count : rites.length = 16 := by decide
theorem local_blood_requirement_conflict : localViable.length = 0 := by decide
theorem economy_blood_requirement_consistent : economyViable.length = 2 := by decide
theorem economy_does_not_force_final_removal :
    economyViable.any (fun r => !r.finalRemoval) = true ∧
    economyViable.any (fun r => r.finalRemoval) = true := by decide
theorem local_forgiveness_not_final_removal :
    flourAnchor ⟨true,false,true,false⟩ = true ∧
    economyRule ⟨true,false,true,false⟩ = true := by decide
theorem no_local_blood_necessity {Ritual : Type} (forgiven blood : Ritual → Prop)
    (r : Ritual) (hf : forgiven r) (hb : ¬ blood r)
    (rule : ∀ x, forgiven x → blood x) : False :=
  hb (rule r hf)

-- The servant's bearing and lack of personal sin test only a culpability
-- identity bridge. Adverse burden and legal liability remain free.
structure Bearing where
  bearsOthersSins : Bool
  personalGuilt : Bool
  adverseBurden : Bool
  legalLiability : Bool
  deriving DecidableEq, Repr
def bearingAnchor (b : Bearing) := b.bearsOthersSins && !b.personalGuilt
def guiltIdentity (b : Bearing) := !b.bearsOthersSins || b.personalGuilt
def bearings : List Bearing := bits.flatMap fun s => bits.flatMap fun g =>
  bits.flatMap fun p => bits.map fun l => ⟨s,g,p,l⟩
def bearingViable := bearings.filter bearingAnchor
def identityViable := bearings.filter fun b => bearingAnchor b && guiltIdentity b

theorem bearing_trial_count : bearings.length = 16 := by decide
theorem personal_guilt_identity_conflict : identityViable.length = 0 := by decide
theorem burden_and_liability_underdetermined : bearingViable.length = 4 := by decide
theorem bearing_with_adverse_burden_no_personal_guilt :
    bearingAnchor ⟨true,false,true,true⟩ = true := by decide
theorem bearing_without_legal_transfer :
    bearingAnchor ⟨true,false,true,false⟩ = true := by decide

-- A counterfactual in 1 Cor 15:17: if Christ has not risen, the audience
-- remains in its sins. The death in that counterfactual is stipulated.
structure LifeBridge where
  death : Bool
  risen : Bool
  stillInSins : Bool
  deriving DecidableEq, Repr
def paulControl (s : LifeBridge) := s.risen || s.stillInSins
def deathAlone (s : LifeBridge) := !s.death || !s.stillInSins
def lifeTrials : List LifeBridge := bits.flatMap fun d => bits.flatMap fun r =>
  bits.map fun s => ⟨d,r,s⟩
def deathNotRisen (s : LifeBridge) := s.death && !s.risen
def counterfactualViable := lifeTrials.filter fun s => deathNotRisen s && paulControl s
def deathAloneViable := lifeTrials.filter fun s => deathNotRisen s && paulControl s && deathAlone s

theorem death_counterfactual_consistent : counterfactualViable.length = 1 := by decide
theorem death_alone_conflict : deathAloneViable.length = 0 := by decide
theorem death_and_risen_life_compatible :
    paulControl ⟨true,true,false⟩ = true := by decide
theorem resurrection_not_automatic_application :
    paulControl ⟨true,true,true⟩ = true := by decide
theorem death_alone_conflicts_paul
    (death risen remaining : Prop) (hd : death) (hn : ¬ risen)
    (paul : ¬ risen → remaining) (sole : death → ¬ remaining) : False :=
  sole hd (paul hn)

-- Provision, participation, perseverance and realized inheritance are not
-- synonyms. Test optional bridges in a stipulated offered recipient.
structure AppBridge where
  received : Bool
  continuesFaith : Bool
  completionPromised : Bool
  deriving DecidableEq, Repr
structure AppTrial where
  reconciled : Bool
  continued : Bool
  completed : Bool
  deriving DecidableEq, Repr
def appAllowed (b : AppBridge) (t : AppTrial) :=
  (!b.received || t.reconciled) &&
  (!b.continuesFaith || t.continued) &&
  (!(b.completionPromised && t.reconciled && t.continued) || t.completed)
def appBridges : List AppBridge := bits.flatMap fun a => bits.flatMap fun b => bits.map fun c => ⟨a,b,c⟩
def appTrials : List AppTrial := bits.flatMap fun a => bits.flatMap fun b => bits.map fun c => ⟨a,b,c⟩
def appViable (b : AppBridge) := appTrials.filter (appAllowed b)
def forcesCompletion (b : AppBridge) := !(appViable b).isEmpty && (appViable b).all (fun t => t.completed)

theorem app_bridge_count : appBridges.length = 8 := by decide
theorem app_trial_count : appTrials.length = 8 := by decide
theorem application_dependency :
    appBridges.all (fun b => forcesCompletion b == (b.received && b.continuesFaith && b.completionPromised)) = true := by decide
theorem all_application_bridges_consistent :
    appBridges.all (fun b => !(appViable b).isEmpty) = true := by decide
theorem provision_not_automatic_receipt :
    appAllowed ⟨false,true,true⟩ ⟨false,true,false⟩ = true := by decide
theorem receipt_not_automatic_continuance :
    appAllowed ⟨true,false,true⟩ ⟨true,false,false⟩ = true := by decide
theorem no_completion_bridge_countermodel :
    appAllowed ⟨true,true,false⟩ ⟨true,true,false⟩ = true := by decide
theorem completion_requires_bridges {Person : Type}
    (received continues completed : Person → Prop)
    (completion : ∀ x, received x → continues x → completed x)
    (x : Person) (hr : received x) (hc : continues x) : completed x :=
  completion x hr hc

-- Heb 10:14 perfecting and ongoing sanctification can coexist; an extra
-- bridge is needed to equate perfecting with final incorruptibility.
structure Formation where
  perfected : Bool
  sanctifying : Bool
  bodilyIncorruptible : Bool
  deriving DecidableEq, Repr
def hebControl (f : Formation) := f.perfected && f.sanctifying
theorem perfected_sanctifying_not_necessarily_incorruptible :
    hebControl ⟨true,true,false⟩ = true := by decide
theorem perfected_sanctifying_compatible_with_incorruptible :
    hebControl ⟨true,true,true⟩ = true := by decide

end ScriptureLean.AtonementReconciliation
