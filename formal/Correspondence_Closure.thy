theory Correspondence_Closure
  imports Shared_Seedbed
begin

record sync_bridges =
  historical :: bool
  nonmarriage :: bool
  nonsin :: bool
  same_origin :: bool
record sync_model =
  f_heavenly :: bool
  f_complete :: bool
  j_heavenly :: bool
  j_complete :: bool

definition sync_allowed where
  "sync_allowed b m \<longleftrightarrow>
    (historical b \<longrightarrow> f_heavenly m \<longrightarrow> f_complete m) \<and>
    (historical b \<longrightarrow> j_heavenly m \<longrightarrow> j_complete m) \<and>
    (nonmarriage b \<longrightarrow> \<not> f_complete m) \<and>
    (nonsin b \<longrightarrow> \<not> j_complete m) \<and>
    (same_origin b \<longrightarrow> f_heavenly m = j_heavenly m)"

definition sync_bs :: "bool list" where "sync_bs = [False,True]"
definition sync_bridges_list :: "sync_bridges list" where
  "sync_bridges_list =
   concat (map (\<lambda>h. concat (map (\<lambda>m. concat (map (\<lambda>s. map
     (\<lambda>i. \<lparr>historical=h,nonmarriage=m,nonsin=s,same_origin=i\<rparr>) sync_bs)
     sync_bs)) sync_bs)) sync_bs)"
definition sync_models_list :: "sync_model list" where
  "sync_models_list =
   concat (map (\<lambda>f. concat (map (\<lambda>c. concat (map (\<lambda>j. map
     (\<lambda>d. \<lparr>f_heavenly=f,f_complete=c,j_heavenly=j,j_complete=d\<rparr>) sync_bs)
     sync_bs)) sync_bs)) sync_bs)"

definition sync_viable where "sync_viable b = filter (sync_allowed b) sync_models_list"
definition sync_f_excluded where
  "sync_f_excluded b \<longleftrightarrow> sync_viable b \<noteq> [] \<and> list_all (\<lambda>m. \<not> f_heavenly m) (sync_viable b)"
definition sync_j_excluded where
  "sync_j_excluded b \<longleftrightarrow> sync_viable b \<noteq> [] \<and> list_all (\<lambda>m. \<not> j_heavenly m) (sync_viable b)"
definition sync_both_excluded where "sync_both_excluded b \<longleftrightarrow> sync_f_excluded b \<and> sync_j_excluded b"

definition sync_b where "sync_b h m s i = \<lparr>historical=h,nonmarriage=m,nonsin=s,same_origin=i\<rparr>"
definition sync_matrix :: "bool list list" where
  "sync_matrix = map (\<lambda>b. map (sync_allowed b) sync_models_list) sync_bridges_list"
definition sync_signature :: "nat list" where
  "sync_signature = map (foldl (\<lambda>n bit. n*2 + (if bit then 1 else 0)) 0) sync_matrix"
definition sync_counts where "sync_counts = map (\<lambda>b. length (sync_viable b)) sync_bridges_list"


lemma no_empty_model_set: "list_all (\<lambda>b. sync_viable b \<noteq> []) sync_bridges_list"
  by code_simp
lemma father_exact_minimal_bridge:
  "list_all (\<lambda>b. sync_f_excluded b = (historical b \<and> (nonmarriage b \<or> (same_origin b \<and> nonsin b)))) sync_bridges_list"
  by code_simp
lemma judged_exact_minimal_bridge:
  "list_all (\<lambda>b. sync_j_excluded b = (historical b \<and> (nonsin b \<or> (same_origin b \<and> nonmarriage b)))) sync_bridges_list"
  by code_simp
lemma both_exact_minimal_bridge:
  "list_all (\<lambda>b. sync_both_excluded b =
   (historical b \<and> ((nonmarriage b \<and> nonsin b) \<or> (same_origin b \<and> (nonmarriage b \<or> nonsin b))))) sync_bridges_list"
  by code_simp

lemma optional_identity_makes_one_exclusion_propagate:
  "sync_both_excluded (sync_b True True False True) \<and>
   sync_both_excluded (sync_b True False True True) \<and>
   \<not> sync_both_excluded (sync_b True True False False) \<and>
   \<not> sync_both_excluded (sync_b True False True False)"
  by code_simp
lemma historical_bridge_necessary_even_with_identity:
  "\<not> sync_both_excluded (sync_b False True True True)"
  by code_simp

lemma promised_dead_heir_must_be_restored:
  assumes "\<And>p. promisedPersonal p \<Longrightarrow> outstanding p \<Longrightarrow> kept p \<Longrightarrow> receipt p"
    "\<And>p. receipt p \<Longrightarrow> living p"
    "\<And>p. dead p \<Longrightarrow> living p \<Longrightarrow> restored p"
    "promisedPersonal p" "outstanding p" "kept p" "dead p"
  shows "receipt p \<and> restored p"
  using assms by blast

lemma deceased_members_heirs_and_raised:
  assumes "\<And>p. inChrist p \<Longrightarrow> heir p"
    "\<And>p. inChrist p \<Longrightarrow> dead p \<Longrightarrow> raised p"
    "inChrist p" "dead p"
  shows "heir p \<and> raised p"
  using assms by blast

lemma inheritance_not_entitled_by_bare_sonship:
  "\<exists>son heir::bool. son \<and> \<not> heir" by auto
lemma historical_fulfilment_not_final_personal_receipt:
  "\<exists>historical personal::bool. historical \<and> \<not> personal" by auto
lemma deathlessness_plus_executed_penalty_excludes_sin:
  assumes "\<And>x. heavenly x \<Longrightarrow> \<not> died x"
    "\<And>x. heavenly x \<Longrightarrow> sinned x \<Longrightarrow> died x"
  shows "\<And>x. heavenly x \<Longrightarrow> \<not> sinned x"
  using assms by blast
(* Shared truth-table certificate: prove the boolean matrix before numeric encoding. *)
lemma exact_matrix: "sync_matrix = [[True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True], [True, True, False, False, True, True, False, False, False, False, True, True, False, False, True, True], [True, False, True, False, True, False, True, False, True, False, True, False, True, False, True, False], [True, False, False, False, True, False, False, False, False, False, True, False, False, False, True, False], [True, True, True, True, False, False, False, False, True, True, True, True, False, False, False, False], [True, True, False, False, False, False, False, False, False, False, True, True, False, False, False, False], [True, False, True, False, False, False, False, False, True, False, True, False, False, False, False, False], [True, False, False, False, False, False, False, False, False, False, True, False, False, False, False, False], [True, True, False, True, True, True, False, True, False, False, False, False, True, True, False, True], [True, True, False, False, True, True, False, False, False, False, False, False, False, False, False, True], [True, False, False, False, True, False, False, False, False, False, False, False, True, False, False, False], [True, False, False, False, True, False, False, False, False, False, False, False, False, False, False, False], [True, True, False, True, False, False, False, False, False, False, False, False, False, False, False, False], [True, True, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [True, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False], [True, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]]" by code_simp
lemma exact_signature: "sync_signature = [65535, 52275, 43690, 34850, 61680, 49200, 41120, 32800, 56589, 52225, 34824, 34816, 53248, 49152, 32768, 32768]"
  unfolding sync_signature_def exact_matrix by simp
lemma exact_counts: "sync_counts = [16, 8, 8, 4, 8, 4, 4, 2, 9, 5, 3, 2, 3, 2, 1, 1]" by code_simp
end
