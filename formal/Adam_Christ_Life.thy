theory Adam_Christ_Life
  imports Correspondence_Closure
begin

datatype ac_body = MortalBody | DeadBody | IncorruptibleBody
record ac_snapshot =
  ac_body :: ac_body
  ac_child :: bool
  ac_life_in_son :: bool
  ac_sin :: bool
  ac_unforgiven :: bool
  ac_abiding :: bool
definition ac_mk where
 "ac_mk b c l s u a = \<lparr>ac_body=b,ac_child=c,ac_life_in_son=l,ac_sin=s,ac_unforgiven=u,ac_abiding=a\<rparr>"
definition ac_deathless where "ac_deathless s \<longleftrightarrow> ac_body s = IncorruptibleBody"
definition ac_coherent where
 "ac_coherent s \<longleftrightarrow> (ac_unforgiven s \<longrightarrow> ac_sin s) \<and>
  (ac_deathless s \<longrightarrow> \<not> ac_sin s \<and> \<not> ac_unforgiven s \<and> ac_abiding s)"
datatype ac_witness = AdamCreated | AdamTransgressed | ChristMortalAC | ChristDeadAC | ChristRisenAC |
  BelieverSinConfessed | BelieverAbiding | BelieverDeadAC | BelieverRisenAC | JudgedRaised | HeavenlyServantAC
fun ac_state where
 "ac_state AdamCreated = ac_mk MortalBody True False False False True" |
 "ac_state AdamTransgressed = ac_mk MortalBody True False True True False" |
 "ac_state ChristMortalAC = ac_mk MortalBody True False False False True" |
 "ac_state ChristDeadAC = ac_mk DeadBody True False False False True" |
 "ac_state ChristRisenAC = ac_mk IncorruptibleBody True False False False True" |
 "ac_state BelieverSinConfessed = ac_mk MortalBody True True True False False" |
 "ac_state BelieverAbiding = ac_mk MortalBody True True False False True" |
 "ac_state BelieverDeadAC = ac_mk DeadBody True True False False True" |
 "ac_state BelieverRisenAC = ac_mk IncorruptibleBody True True False False True" |
 "ac_state JudgedRaised = ac_mk MortalBody False False True True False" |
 "ac_state HeavenlyServantAC = ac_mk IncorruptibleBody True False False False True"
definition ac_witnesses where
 "ac_witnesses = [AdamCreated,AdamTransgressed,ChristMortalAC,ChristDeadAC,ChristRisenAC,
  BelieverSinConfessed,BelieverAbiding,BelieverDeadAC,BelieverRisenAC,JudgedRaised,HeavenlyServantAC]"
lemmas ac_defs = ac_mk_def ac_deathless_def ac_coherent_def ac_witnesses_def

lemma constructive_witness_coherent: "list_all (\<lambda>w. ac_coherent (ac_state w)) ac_witnesses" by code_simp
lemma created_life_not_irreversible_immortality:
 "ac_child (ac_state AdamCreated) \<and> \<not> ac_deathless (ac_state AdamCreated)" by (simp add: ac_defs)
lemma sinless_mortal_then_dead_then_immortal:
 "\<not> ac_sin (ac_state ChristMortalAC) \<and> ac_body (ac_state ChristMortalAC) = MortalBody \<and>
  ac_body (ac_state ChristDeadAC) = DeadBody \<and> \<not> ac_sin (ac_state ChristDeadAC) \<and>
  ac_body (ac_state ChristRisenAC) = IncorruptibleBody" by (simp add: ac_defs)
lemma present_life_and_forgiveness_not_bodily_immortality:
 "ac_child (ac_state BelieverSinConfessed) \<and> ac_life_in_son (ac_state BelieverSinConfessed) \<and>
 ac_sin (ac_state BelieverSinConfessed) \<and> \<not> ac_unforgiven (ac_state BelieverSinConfessed) \<and>
 \<not> ac_deathless (ac_state BelieverSinConfessed)" by (simp add: ac_defs)
lemma child_can_abide_after_confession:
 "ac_child (ac_state BelieverSinConfessed) \<and> ac_child (ac_state BelieverAbiding) \<and>
 \<not> ac_abiding (ac_state BelieverSinConfessed) \<and> ac_abiding (ac_state BelieverAbiding)" by (simp add: ac_defs)
