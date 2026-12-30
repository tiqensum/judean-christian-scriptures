theory Cain_Abel imports Main
begin
definition warning_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "warning_allowed warned desire resisted acted = (warned \<and> \<not>(resisted \<and> acted))"
definition sacrifice_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "sacrifice_allowed offered blood accepted necessary = (offered \<and> (\<not>necessary \<or> \<not>accepted \<or> blood))"
definition regard_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "regard_allowed offered accepted necessary good = (offered \<and> (\<not>accepted \<or> \<not>necessary \<or> good))"
definition judgment_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "judgment_allowed currentlyUnremitted punished protected absolved = (\<not>(currentlyUnremitted \<and> absolved))"
definition witness_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "witness_allowed term force necessary = (term \<and> (\<not>necessary \<or> force))"
definition response_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "response_allowed rejected offer reform persistent = (rejected \<and> offer \<and> (\<not>persistent \<or> \<not>reform))"
lemma desire_and_resistance_compatible: "warning_allowed True True True False" by (simp add: warning_allowed_def)
lemma warning_does_not_entail_compliance: "warning_allowed True True False True" by (simp add: warning_allowed_def)
lemma resistance_and_act_same_scope_conflict: "\<not>warning_allowed True True True True" by (simp add: warning_allowed_def)
lemma bloodless_accepted_under_nonuniversal_requirement: "sacrifice_allowed True False True False" by (simp add: sacrifice_allowed_def)
lemma local_blood_required_conflict: "\<not>sacrifice_allowed True False True True" by (simp add: sacrifice_allowed_def)
lemma blood_offering_not_sufficient: "sacrifice_allowed True True False True" by (simp add: sacrifice_allowed_def)
lemma offering_not_sufficient_for_regard: "regard_allowed True False True False" by (simp add: regard_allowed_def)
lemma guilty_can_be_judged_and_protected: "judgment_allowed True True True False" by (simp add: judgment_allowed_def)
lemma protection_does_not_entail_absolution: "judgment_allowed True False True False" by (simp add: judgment_allowed_def)
lemma same_lexeme_different_context_force: "witness_allowed True False False" by (simp add: witness_allowed_def)
lemma forced_same_force_conflict: "\<not>witness_allowed True False True" by (simp add: witness_allowed_def)
lemma warning_after_rejection_can_offer_reform: "response_allowed True True True False" by (simp add: response_allowed_def)
lemma forced_persistent_rejection_conflicts_with_reform: "\<not>response_allowed True True True True" by (simp add: response_allowed_def)
lemma necessity_not_sufficiency: "(False \<longrightarrow> True) \<and> True \<and> \<not>False" by simp
end
