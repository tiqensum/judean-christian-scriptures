theory Messiah_Convergence imports Atonement_Reconciliation
begin
text \<open>Conditional models only. Personal identity, nature, title, role and time
remain distinct; source bridges are not interpretation axioms.\<close>
definition mc_bits :: "bool list" where "mc_bits = [False,True]"
datatype mc_origbridge = MCB bool bool bool bool
datatype mc_origtrial = MCT bool bool
fun mc_origallowed :: "mc_origbridge \<Rightarrow> mc_origtrial \<Rightarrow> bool" where
  "mc_origallowed (MCB a b c d) (MCT x e) =
    ((\<not> (a \<and> b) \<or> x) \<and> (\<not> c \<or> \<not> x \<or> e) \<and> (\<not> d \<or> \<not> e))"
definition mc_origbridges :: "mc_origbridge list" where
  "mc_origbridges = concat (map (\<lambda>a. concat (map (\<lambda>b. concat (map (\<lambda>c. map (MCB a b c) mc_bits) mc_bits)) mc_bits)) mc_bits)"
definition mc_origtrials :: "mc_origtrial list" where
  "mc_origtrials = concat (map (\<lambda>a. map (MCT a) mc_bits) mc_bits)"
definition mc_origviable :: "mc_origbridge \<Rightarrow> mc_origtrial list" where "mc_origviable b = filter (mc_origallowed b) mc_origtrials"
definition mc_origconflict :: "mc_origbridge \<Rightarrow> bool" where "mc_origconflict b = (mc_origviable b = [])"
fun mc_origpredict :: "mc_origbridge \<Rightarrow> bool" where "mc_origpredict (MCB a b c d) = (a \<and> b \<and> c \<and> d)"
lemma origin_bridge_count: "length mc_origbridges = 16" by (simp add: mc_origbridges_def mc_bits_def)
lemma origin_trial_count: "length mc_origtrials = 4" by (simp add: mc_origtrials_def mc_bits_def)
lemma exact_origin_conflict: "list_all (\<lambda>b. mc_origconflict b = mc_origpredict b) mc_origbridges"
  by (simp add: mc_origconflict_def mc_origviable_def mc_origbridges_def mc_origtrials_def mc_bits_def)
lemma nonoriginal_domain_countermodel: "mc_origallowed (MCB False True True True) (MCT False False)" by simp
lemma nonpersonal_agency_countermodel: "mc_origallowed (MCB True False True True) (MCT False False)" by simp
lemma no_existence_bridge_countermodel: "mc_origallowed (MCB True True False True) (MCT True False)" by simp
lemma personal_preexistence_countermodel: "mc_origallowed (MCB True True True False) (MCT True True)" by simp
lemma original_personal_agency_implies_early_existence:
  assumes "original \<Longrightarrow> personal \<Longrightarrow> acts" "acts \<Longrightarrow> existsEarly" original personal
  shows existsEarly using assms by blast

datatype mc_glory = MCG bool bool bool
fun mc_glory_allowed :: "mc_glory \<Rightarrow> bool" where "mc_glory_allowed (MCG a p e) = (a \<and> (\<not> p \<or> e))"
fun mc_glory_actual :: "mc_glory \<Rightarrow> bool" where "mc_glory_actual (MCG a p e) = p"
fun mc_glory_exists :: "mc_glory \<Rightarrow> bool" where "mc_glory_exists (MCG a p e) = e"
lemma actual_glory_requires_early_subject: "mc_glory_actual g \<Longrightarrow> mc_glory_allowed g \<Longrightarrow> mc_glory_exists g" by (cases g, auto)
lemma prospective_glory_countermodel: "mc_glory_allowed (MCG True False False)" by simp
lemma actual_prior_glory_countermodel: "mc_glory_allowed (MCG True True True)" by simp

datatype mc_agency = MCA bool bool bool
fun mc_agency_allowed :: "mc_agency \<Rightarrow> bool" where "mc_agency_allowed (MCA p d n) = (\<not> p \<and> d)"
definition mc_agency_trials :: "mc_agency list" where
  "mc_agency_trials = concat (map (\<lambda>a. concat (map (\<lambda>b. map (MCA a b) mc_bits) mc_bits)) mc_bits)"
definition mc_agency_viable :: "mc_agency list" where "mc_agency_viable = filter mc_agency_allowed mc_agency_trials"
lemma agency_designations_not_person_identity: "length mc_agency_viable = 2" by (simp add: mc_agency_viable_def mc_agency_trials_def mc_bits_def)
lemma distinct_persons_compatible_shared_nature: "mc_agency_allowed (MCA False True True)" by simp
lemma distinct_persons_compatible_unshared_nature: "mc_agency_allowed (MCA False True False)" by simp
lemma irreflexive_sending_distinguishes_agents:
  assumes "\<And>x. \<not> sends x x" "sends f s"
  shows "f \<noteq> s" using assms by blast

