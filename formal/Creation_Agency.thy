theory Creation_Agency imports Main
begin
text \<open>Conditional creation and agency discriminators only: no biblical ontology
axioms. Paired with CreationAgency.lean in this checkpoint.\<close>
definition role_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "role_allowed s n r c a = (r \<and> c \<and> a)"
definition personal_sending_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "personal_sending_allowed s n r c a = (role_allowed s n r c a \<and> \<not> s)"
definition creation_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "creation_allowed one independent mediated banned = (\<not> (one \<and> independent) \<and> \<not> (mediated \<and> banned))"
definition spirit_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "spirit_allowed s l a i = (s \<and> (l \<or> a) \<and> (\<not> i \<or> a) \<and> \<not> (l \<and> i))"
definition prior_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "prior_allowed a p e = ((a \<or> p) \<and> (\<not> a \<or> e))"
lemma role_same_person_countermodel: "role_allowed True False True True True" by (simp add: role_allowed_def)
lemma role_distinct_person_countermodel: "role_allowed False False True True True" by (simp add: role_allowed_def)
lemma sending_distinct_shared_nature: "personal_sending_allowed False True True True True" by (simp add: personal_sending_allowed_def role_allowed_def)
lemma sending_distinct_different_nature: "personal_sending_allowed False False True True True" by (simp add: personal_sending_allowed_def role_allowed_def)
lemma irreflexive_sending_blocks_same: "\<not> personal_sending_allowed True n r c a" by (simp add: personal_sending_allowed_def)
lemma exclusive_source_blocks_rival: "\<not> creation_allowed True True m b" by (simp add: creation_allowed_def)
lemma source_mediation_countermodel: "creation_allowed True False True False" by (simp add: creation_allowed_def)
lemma strict_participation_ban_conflict: "\<not> creation_allowed one independent True True" by (simp add: creation_allowed_def)
lemma literal_spirit_trial: "spirit_allowed True True False False" by (simp add: spirit_allowed_def)
lemma attributed_spirit_trial: "spirit_allowed True False True False" by (simp add: spirit_allowed_def)
lemma inert_without_attribution_conflict: "\<not> spirit_allowed True l False True" by (cases l, simp_all add: spirit_allowed_def)
lemma prospective_without_prior_trial: "prior_allowed False True False" by (simp add: prior_allowed_def)
lemma actual_prior_possession_requires_existence: "\<not> prior_allowed True p False" by (simp add: prior_allowed_def)
end
