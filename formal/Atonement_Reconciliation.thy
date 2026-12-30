theory Atonement_Reconciliation imports Accountability_Judgment
begin

text \<open>Conditional tests only: distinguish local ritual, wider economy, personal
culpability, adverse burden, living Christ, participation and completion.\<close>
datatype ar_rite = ARR bool bool bool bool
fun ar_local :: "ar_rite \<Rightarrow> bool" where "ar_local (ARR f b e d) = (\<not> f \<or> b)"
fun ar_economy :: "ar_rite \<Rightarrow> bool" where "ar_economy (ARR f b e d) = (\<not> f \<or> e)"
fun ar_flour :: "ar_rite \<Rightarrow> bool" where "ar_flour (ARR f b e d) = (f \<and> \<not> b)"
fun ar_final :: "ar_rite \<Rightarrow> bool" where "ar_final (ARR f b e d) = d"
definition ar_bits :: "bool list" where "ar_bits = [False,True]"
definition ar_rites :: "ar_rite list" where
  "ar_rites = concat (map (\<lambda>f. concat (map (\<lambda>b. concat (map (\<lambda>e. map (ARR f b e) ar_bits) ar_bits)) ar_bits)) ar_bits)"
definition ar_local_viable :: "ar_rite list" where "ar_local_viable = filter (\<lambda>r. ar_flour r \<and> ar_local r) ar_rites"
definition ar_economy_viable :: "ar_rite list" where "ar_economy_viable = filter (\<lambda>r. ar_flour r \<and> ar_economy r) ar_rites"
lemma rite_trial_count: "length ar_rites = 16" by (simp add: ar_rites_def ar_bits_def)
lemma local_blood_requirement_conflict: "length ar_local_viable = 0"
  by (simp add: ar_local_viable_def ar_rites_def ar_bits_def)
lemma economy_blood_requirement_consistent: "length ar_economy_viable = 2"
  by (simp add: ar_economy_viable_def ar_rites_def ar_bits_def)
lemma economy_does_not_force_final_removal:
  "list_ex (\<lambda>r. \<not> ar_final r) ar_economy_viable \<and> list_ex ar_final ar_economy_viable"
  by (simp add: ar_economy_viable_def ar_rites_def ar_bits_def)
lemma local_forgiveness_not_final_removal: "ar_flour (ARR True False True False) \<and> ar_economy (ARR True False True False)" by simp
lemma no_local_blood_necessity:
  assumes "forgiven r" "\<not> blood r" "\<And>x. forgiven x \<Longrightarrow> blood x"
  shows False using assms by blast

datatype ar_bearing = ARB bool bool bool bool
fun ar_bearing_anchor :: "ar_bearing \<Rightarrow> bool" where "ar_bearing_anchor (ARB s g p l) = (s \<and> \<not> g)"
fun ar_identity :: "ar_bearing \<Rightarrow> bool" where "ar_identity (ARB s g p l) = (\<not> s \<or> g)"
definition ar_bearings :: "ar_bearing list" where
  "ar_bearings = concat (map (\<lambda>s. concat (map (\<lambda>g. concat (map (\<lambda>p. map (ARB s g p) ar_bits) ar_bits)) ar_bits)) ar_bits)"
definition ar_bearing_viable :: "ar_bearing list" where "ar_bearing_viable = filter ar_bearing_anchor ar_bearings"
definition ar_identity_viable :: "ar_bearing list" where "ar_identity_viable = filter (\<lambda>b. ar_bearing_anchor b \<and> ar_identity b) ar_bearings"
lemma bearing_trial_count: "length ar_bearings = 16" by (simp add: ar_bearings_def ar_bits_def)
lemma personal_guilt_identity_conflict: "length ar_identity_viable = 0"
  by (simp add: ar_identity_viable_def ar_bearings_def ar_bits_def)
lemma burden_and_liability_underdetermined: "length ar_bearing_viable = 4"
  by (simp add: ar_bearing_viable_def ar_bearings_def ar_bits_def)
lemma bearing_with_adverse_burden_no_personal_guilt: "ar_bearing_anchor (ARB True False True True)" by simp
lemma bearing_without_legal_transfer: "ar_bearing_anchor (ARB True False True False)" by simp

datatype ar_life = ARL bool bool bool
fun ar_paul :: "ar_life \<Rightarrow> bool" where "ar_paul (ARL d r s) = (r \<or> s)"
fun ar_death_alone :: "ar_life \<Rightarrow> bool" where "ar_death_alone (ARL d r s) = (\<not> d \<or> \<not> s)"
fun ar_dead_not_risen :: "ar_life \<Rightarrow> bool" where "ar_dead_not_risen (ARL d r s) = (d \<and> \<not> r)"
definition ar_lives :: "ar_life list" where
  "ar_lives = concat (map (\<lambda>d. concat (map (\<lambda>r. map (ARL d r) ar_bits) ar_bits)) ar_bits)"
