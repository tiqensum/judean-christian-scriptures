theory Sonship_Adversary imports Main
begin
text \<open>Conditional discriminators only. Actual state, modality, scope, role,
identity and culpability are distinct. No scriptural interpretation axioms.\<close>
definition mortality_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
 "mortality_allowed sin death deathless necessary = (\<not> (deathless \<and> death) \<and> \<not> (sin \<and> necessary \<and> \<not> death))"
definition history_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
 "history_allowed nowObeys pastSin alwaysImpeccable = (\<not> (pastSin \<and> alwaysImpeccable))"
definition comparison_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
 "comparison_allowed sameDeathlessness sameNonmarriage sameImpeccability sameSpecies = (sameDeathlessness \<and> sameNonmarriage)"
definition marriage_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
 "marriage_allowed rule married absolute sameScope = (\<not> (rule \<and> married \<and> absolute \<and> sameScope))"
definition identity_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
 "identity_allowed sharedWord sameIndividual bridge = (sharedWord \<and> (\<not> bridge \<or> sameIndividual))"
definition accountability_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
 "accountability_allowed external desire culpableChoice = (desire \<and> culpableChoice)"
definition ceiling_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
 "ceiling_allowed hardCeiling applies exceeds = (\<not> (hardCeiling \<and> applies \<and> exceeds))"
lemma deathless_and_sin_without_penalty_bridge: "mortality_allowed True False True False" by (simp add: mortality_allowed_def)
lemma universal_own_death_bridge_conflict: "\<not> mortality_allowed True d True True" by (cases d, simp_all add: mortality_allowed_def)
lemma obedience_does_not_exclude_past_sin: "history_allowed True True False" by (simp add: history_allowed_def)
lemma past_sin_conflicts_with_always_impeccable: "\<not> history_allowed n True True" by (simp add: history_allowed_def)
lemma equal_resurrection_state_different_species: "comparison_allowed True True False False" by (simp add: comparison_allowed_def)
lemma equal_resurrection_state_equal_moral_modality: "comparison_allowed True True True False" by (simp add: comparison_allowed_def)
lemma normative_nonmarriage_violation_trial: "marriage_allowed True True False True" by (simp add: marriage_allowed_def)
lemma different_scope_nonmarriage_trial: "marriage_allowed True True True False" by (simp add: marriage_allowed_def)
lemma absolute_same_scope_nonmarriage_conflict: "\<not> marriage_allowed True True True True" by (simp add: marriage_allowed_def)
lemma shared_title_distinct_agent_trial: "identity_allowed True False False" by (simp add: identity_allowed_def)
lemma explicit_identity_bridge_blocks_distinction: "\<not> identity_allowed True False True" by (simp add: identity_allowed_def)
lemma temptation_and_culpability_compatible: "accountability_allowed True True True" by (simp add: accountability_allowed_def)
lemma culpability_without_external_temptation_trial: "accountability_allowed False True True" by (simp add: accountability_allowed_def)
lemma universal_immediate_ceiling_conflicts_with_exceedance: "\<not> ceiling_allowed True True True" by (simp add: ceiling_allowed_def)
lemma nonapplication_ceiling_countermodel: "ceiling_allowed True False True" by (simp add: ceiling_allowed_def)
end
