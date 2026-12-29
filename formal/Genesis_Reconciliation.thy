theory Genesis_Reconciliation imports Genesis_Closure
begin

text \<open>Scoped models of the contextual observations. The models cannot prove
the source interpretation itself or an ontology. Exact source rows and alternate
readings are carried separately in the reconciliation ledger.\<close>

datatype ruach_context = Hovering | WindPasses | FloodLife | LivingDisposition | ReportedEndowment
datatype ruach_sense = RWind | RBreath | RSpirit | RDisposition | REndowment

fun admissible_ruach :: "ruach_context \<Rightarrow> ruach_sense \<Rightarrow> bool" where
  "admissible_ruach Hovering RWind = True" |
  "admissible_ruach Hovering RBreath = True" |
  "admissible_ruach Hovering RSpirit = True" |
  "admissible_ruach WindPasses RWind = True" |
  "admissible_ruach FloodLife RBreath = True" |
  "admissible_ruach LivingDisposition RDisposition = True" |
  "admissible_ruach ReportedEndowment REndowment = True" |
  "admissible_ruach _ _ = False"

lemma no_uniform_ruach:
  "\<not> (admissible_ruach WindPasses s \<and> admissible_ruach FloodLife s)"
  by (cases s; simp)

lemma hovering_not_unique:
  "\<exists>a b. a \<noteq> b \<and> admissible_ruach Hovering a \<and> admissible_ruach Hovering b"
  by (rule exI[of _ RWind], rule exI[of _ RSpirit], simp)

lemma reported_endowment_not_disposition:
  "\<not> admissible_ruach ReportedEndowment RDisposition" by simp

datatype life_role = AnimalLivingBeing | HumanLivingBeing | PersonalAttachment | LifeAtRisk
fun living_being :: "life_role \<Rightarrow> bool" where
  "living_being AnimalLivingBeing = True" |
  "living_being HumanLivingBeing = True" |
  "living_being _ = False"
lemma common_living_being_not_identical_role:
  "living_being AnimalLivingBeing \<and> living_being HumanLivingBeing \<and> AnimalLivingBeing \<noteq> HumanLivingBeing"
  by simp

datatype death_evidence = Warning | Denial | ConditionalThreat | CharacterReport | NarratedDeath
fun confirms_death :: "death_evidence \<Rightarrow> bool" where
  "confirms_death NarratedDeath = True" |
  "confirms_death _ = False"
lemma warning_not_confirmation: "\<not> confirms_death Warning" by simp
lemma conditional_not_confirmation: "\<not> confirms_death ConditionalThreat" by simp
lemma character_report_not_confirmation: "\<not> confirms_death CharacterReport" by simp

datatype death_claim = DeathClaim bool bool death_evidence
fun emphatic :: "death_claim \<Rightarrow> bool" where "emphatic (DeathClaim x y z) = x"
fun immediate :: "death_claim \<Rightarrow> bool" where "immediate (DeathClaim x y z) = y"
fun death_basis :: "death_claim \<Rightarrow> death_evidence" where "death_basis (DeathClaim x y z) = z"
lemma emphasis_does_not_determine_timing:
  "\<exists>a b. emphatic a \<and> emphatic b \<and> death_basis a = death_basis b \<and> immediate a \<noteq> immediate b"
  by (rule exI[of _ "DeathClaim True True Warning"], rule exI[of _ "DeathClaim True False Warning"], simp)

lemma gathering_not_burial:
  fixes expired gathered buried :: nat
  assumes "expired \<le> gathered" and "gathered < buried"
  shows "gathered \<noteq> buried"
  using assms by auto

datatype holding_kind = CanaanPromised | MachpelahPurchased | EgyptGranted | EdomSettlement
lemma holding_distinction:
  "MachpelahPurchased \<noteq> CanaanPromised \<and> EgyptGranted \<noteq> CanaanPromised \<and> EdomSettlement \<noteq> CanaanPromised"
  by simp

datatype seed_role = PlantSeed | Descendants | ParticularChild | AttributedLineage | DesignatedHeir
definition singular_form :: "seed_role \<Rightarrow> bool" where "singular_form x = True"
lemma singular_form_not_unique_referent:
  "\<exists>a b. a \<noteq> b \<and> singular_form a = singular_form b"
  by (rule exI[of _ Descendants], rule exI[of _ ParticularChild], simp add: singular_form_def)

datatype promise_witness = PromiseWitness bool bool
fun biological_descendant :: "promise_witness \<Rightarrow> bool" where "biological_descendant (PromiseWitness b d) = b"
fun designated_heir :: "promise_witness \<Rightarrow> bool" where "designated_heir (PromiseWitness b d) = d"
lemma descent_not_sufficient_for_designation:
  "\<exists>x. biological_descendant x \<and> \<not> designated_heir x"
  by (rule exI[of _ "PromiseWitness True False"], simp)

datatype judah_reading = Shiloh | RightfulRecipient | Tribute
definition royal_trajectory :: "judah_reading \<Rightarrow> bool" where "royal_trajectory x = True"
lemma royal_trajectory_not_reading:
  "\<exists>a b. a \<noteq> b \<and> royal_trajectory a \<and> royal_trajectory b"
  by (rule exI[of _ Shiloh], rule exI[of _ RightfulRecipient], simp add: royal_trajectory_def)

definition may_release :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "may_release s a i v u = (s \<and> a \<and> i \<and> v \<and> \<not> u)"
lemma release_needs_independent_review: "may_release s a i v u \<Longrightarrow> i"
  by (simp add: may_release_def)
lemma release_needs_variant_review: "may_release s a i v u \<Longrightarrow> v"
  by (simp add: may_release_def)
lemma unresolved_blocks_release: "u \<Longrightarrow> \<not> may_release s a i v u"
  by (simp add: may_release_def)
lemma current_pass_blocked: "\<not> may_release True False False False True"
  by (simp add: may_release_def)

end