definition ar_counterfactual :: "ar_life list" where "ar_counterfactual = filter (\<lambda>s. ar_dead_not_risen s \<and> ar_paul s) ar_lives"
definition ar_death_viable :: "ar_life list" where "ar_death_viable = filter (\<lambda>s. ar_dead_not_risen s \<and> ar_paul s \<and> ar_death_alone s) ar_lives"
lemma death_counterfactual_consistent: "length ar_counterfactual = 1" by (simp add: ar_counterfactual_def ar_lives_def ar_bits_def)
lemma death_alone_conflict: "length ar_death_viable = 0" by (simp add: ar_death_viable_def ar_lives_def ar_bits_def)
lemma death_and_risen_life_compatible: "ar_paul (ARL True True False)" by simp
lemma resurrection_not_automatic_application: "ar_paul (ARL True True True)" by simp
lemma death_alone_conflicts_paul:
  assumes death "\<not> risen" "\<not> risen \<Longrightarrow> remaining" "death \<Longrightarrow> \<not> remaining"
  shows False using assms by blast

datatype ar_appbridge = AAB bool bool bool
datatype ar_apptrial = AAT bool bool bool
fun ar_app_allowed :: "ar_appbridge \<Rightarrow> ar_apptrial \<Rightarrow> bool" where
  "ar_app_allowed (AAB a b c) (AAT r t f) = ((\<not> a \<or> r) \<and> (\<not> b \<or> t) \<and> (\<not> (c \<and> r \<and> t) \<or> f))"
fun ar_completed :: "ar_apptrial \<Rightarrow> bool" where "ar_completed (AAT r t f) = f"
fun ar_predict :: "ar_appbridge \<Rightarrow> bool" where "ar_predict (AAB a b c) = (a \<and> b \<and> c)"
definition ar_appbridges :: "ar_appbridge list" where
  "ar_appbridges = concat (map (\<lambda>a. concat (map (\<lambda>b. map (AAB a b) ar_bits) ar_bits)) ar_bits)"
definition ar_apptrials :: "ar_apptrial list" where
  "ar_apptrials = concat (map (\<lambda>a. concat (map (\<lambda>b. map (AAT a b) ar_bits) ar_bits)) ar_bits)"
definition ar_appviable :: "ar_appbridge \<Rightarrow> ar_apptrial list" where
  "ar_appviable b = filter (ar_app_allowed b) ar_apptrials"
definition ar_forces :: "ar_appbridge \<Rightarrow> bool" where
  "ar_forces b = (ar_appviable b \<noteq> [] \<and> list_all ar_completed (ar_appviable b))"
lemma app_bridge_count: "length ar_appbridges = 8" by (simp add: ar_appbridges_def ar_bits_def)
lemma app_trial_count: "length ar_apptrials = 8" by (simp add: ar_apptrials_def ar_bits_def)
lemma application_dependency: "list_all (\<lambda>b. ar_forces b = ar_predict b) ar_appbridges"
  by (simp add: ar_forces_def ar_appviable_def ar_appbridges_def ar_apptrials_def ar_bits_def)
lemma all_application_bridges_consistent: "list_all (\<lambda>b. ar_appviable b \<noteq> []) ar_appbridges"
  by (simp add: ar_appviable_def ar_appbridges_def ar_apptrials_def ar_bits_def)
lemma provision_not_automatic_receipt: "ar_app_allowed (AAB False True True) (AAT False True False)" by simp
lemma receipt_not_automatic_continuance: "ar_app_allowed (AAB True False True) (AAT True False False)" by simp
lemma no_completion_bridge_countermodel: "ar_app_allowed (AAB True True False) (AAT True True False)" by simp
lemma completion_requires_bridges:
  assumes "\<And>x. received x \<Longrightarrow> continues x \<Longrightarrow> completed x" "received x" "continues x"
  shows "completed x" using assms by blast

datatype ar_formation = ARF bool bool bool
fun ar_heb :: "ar_formation \<Rightarrow> bool" where "ar_heb (ARF p s i) = (p \<and> s)"
lemma perfected_sanctifying_not_necessarily_incorruptible: "ar_heb (ARF True True False)" by simp
lemma perfected_sanctifying_compatible_with_incorruptible: "ar_heb (ARF True True True)" by simp
end
