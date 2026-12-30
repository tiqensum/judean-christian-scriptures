theory Seed_Spirit_Faith imports Main
begin
definition seed_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "seed_allowed collective represented singleOnly = (\<not>(collective \<and> singleOnly) \<and> (represented \<or> collective))"
definition blow_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "blow_allowed sameRoot head heel equalEffects mandatoryEquality = (sameRoot \<and> head \<and> heel \<and> (\<not>mandatoryEquality \<or> equalEffects))"
definition blessing_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool" where
  "blessing_allowed invocation bestowed = (invocation \<or> bestowed)"
definition credit_allowed :: "bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool \<Rightarrow> bool" where
  "credit_allowed credited beforeRite laterObeys priorRiteRequired = (credited \<and> laterObeys \<and> (\<not>priorRiteRequired \<or> \<not>beforeRite))"
lemma representative_and_collective: "seed_allowed True True False" by (simp add: seed_allowed_def)
lemma representative_only_conflict: "\<not>seed_allowed True True True" by (simp add: seed_allowed_def)
lemma same_verb_distinct_effects: "blow_allowed True True True False False" by (simp add: blow_allowed_def)
lemma forced_same_effect_conflict: "\<not>blow_allowed True True True False True" by (simp add: blow_allowed_def)
lemma countdown_at_flood_implies_announcement_age: "(600::nat) - 120 = 480" by simp
lemma countdown_after_genealogy_age_conflict: "(500::nat) + 120 \<noteq> 600" by simp
lemma noah_after_flood_exceeds_cap: "(350::nat) > 120" by simp
lemma shem_after_flood_exceeds_cap: "(500::nat) > 120" by simp
lemma invocation_and_received_blessing_compatible: "blessing_allowed True True" by (simp add: blessing_allowed_def)
lemma invocation_does_not_entail_bestowal: "blessing_allowed True False" by (simp add: blessing_allowed_def)
lemma bestowed_without_invocation_possible: "blessing_allowed False True" by (simp add: blessing_allowed_def)
lemma earlier_credit_later_obedience: "credit_allowed True True True False" by (simp add: credit_allowed_def)
lemma earlier_credit_ritual_prerequisite_conflict: "\<not>credit_allowed True True True True" by (simp add: credit_allowed_def)
lemma impossible_prior_requirement: fixes tCredit tRite :: nat assumes "tCredit < tRite" "tRite \<le> tCredit" shows False using assms by auto
end
