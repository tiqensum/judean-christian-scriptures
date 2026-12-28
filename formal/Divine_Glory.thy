theory Divine_Glory
  imports Heavenly_Continuity
begin
record dg_bridges =
  dg_permanent :: bool
  dg_pure :: bool
  dg_sin_impurity :: bool
  dg_no_curse :: bool
  dg_sin_curse :: bool
record dg_trial =
  dg_resident :: bool
  dg_impure :: bool
  dg_sin :: bool
  dg_cursed :: bool
definition dg_b where
 "dg_b p u s n j = \<lparr>dg_permanent=p,dg_pure=u,dg_sin_impurity=s,dg_no_curse=n,dg_sin_curse=j\<rparr>"
definition dg_t where
 "dg_t m d a c = \<lparr>dg_resident=m,dg_impure=d,dg_sin=a,dg_cursed=c\<rparr>"
definition dg_bits :: "bool list" where "dg_bits = [False,True]"
definition dg_bundles :: "dg_bridges list" where
 "dg_bundles = concat (map (\<lambda>p. concat (map (\<lambda>u. concat (map (\<lambda>s.
 concat (map (\<lambda>n. map (dg_b p u s n) dg_bits) dg_bits)) dg_bits)) dg_bits)) dg_bits)"
definition dg_trials :: "dg_trial list" where
 "dg_trials = concat (map (\<lambda>m. concat (map (\<lambda>d. concat (map (\<lambda>a.
 map (dg_t m d a) dg_bits) dg_bits)) dg_bits)) dg_bits)"
definition dg_allowed where
 "dg_allowed b t \<longleftrightarrow>
 (dg_permanent b \<longrightarrow> dg_resident t) \<and>
 (dg_pure b \<longrightarrow> dg_resident t \<longrightarrow> \<not> dg_impure t) \<and>
 (dg_sin_impurity b \<longrightarrow> dg_sin t \<longrightarrow> dg_impure t) \<and>
 (dg_no_curse b \<longrightarrow> dg_resident t \<longrightarrow> \<not> dg_cursed t) \<and>
 (dg_sin_curse b \<longrightarrow> dg_sin t \<longrightarrow> dg_cursed t)"
definition dg_viable where "dg_viable b = filter (dg_allowed b) dg_trials"
definition dg_closes where
 "dg_closes b \<longleftrightarrow> dg_viable b \<noteq> [] \<and> list_all (\<lambda>t. \<not> dg_sin t) (dg_viable b)"
definition dg_predicted where
 "dg_predicted b \<longleftrightarrow> dg_permanent b \<and>
 ((dg_pure b \<and> dg_sin_impurity b) \<or> (dg_no_curse b \<and> dg_sin_curse b))"
lemma all_bundles_nonempty: "list_all (\<lambda>b. dg_viable b \<noteq> []) dg_bundles" by code_simp
lemma exact_two_final_order_routes:
 "list_all (\<lambda>b. dg_closes b = dg_predicted b) dg_bundles" by code_simp
lemma purity_route: "dg_closes (dg_b True True True False False)" by code_simp
lemma curse_route: "dg_closes (dg_b True False False True True)" by code_simp
lemma entry_without_residence_insufficient:
 "dg_allowed (dg_b False True True True True) (dg_t False True True True)" by code_simp
lemma permanent_entry_without_resident_purity_insufficient:
 "dg_allowed (dg_b True False True False False) (dg_t True True True False)" by code_simp
lemma purity_without_act_scope_insufficient:
 "dg_allowed (dg_b True True False False False) (dg_t True False True False)" by code_simp
lemma no_curse_without_act_scope_insufficient:
 "dg_allowed (dg_b True False False True False) (dg_t True False True False)" by code_simp

lemma permanent_purity_excludes_sin:
 fixes resident impure sin :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>t. start \<le> t \<Longrightarrow> resident a t"
   "\<And>t. resident a t \<Longrightarrow> \<not> impure a t"
   "\<And>t. sin a t \<Longrightarrow> impure a t"
 shows "\<And>t. start \<le> t \<Longrightarrow> \<not> sin a t" using assms by blast
lemma permanent_no_curse_excludes_sin:
 fixes resident cursed sin :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>t. start \<le> t \<Longrightarrow> resident a t"
   "\<And>t. resident a t \<Longrightarrow> \<not> cursed a t"
   "\<And>t. sin a t \<Longrightarrow> cursed a t"
 shows "\<And>t. start \<le> t \<Longrightarrow> \<not> sin a t" using assms by blast

datatype dg_agent = DGSource | DGMessiah | DGMinister | DGHeir
definition dg_intrinsic where "dg_intrinsic x \<longleftrightarrow> x = DGSource"
definition dg_deathless :: "dg_agent \<Rightarrow> bool" where "dg_deathless x = True"
definition dg_rule where "dg_rule x \<longleftrightarrow> x = DGMessiah \<or> x = DGHeir"
lemma derived_life_compatible_with_one_source:
 "dg_intrinsic DGSource \<and> \<not> dg_intrinsic DGMessiah \<and> dg_deathless DGSource \<and> dg_deathless DGMessiah"
 by (simp add: dg_intrinsic_def dg_deathless_def)
lemma equal_life_not_equal_rule:
 "dg_deathless DGMinister = dg_deathless DGHeir \<and> dg_rule DGMinister \<noteq> dg_rule DGHeir"
 by (simp add: dg_deathless_def dg_rule_def)
lemma equal_attribute_not_identity:
 "dg_deathless DGMinister = dg_deathless DGHeir \<and> DGMinister \<noteq> DGHeir"
 by (simp add: dg_deathless_def)
