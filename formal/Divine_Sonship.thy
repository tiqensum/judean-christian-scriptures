theory Divine_Sonship imports Main
begin
text \<open>Conditional discriminators only. The propositions are not scriptural axioms.\<close>
definition abiding_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "abiding_allowed b s x = (\<not>(b \<and> s \<and> x))"
definition absolute_birth_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool" where
  "absolute_birth_allowed b x = (\<not>(b \<and> x))"
definition completion_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "completion_allowed innocent tempted completed priorSin = (\<not>(innocent \<and> priorSin))"
definition adoption_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "adoption_allowed adopted future redeemed sameStage = (adopted \<and> future \<and> (\<not>sameStage \<or> redeemed))"
definition life_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "life_allowed uniqueSource received sameMode exclusiveAll = (\<not>(uniqueSource \<and> received \<and> sameMode \<and> exclusiveAll))"
definition participation_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "participation_allowed participates identical differs = (participates \<and> \<not>(identical \<and> differs))"
definition heir_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "heir_allowed heir descent necessary = (\<not>heir \<or> \<not>necessary \<or> descent)"
definition credit_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "credit_allowed credit obedience priorRite necessary = (credit \<and> obedience \<and> (\<not>necessary \<or> priorRite))"
lemma abiding_same_scope_excludes_sin:
  assumes "B \<and> S \<Longrightarrow> \<not>X" "B" "S" shows "\<not>X" using assms by blast
lemma blanket_birth_conflict:
  assumes "B \<Longrightarrow> \<not>X" "B" "X" shows False using assms by blast
lemma conditional_abiding_distinct_from_status: "abiding_allowed True False True" by (simp add: abiding_allowed_def)
lemma unconditional_birth_blocks_same_scope_sin: "\<not>absolute_birth_allowed True True" by (simp add: absolute_birth_allowed_def)
lemma sinlessness_and_temptation_compatible: "completion_allowed True True False False" by (simp add: completion_allowed_def)
lemma later_completion_without_prior_sin: "completion_allowed True True True False" by (simp add: completion_allowed_def)
lemma sinlessness_conflicts_with_prior_sin: "\<not>completion_allowed True True True True" by (simp add: completion_allowed_def)
lemma present_adoption_before_redemption: "adoption_allowed True True False False" by (simp add: adoption_allowed_def)
lemma forced_same_stage_conflict: "\<not>adoption_allowed True True False True" by (simp add: adoption_allowed_def)
lemma unique_source_received_life_compatible: "life_allowed True True False True" by (simp add: life_allowed_def)
lemma same_mode_absolute_exclusion_conflict: "\<not>life_allowed True True True True" by (simp add: life_allowed_def)
lemma participation_without_identity: "participation_allowed True False True" by (simp add: participation_allowed_def)
lemma identical_subject_differing_property_conflict: "\<not>participation_allowed True True True" by (simp add: participation_allowed_def)
lemma promise_heir_without_physical_descent: "heir_allowed True False False" by (simp add: heir_allowed_def)
lemma physical_descent_required_conflict: "\<not>heir_allowed True False True" by (simp add: heir_allowed_def)
lemma credit_before_rite_with_later_obedience: "credit_allowed True True False False" by (simp add: credit_allowed_def)
lemma required_prior_rite_conflicts_with_credit: "\<not>credit_allowed True True False True" by (simp add: credit_allowed_def)
end