datatype mc_mortality = MCM bool bool bool bool
fun mc_mortality_allowed :: "mc_mortality \<Rightarrow> bool" where "mc_mortality_allowed (MCM d n a other) = (d \<and> \<not> n \<and> a)"
lemma actual_death_and_later_deathlessness: "mc_mortality_allowed (MCM True False True False)" by simp
lemma same_respect_deathlessness_conflict: "\<not> mc_mortality_allowed (MCM True True True True)" by simp
lemma distinct_respect_model_not_excluded: "mc_mortality_allowed (MCM True False True True)" by simp
lemma deathlessness_same_respect_excludes_death:
  assumes "deathless \<Longrightarrow> \<not> died" died
  shows "\<not> deathless" using assms by blast

datatype mc_authority = MCU bool bool bool
fun mc_authority_allowed :: "mc_authority \<Rightarrow> bool" where "mc_authority_allowed (MCU g a e) = (g \<and> a)"
lemma grant_compatible_prior_authority: "mc_authority_allowed (MCU True True True)" by simp
lemma grant_compatible_new_authority: "mc_authority_allowed (MCU True True False)" by simp

datatype mc_convbridge = MCV bool bool bool bool
datatype mc_convtrial = MCR bool bool bool bool
fun mc_convallowed :: "mc_convbridge \<Rightarrow> mc_convtrial \<Rightarrow> bool" where
  "mc_convallowed (MCV a b c d) (MCR l p i r) =
    ((\<not> a \<or> l) \<and> (\<not> b \<or> \<not> l \<or> p) \<and>
     (\<not> c \<or> \<not> p \<or> i) \<and> (\<not> d \<or> \<not> i \<or> r))"
fun mc_completed :: "mc_convtrial \<Rightarrow> bool" where "mc_completed (MCR l p i r) = r"
fun mc_convpredict :: "mc_convbridge \<Rightarrow> bool" where "mc_convpredict (MCV a b c d) = (a \<and> b \<and> c \<and> d)"
definition mc_convbridges :: "mc_convbridge list" where
  "mc_convbridges = concat (map (\<lambda>a. concat (map (\<lambda>b. concat (map (\<lambda>c. map (MCV a b c) mc_bits) mc_bits)) mc_bits)) mc_bits)"
definition mc_convtrials :: "mc_convtrial list" where
  "mc_convtrials = concat (map (\<lambda>a. concat (map (\<lambda>b. concat (map (\<lambda>c. map (MCR a b c) mc_bits) mc_bits)) mc_bits)) mc_bits)"
definition mc_convviable :: "mc_convbridge \<Rightarrow> mc_convtrial list" where "mc_convviable b = filter (mc_convallowed b) mc_convtrials"
definition mc_forces :: "mc_convbridge \<Rightarrow> bool" where
  "mc_forces b = (mc_convviable b \<noteq> [] \<and> list_all mc_completed (mc_convviable b))"
lemma convergence_bridge_count: "length mc_convbridges = 16" by (simp add: mc_convbridges_def mc_bits_def)
lemma convergence_trial_count: "length mc_convtrials = 16" by (simp add: mc_convtrials_def mc_bits_def)
lemma all_convergence_combinations_consistent: "list_all (\<lambda>b. mc_convviable b \<noteq> []) mc_convbridges"
  by (simp add: mc_convviable_def mc_convbridges_def mc_convtrials_def mc_bits_def)
lemma exact_convergence_dependency: "list_all (\<lambda>b. mc_forces b = mc_convpredict b) mc_convbridges"
  by (simp add: mc_forces_def mc_convviable_def mc_convbridges_def mc_convtrials_def mc_bits_def)
lemma no_deathlessness_bridge_countermodel: "mc_convallowed (MCV False True True True) (MCR False False False False)" by simp
lemma no_priesthood_bridge_countermodel: "mc_convallowed (MCV True False True True) (MCR True False False False)" by simp
lemma no_intercession_bridge_countermodel: "mc_convallowed (MCV True True False True) (MCR True True False False)" by simp
lemma no_receipt_bridge_countermodel: "mc_convallowed (MCV True True True False) (MCR True True True False)" by simp
lemma living_mediator_and_personal_inheritance:
  assumes christRisen
    "christRisen \<Longrightarrow> christDeathless"
    "christDeathless \<Longrightarrow> enduringPriest"
    "enduringPriest \<Longrightarrow> intercedes"
    "\<And>x. intercedes \<Longrightarrow> due x \<Longrightarrow> received x \<Longrightarrow> continues x \<Longrightarrow> personalReceipt x"
    "\<And>x. personalReceipt x \<Longrightarrow> bodyAlive x"
    "\<And>x. deadBefore x \<Longrightarrow> bodyAlive x \<Longrightarrow> raised x"
    "due x" "received x" "continues x" "deadBefore x"
  shows "raised x" using assms by blast
end