lemma unqualified_unique_possession_inconsistent:
 fixes life :: "'a \<Rightarrow> bool"
 assumes "\<And>a. life a \<Longrightarrow> a = g" "x \<noteq> g" "life x"
 shows False using assms by blast
lemma intrinsic_uniqueness_does_not_forbid_received_life:
 fixes intrinsic life :: "'a \<Rightarrow> bool"
 assumes "\<And>a. intrinsic a \<Longrightarrow> a = g" "x \<noteq> g" "life x"
 shows "life x \<and> \<not> intrinsic x" using assms by blast

record dg_formation =
  dg_escaped :: bool
  dg_bodily_complete :: bool
  dg_entangled_later :: bool
definition dg_provisional where
 "dg_provisional = \<lparr>dg_escaped=True,dg_bodily_complete=False,dg_entangled_later=True\<rparr>"
definition dg_final where
 "dg_final = \<lparr>dg_escaped=True,dg_bodily_complete=True,dg_entangled_later=False\<rparr>"
lemma escape_without_completion:
 "dg_escaped dg_provisional \<and> \<not> dg_bodily_complete dg_provisional"
 by (simp add: dg_provisional_def)
lemma escape_without_irreversibility:
 "dg_escaped dg_provisional \<and> dg_entangled_later dg_provisional"
 by (simp add: dg_provisional_def)
lemma escape_shared_not_same_outcome:
 "dg_escaped dg_provisional = dg_escaped dg_final \<and> dg_entangled_later dg_provisional \<noteq> dg_entangled_later dg_final"
 by (simp add: dg_provisional_def dg_final_def)
lemma historical_transfer_of_purity:
 fixes heavenly resident impure sin :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>a t. heavenly a t \<Longrightarrow> resident a t"
   "\<And>a t. resident a t \<Longrightarrow> \<not> impure a t"
   "\<And>a t. sin a t \<Longrightarrow> impure a t"
 shows "\<And>a t. heavenly a t \<Longrightarrow> \<not> sin a t" using assms by blast

definition dg_matrix :: "bool list list" where
 "dg_matrix = map (\<lambda>b. map (dg_allowed b) dg_trials) dg_bundles"
definition dg_signature :: "nat list" where
 "dg_signature = map (foldl (\<lambda>n bit. n*2 + (if bit then 1 else 0)) 0) dg_matrix"
definition dg_counts where "dg_counts = map (\<lambda>b. length (dg_viable b)) dg_bundles"
lemma exact_matrix: "dg_matrix = [[True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True], [True, True, False, True, True, True, False, True, True, True, False, True, True, True, False, True], [True, True, True, True, True, True, True, True, True, False, True, False, True, False, True, False], [True, True, False, True, True, True, False, True, True, False, False, False, True, False, False, False], [True, True, False, False, True, True, True, True, True, True, False, False, True, True, True, True], [True, True, False, False, True, True, False, True, True, True, False, False, True, True, False, True], [True, True, False, False, True, True, True, True, True, False, False, False, True, False, True, False], [True, True, False, False, True, True, False, True, True, False, False, False, True, False, False, False], [True, True, True, True, True, True, True, True, True, True, True, True, False, False, False, False], [True, True, False, True, True, True, False, True, True, True, False, True, False, False, False, False], [True, True, True, True, True, True, True, True, True, False, True, False, False, False, False, False], [True, True, False, True, True, True, False, True, True, False, False, False, False, False, False, False], [True, True, False, False, True, True, True, True, True, True, False, False, False, False, False, False], [True, True, False, False, True, True, False, True, True, True, False, False, False, False, False, False], [True, True, False, False, True, True, True, True, True, False, False, False, False, False, False, False], [True, True, False, False, True, True, False, True, True, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, True, True, True, True, True, True, True, True], [False, False, False, False, False, False, False, False, True, True, False, True, True, True, False, True], [False, False, False, False, False, False, False, False, True, False, True, False, True, False, True, False], [False, False, False, False, False, False, False, False, True, False, False, False, True, False, False, False], [False, False, False, False, False, False, False, False, True, True, False, False, True, True, True, True], [False, False, False, False, False, False, False, False, True, True, False, False, True, True, False, True], [False, False, False, False, False, False, False, False, True, False, False, False, True, False, True, False], [False, False, False, False, False, False, False, False, True, False, False, False, True, False, False, False], [False, False, False, False, False, False, False, False, True, True, True, True, False, False, False, False], [False, False, False, False, False, False, False, False, True, True, False, True, False, False, False, False], [False, False, False, False, False, False, False, False, True, False, True, False, False, False, False, False], [False, False, False, False, False, False, False, False, True, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, True, True, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, True, True, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, True, False, False, False, False, False, False, False], [False, False, False, False, False, False, False, False, True, False, False, False, False, False, False, False]]" by code_simp
lemma exact_signature: "dg_signature = [65535, 56797, 65450, 56712, 53199, 52685, 53130, 52616, 65520, 56784, 65440, 56704, 53184, 52672, 53120, 52608, 255, 221, 170, 136, 207, 205, 138, 136, 240, 208, 160, 128, 192, 192, 128, 128]"
 unfolding dg_signature_def exact_matrix by simp
lemma exact_counts: "dg_counts = [16, 12, 12, 8, 12, 10, 9, 7, 12, 9, 10, 7, 8, 7, 7, 6, 8, 6, 4, 2, 6, 5, 3, 2, 4, 3, 2, 1, 2, 2, 1, 1]" by code_simp
end