lemma bodily_completion_adds_what_present_life_does_not:
 "ac_life_in_son (ac_state BelieverAbiding) \<and> ac_life_in_son (ac_state BelieverRisenAC) \<and>
 \<not> ac_deathless (ac_state BelieverAbiding) \<and> ac_deathless (ac_state BelieverRisenAC)" by (simp add: ac_defs)
lemma raising_not_itself_incorruptibility:
 "ac_body (ac_state JudgedRaised) = MortalBody \<and> ac_body (ac_state BelieverRisenAC) = IncorruptibleBody" by (simp add: ac_defs)

record ac_bridges =
  ac_permanent :: bool
  ac_act_scope :: bool
  ac_unremitted_scope :: bool
  ac_execution :: bool
  ac_no_death :: bool
record ac_trial =
  tr_sin :: bool
  tr_abides :: bool
  tr_unremitted :: bool
  tr_dies :: bool
definition ac_b where
 "ac_b p a u j d = \<lparr>ac_permanent=p,ac_act_scope=a,ac_unremitted_scope=u,ac_execution=j,ac_no_death=d\<rparr>"
definition ac_t where "ac_t s b q x = \<lparr>tr_sin=s,tr_abides=b,tr_unremitted=q,tr_dies=x\<rparr>"
definition ac_bits :: "bool list" where "ac_bits = [False,True]"
definition ac_bridges_list :: "ac_bridges list" where
 "ac_bridges_list = concat (map (\<lambda>p. concat (map (\<lambda>a. concat (map (\<lambda>u.
  concat (map (\<lambda>j. map (ac_b p a u j) ac_bits) ac_bits)) ac_bits)) ac_bits)) ac_bits)"
definition ac_trials :: "ac_trial list" where
 "ac_trials = concat (map (\<lambda>s. concat (map (\<lambda>b. concat (map (\<lambda>q.
  map (ac_t s b q) ac_bits) ac_bits)) ac_bits)) ac_bits)"
definition ac_allowed where
 "ac_allowed b t \<longleftrightarrow>
  (tr_unremitted t \<longrightarrow> tr_sin t) \<and> (ac_permanent b \<longrightarrow> tr_abides t) \<and>
  (ac_act_scope b \<longrightarrow> tr_abides t \<longrightarrow> \<not> tr_sin t) \<and>
  (ac_unremitted_scope b \<longrightarrow> tr_sin t \<longrightarrow> tr_unremitted t) \<and>
  (ac_execution b \<longrightarrow> tr_unremitted t \<longrightarrow> tr_dies t) \<and>
  (ac_no_death b \<longrightarrow> \<not> tr_dies t)"
definition ac_viable where "ac_viable b = filter (ac_allowed b) ac_trials"
definition ac_excludes where
 "ac_excludes b \<longleftrightarrow> ac_viable b \<noteq> [] \<and> list_all (\<lambda>t. \<not> tr_sin t) (ac_viable b)"
definition ac_predicted where
 "ac_predicted b \<longleftrightarrow> (ac_permanent b \<and> ac_act_scope b) \<or>
  (ac_unremitted_scope b \<and> ac_execution b \<and> ac_no_death b)"
lemma all_bridge_sets_nonempty: "list_all (\<lambda>b. ac_viable b \<noteq> []) ac_bridges_list" by code_simp
lemma exact_two_routes: "list_all (\<lambda>b. ac_excludes b = ac_predicted b) ac_bridges_list" by code_simp
lemma abiding_route_without_penalty_route: "ac_excludes (ac_b True True False False False)" by code_simp
lemma death_route_without_abiding_route: "ac_excludes (ac_b False False True True True)" by code_simp
lemma remission_blocks_death_only_route:
 "ac_allowed (ac_b False False False True True) (ac_t True False False False)" by code_simp
lemma permanent_abiding_without_act_scope_insufficient:
 "ac_allowed (ac_b True False False False True) (ac_t True True False False)" by code_simp

lemma permanent_abiding_excludes_sin:
 fixes complete abides sin :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>x start t. complete x start \<Longrightarrow> start \<le> t \<Longrightarrow> abides x t"
   "\<And>x t. abides x t \<Longrightarrow> \<not> sin x t"
 shows "\<And>x start t. complete x start \<Longrightarrow> start \<le> t \<Longrightarrow> \<not> sin x t"
 using assms by blast
