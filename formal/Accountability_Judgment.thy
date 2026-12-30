theory Accountability_Judgment imports Inheritance_Life_Judgment
begin

text \<open>Constraint tests only. The focal dead person is stipulated outside
explicit revelation; interpretation bridges do not enter as axioms.\<close>
datatype aj_bridge = AJB bool bool bool
datatype aj_trial = AJT bool bool bool
fun aj_allowed :: "aj_bridge \<Rightarrow> aj_trial \<Rightarrow> bool" where
  "aj_allowed (AJB u a k) (AJT t r q) =
    ((\<not> t \<or> r) \<and> (\<not> u \<or> t) \<and>
      (\<not> a \<or> \<not> r \<or> q) \<and> (\<not> k \<or> \<not> q))"
definition aj_bits :: "bool list" where "aj_bits = [False,True]"
definition aj_bridges :: "aj_bridge list" where
  "aj_bridges = concat (map (\<lambda>u. concat (map (\<lambda>a. map (AJB u a) aj_bits) aj_bits)) aj_bits)"
definition aj_trials :: "aj_trial list" where
  "aj_trials = concat (map (\<lambda>t. concat (map (\<lambda>r. map (AJT t r) aj_bits) aj_bits)) aj_bits)"
definition aj_viable :: "aj_bridge \<Rightarrow> aj_trial list" where
  "aj_viable b = filter (aj_allowed b) aj_trials"
definition aj_conflict :: "aj_bridge \<Rightarrow> bool" where
  "aj_conflict b = (aj_viable b = [])"
fun aj_predicted :: "aj_bridge \<Rightarrow> bool" where
  "aj_predicted (AJB u a k) = (u \<and> a \<and> k)"

lemma scope_bridge_count: "length aj_bridges = 8" by (simp add: aj_bridges_def aj_bits_def)
lemma scope_trial_count: "length aj_trials = 8" by (simp add: aj_trials_def aj_bits_def)
lemma exact_scope_conflict: "list_all (\<lambda>b. aj_conflict b = aj_predicted b) aj_bridges"
  by (simp add: aj_conflict_def aj_viable_def aj_bridges_def aj_trials_def aj_bits_def)
lemma narrow_domain_countermodel: "aj_allowed (AJB False True True) (AJT False False False)" by simp
lemma raising_without_accountability_countermodel: "aj_allowed (AJB True False True) (AJT True True False)" by simp
lemma broader_accountability_countermodel: "aj_allowed (AJB True True False) (AJT True True True)" by simp
lemma scope_incompatibility:
  assumes "\<And>x. dead x \<Longrightarrow> tomb x" "\<And>x. tomb x \<Longrightarrow> raised x"
    "\<And>x. raised x \<Longrightarrow> accountable x" "\<And>x. accountable x \<Longrightarrow> explicit x"
    "dead x" "\<not> explicit x"
  shows False using assms by blast

datatype aj_response = AJR bool bool nat
fun aj_luke :: "aj_response \<Rightarrow> bool" where
  "aj_luke (AJR k w p) = (if w then (if k then p = 2 else p = 1) else p = 0)"
lemma ignorance_not_no_penalty: "aj_luke (AJR False True 1)" by simp
lemma knowledge_aggravates_penalty: "aj_luke (AJR True True 2) \<and> aj_luke (AJR False True 1) \<and> (1::nat) < 2" by simp
lemma knowledge_not_sufficient_for_penalty: "aj_luke (AJR True False 0)" by simp

datatype aj_hearing = AJH bool bool bool
fun aj_tribunal :: "aj_hearing \<Rightarrow> bool" where "aj_tribunal (AJH b p a) = (\<not> b \<or> p)"
fun aj_no_adverse :: "aj_hearing \<Rightarrow> bool" where "aj_no_adverse (AJH b p a) = (\<not> b \<or> \<not> a)"
fun aj_no_appearance :: "aj_hearing \<Rightarrow> bool" where "aj_no_appearance (AJH b p a) = (\<not> b \<or> \<not> p)"
fun aj_believer :: "aj_hearing \<Rightarrow> bool" where "aj_believer (AJH b p a) = b"
lemma adverse_reading_compatible: "aj_tribunal (AJH True True False) \<and> aj_no_adverse (AJH True True False)" by simp
lemma no_appearance_reading_conflict:
  assumes "aj_believer h" "aj_tribunal h" "aj_no_appearance h"
  shows False using assms by (cases h, auto)

lemma strict_staging_conflicts_same_event:
  fixes raising verdict grant :: nat
  assumes "raising < verdict" "verdict < grant" "grant \<le> raising"
  shows False using assms by linarith
lemma simultaneous_verdict_grant_possible: "\<exists>r v g::nat. r = v \<and> v = g \<and> g \<le> r" by auto
lemma prior_verdict_possible: "\<exists>r v g::nat. v < r \<and> g = r \<and> g \<le> r"
  by (rule exI[of _ 1], rule exI[of _ 0], rule exI[of _ 1], simp)
lemma phased_event_possible:
  "\<exists>emergence verdict grant completed::nat.
    emergence < verdict \<and> verdict < grant \<and> grant \<le> completed \<and> emergence < completed"
  by (rule exI[of _ 0], rule exI[of _ 1], rule exI[of _ 2], rule exI[of _ 2], simp)
lemma plurality_compatible_with_all:
  "\<exists>xs::bool list. 2 \<le> length xs \<and> list_all id xs"
  by (rule exI[of _ "[True,True]"], simp)
lemma plurality_compatible_with_subset:
  "\<exists>xs::bool list. 2 \<le> length (filter id xs) \<and> \<not> list_all id xs"
  by (rule exI[of _ "[True,True,False]"], simp)

end
