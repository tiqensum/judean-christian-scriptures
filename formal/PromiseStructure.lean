/- Independent source-scoped bridge inspired by Scripture Lean's existing
   Abrahamic/Davidic reception tests. Premises are explicitly limited
   textual readings; theorems certify their consequences, not theology. -/
namespace JCS.PromiseStructure

structure Identification (Person : Type) where
  abrahamRepresentative : Person
  davidicHeir : Person
  risenJesus : Person

/-- Gal 3:16 and Acts 2:30–36; both identifications are premises. -/
theorem representatives_converge {Person : Type} (i : Identification Person)
    (gal : i.abrahamRepresentative = i.risenJesus)
    (acts : i.davidicHeir = i.risenJesus) :
    i.abrahamRepresentative = i.davidicHeir := gal.trans acts.symm

structure People (Person : Type) where
  belongsGalatians : Person → Prop
  belongsCorinthians : Person → Prop
  abrahamHeir : Person → Prop
  raisedAtComing : Person → Prop

/-- The belonging-language bridge is required separately.
    The resurrection conclusion here concerns the dead in Christ. -/
theorem shared_belonging_links_heirship_and_resurrection
    {Person : Type} (p : People Person)
    (gal : ∀ x, p.belongsGalatians x → p.abrahamHeir x)
    (cor : ∀ x, p.belongsCorinthians x → p.raisedAtComing x)
    (same : ∀ x, p.belongsGalatians x → p.belongsCorinthians x)
    (x : Person) (member : p.belongsGalatians x) :
    p.abrahamHeir x ∧ p.raisedAtComing x :=
  ⟨gal x member,cor x (same x member)⟩

structure Receipt where
  ancestorDied : Bool
  promiseToAncestor : Bool
  historicalDescendantsPossessed : Bool
  raisedMessiah : Bool
  fulfilledForDescendants : Bool
  ancestorReceivedFullPromiseBeforeDeath : Bool
  ancestorReceivesFuture : Bool
  interimAware : Bool
  deriving DecidableEq, Repr

/-- Gen 13:15; 15:15; 17:8; Josh 21:43–45; Acts 7:5;
    Acts 13:32–34; Heb 11:13,39–40. These texts state distinct recipients
    and horizons. No intermediate-state assumption is included. -/
abbrev ReceiptEvidence (r : Receipt) : Prop :=
  r.ancestorDied = true ∧ r.promiseToAncestor = true ∧
  r.historicalDescendantsPossessed = true ∧ r.raisedMessiah = true ∧
  r.fulfilledForDescendants = true ∧
  r.ancestorReceivedFullPromiseBeforeDeath = false

abbrev futureReceipt : Receipt :=
  ⟨true,true,true,true,true,false,true,false⟩
abbrev awareReceipt : Receipt :=
  {futureReceipt with interimAware := true}
abbrev noFutureReceipt : Receipt :=
  {futureReceipt with ancestorReceivesFuture := false}

theorem historical_and_messianic_fulfillment_coexist_with_nonreceipt :
    ReceiptEvidence futureReceipt := by decide

theorem fulfillment_does_not_entail_earlier_receipt
    (r : Receipt) (ev : ReceiptEvidence r)
    (collapse : r.fulfilledForDescendants = true →
      r.ancestorReceivedFullPromiseBeforeDeath = true) : False := by
  have yes := collapse ev.2.2.2.2.1
  have no := ev.2.2.2.2.2
  rw [no] at yes
  contradiction

theorem promise_nonreceipt_does_not_fix_interval_awareness :
    ∃ a b : Receipt, ReceiptEvidence a ∧ ReceiptEvidence b ∧
      a.interimAware = false ∧ b.interimAware = true :=
  ⟨futureReceipt,awareReceipt,by decide,by decide,rfl,rfl⟩

/-- Evidence of receipt in the future comes from an additional reading of
    the enduring personal grant and joint perfection, not nonreceipt alone. -/
theorem nonreceipt_alone_does_not_entail_future_receipt :
    ∃ r : Receipt, ReceiptEvidence r ∧ r.ancestorReceivesFuture = false :=
  ⟨noFutureReceipt,by decide,rfl⟩

structure Kingdom where
  historicalDavidicKing : Bool
  messianicHeirRaised : Bool
  exaltedRightHand : Bool
  thronePromiseComplete : Bool
  landGrantEverHistorical : Bool
  allPersonalInheritanceComplete : Bool
  gentilesIncluded : Bool
  israelIdentityRetained : Bool
  deriving Repr, DecidableEq

/-- 1 Kgs 8:20; Acts 2:30–36; Josh 21:43–45; Gal 3:29.
    No axiom equates heavenly exaltation with all throne/land fulfillment. -/
abbrev KingdomEvidence (k : Kingdom) : Prop :=
  k.historicalDavidicKing = true ∧ k.messianicHeirRaised = true ∧
  k.exaltedRightHand = true ∧ k.landGrantEverHistorical = true ∧
  k.gentilesIncluded = true

abbrev ongoingKingdom : Kingdom := ⟨true,true,true,false,true,false,true,true⟩
abbrev completedKingdom : Kingdom :=
  {ongoingKingdom with thronePromiseComplete := true, allPersonalInheritanceComplete := true}

theorem historical_reign_and_exaltation_do_not_entail_completion :
    ∃ k : Kingdom, KingdomEvidence k ∧ k.thronePromiseComplete = false :=
  ⟨ongoingKingdom,by decide,rfl⟩

theorem evidence_alone_does_not_date_completion :
    ∃ a b : Kingdom, KingdomEvidence a ∧ KingdomEvidence b ∧
      a.thronePromiseComplete = false ∧ b.thronePromiseComplete = true :=
  ⟨ongoingKingdom,completedKingdom,by decide,by decide,rfl,rfl⟩

/-- Rom 11 image of grafting and continuing natural branches: inclusion
    is consistent with retained Israel identity, not identical to erasure. -/
theorem inclusion_compatible_with_retained_identity :
    KingdomEvidence ongoingKingdom ∧ ongoingKingdom.israelIdentityRetained = true := by decide

structure SeedReading where
  collectiveInGenesis : Bool
  representativeInGalatians : Bool
  deriving Repr, DecidableEq
abbrev seed : SeedReading := ⟨true,true⟩

theorem collective_and_representative_not_exclusive :
    ∃ s : SeedReading, s.collectiveInGenesis = true ∧
      s.representativeInGalatians = true := ⟨seed,rfl,rfl⟩

#print axioms representatives_converge
#print axioms shared_belonging_links_heirship_and_resurrection
#print axioms fulfillment_does_not_entail_earlier_receipt
#print axioms promise_nonreceipt_does_not_fix_interval_awareness
#print axioms historical_reign_and_exaltation_do_not_entail_completion
#print axioms inclusion_compatible_with_retained_identity
#print axioms collective_and_representative_not_exclusive
end JCS.PromiseStructure