lemma completion_unremitted_execution_route:
 fixes complete sin unremitted dies :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>x t. complete x t \<Longrightarrow> sin x t \<Longrightarrow> unremitted x t"
  "\<And>x t. unremitted x t \<Longrightarrow> dies x t"
  "\<And>x t. complete x t \<Longrightarrow> \<not> dies x t"
 shows "\<And>x t. complete x t \<Longrightarrow> \<not> sin x t" using assms by blast
lemma historical_heavenly_scope_still_needed:
 fixes heavenly :: "'a \<Rightarrow> bool" and complete sin :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>x t. heavenly x \<Longrightarrow> complete x t"
  "\<And>x t. complete x t \<Longrightarrow> \<not> sin x t" "sin x t"
 shows "\<not> heavenly x" using assms by blast
lemma pattern_scope_does_not_exclude_act: "\<exists>act pattern::bool. act \<and> \<not> pattern" by auto

definition ac_matrix :: "bool list list" where
 "ac_matrix = map (\<lambda>b. map (ac_allowed b) ac_trials) ac_bridges_list"
definition ac_signature :: "nat list" where
 "ac_signature = map (foldl (\<lambda>n bit. n*2 + (if bit then 1 else 0)) 0) ac_matrix"
definition ac_counts where "ac_counts = map (\<lambda>b. length (ac_viable b)) ac_bridges_list"
lemma exact_matrix: "ac_matrix = [[True, True, False, False, True, True, False, False, True, True, True, True, True, True, True, True], [True, False, False, False, True, False, False, False, True, False, True, False, True, False, True, False], [True, True, False, False, True, True, False, False, True, True, False, True, True, True, False, True], [True, False, False, False, True, False, False, False, True, False, False, False, True, False, False, False], [True, True, False, False, True, True, False, False, False, False, True, True, False, False, True, True], [True, False, False, False, True, False, False, False, False, False, True, False, False, False, True, False], [True, True, False, False, True, True, False, False, False, False, False, True, False, False, False, True], [True, False, False, False, True, False, False, False, False, False, False, False, False, False, False, False], [True, True, False, False, True, True, False, False, True, True, True, True, False, False, False, False], [True, False, False, False, True, False, False, False, True, False, True, False, False, False, False, False], [True, True, False, False, True, True, False, False, True, True, False, True, False, False, False, False], [True, False, False, False, True, False, False, False, True, False, False, False, False, False, False, False], [True, True, False, False, True, True, False, False, False, False, True, True, False, False, False, False], [True, False, False, False, True, False, False, False, False, False, True, False, False, False, False, False], [True, True, False, False, True, True, False, False, False, False, False, True, False, False, False, False], [True, False, False, False, True, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, True, False, False, False, False, False, False, True, True, True, True], [False, False, False, False, True, False, False, False, False, False, False, False, True, False, True, False], [False, False, False, False, True, True, False, False, False, False, False, False, True, True, False, True], [False, False, False, False, True, False, False, False, False, False, False, False, True, False, False, False], [False, False, False, False, True, True, False, False, False, False, False, False, False, False, True, True], [False, False, False, False, True, False, False, False, False, False, False, False, False, False, True, False], [False, False, False, False, True, True, False, False, False, False, False, False, False, False, False, True], [False, False, False, False, True, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, True, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, True, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, True, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, False, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, True, False, False, False, False, False, False, False, False, False, False], [False, False, False, False, True, False, False, False, False, False, False, False, False, False, False, False]]" by code_simp
lemma exact_signature: "ac_signature = [52479, 34986, 52445, 34952, 52275, 34850, 52241, 34816, 52464, 34976, 52432, 34944, 52272, 34848, 52240, 34816, 3087, 2058, 3085, 2056, 3075, 2050, 3073, 2048, 3072, 2048, 3072, 2048, 3072, 2048, 3072, 2048]"
  unfolding ac_signature_def exact_matrix by simp
lemma exact_counts: "ac_counts = [12, 6, 10, 4, 8, 4, 6, 2, 8, 4, 7, 3, 6, 3, 5, 2, 6, 3, 5, 2, 4, 2, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1]" by code_simp
end
