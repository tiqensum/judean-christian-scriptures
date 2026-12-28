theory Heavenly_Continuity
  imports Adam_Christ_Life
begin
record hc_bridges =
  hc_created :: bool
  hc_forward :: bool
  hc_same :: bool
  hc_comparison :: bool
  hc_no_acquisition :: bool
record hc_trial =
  hc_early :: bool
  hc_event :: bool
  hc_later :: bool
  hc_member_now :: bool
definition hc_b where
 "hc_b c f m d r = \<lparr>hc_created=c,hc_forward=f,hc_same=m,hc_comparison=d,hc_no_acquisition=r\<rparr>"
definition hc_t where
 "hc_t e x n k = \<lparr>hc_early=e,hc_event=x,hc_later=n,hc_member_now=k\<rparr>"
definition hc_bits :: "bool list" where "hc_bits = [False,True]"
definition hc_bridges_list :: "hc_bridges list" where
 "hc_bridges_list = concat (map (\<lambda>c. concat (map (\<lambda>f. concat (map (\<lambda>m.
 concat (map (\<lambda>d. map (hc_b c f m d) hc_bits) hc_bits)) hc_bits)) hc_bits)) hc_bits)"
definition hc_trials :: "hc_trial list" where
 "hc_trials = concat (map (\<lambda>e. concat (map (\<lambda>x. concat (map (\<lambda>n.
 map (hc_t e x n) hc_bits) hc_bits)) hc_bits)) hc_bits)"
definition hc_allowed where
 "hc_allowed b t \<longleftrightarrow>
 (hc_created b \<longrightarrow> hc_early t) \<and>
 (hc_forward b \<longrightarrow> hc_early t \<longrightarrow> hc_event t) \<and>
 (hc_forward b \<longrightarrow> hc_event t \<longrightarrow> hc_later t) \<and>
 (hc_same b \<longrightarrow> hc_member_now t) \<and>
 (hc_comparison b \<longrightarrow> hc_member_now t \<longrightarrow> hc_later t) \<and>
 (hc_no_acquisition b \<longrightarrow> hc_later t \<longrightarrow> hc_event t)"
definition hc_viable where "hc_viable b = filter (hc_allowed b) hc_trials"
definition hc_closes where
 "hc_closes b \<longleftrightarrow> hc_viable b \<noteq> [] \<and> list_all hc_event (hc_viable b)"
definition hc_predicted where
 "hc_predicted b \<longleftrightarrow> (hc_created b \<and> hc_forward b) \<or>
 (hc_same b \<and> hc_comparison b \<and> hc_no_acquisition b)"
lemma nonempty_all_bundles: "list_all (\<lambda>b. hc_viable b \<noteq> []) hc_bridges_list" by code_simp
lemma exact_two_historical_routes:
 "list_all (\<lambda>b. hc_closes b = hc_predicted b) hc_bridges_list" by code_simp
lemma creation_route: "hc_closes (hc_b True True False False False)" by code_simp
lemma continuity_route: "hc_closes (hc_b False False True True True)" by code_simp
lemma retention_and_forward_do_not_backdate:
 "hc_allowed (hc_b False True True True False) (hc_t False False True True)" by code_simp
lemma order_preserved_not_member_retained:
 "hc_allowed (hc_b False True False True True) (hc_t False False False False)" by code_simp
lemma creation_complete_without_forward_not_enough:
 "hc_allowed (hc_b True False True True False) (hc_t True False True True)" by code_simp
datatype hc_agent = HCFirst | HCSecond
definition hc_before where "hc_before x \<longleftrightarrow> x = HCFirst"
definition hc_after where "hc_after x \<longleftrightarrow> x = HCSecond"
lemma continued_order_not_identical_members:
 "hc_before HCFirst \<and> hc_after HCSecond \<and> \<not> hc_after HCFirst"
 by (simp add: hc_before_def hc_after_def)

lemma from_creation_and_permanence:
 fixes original :: "'a \<Rightarrow> bool" and complete :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>a. original a \<Longrightarrow> complete a 0"
    "\<And>a s t. s \<le> t \<Longrightarrow> complete a s \<Longrightarrow> complete a t"
 shows "\<And>a t. original a \<Longrightarrow> complete a t"
 using assms by (metis zero_le)
lemma from_later_and_no_acquisition:
 fixes member complete :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>a. member a e \<Longrightarrow> member a n"
   "\<And>a. member a n \<Longrightarrow> complete a n"
   "\<And>a. e \<le> n \<Longrightarrow> complete a n \<Longrightarrow> complete a e"
   "e \<le> n"
 shows "\<And>a. member a e \<Longrightarrow> complete a e" using assms by blast
lemma historical_completion_excludes_both_actions:
 fixes original :: "'a \<Rightarrow> bool" and complete sin marries :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>a t. original a \<Longrightarrow> complete a t"
   "\<And>a t. complete a t \<Longrightarrow> \<not> sin a t"
   "\<And>a t. complete a t \<Longrightarrow> \<not> marries a t"
 shows "\<And>a t. original a \<Longrightarrow> \<not> sin a t \<and> \<not> marries a t" using assms by blast

record hc_office =
  hc_appointed :: bool
  hc_kept_assignment :: bool
  hc_reserved :: bool
  hc_completed_event :: bool
definition hc_faithful_office where
 "hc_faithful_office = \<lparr>hc_appointed=True,hc_kept_assignment=True,hc_reserved=False,hc_completed_event=True\<rparr>"
definition hc_forfeited_office where
 "hc_forfeited_office = \<lparr>hc_appointed=True,hc_kept_assignment=False,hc_reserved=True,hc_completed_event=False\<rparr>"
lemma prior_appointment_not_proof_of_completion:
 "hc_appointed hc_forfeited_office \<and> \<not> hc_completed_event hc_forfeited_office"
 by (simp add: hc_forfeited_office_def)
lemma kept_for_judgment_not_kept_assignment:
 "hc_reserved hc_forfeited_office \<and> \<not> hc_kept_assignment hc_forfeited_office"
 by (simp add: hc_forfeited_office_def)
lemma office_and_completion_not_identical:
 "hc_appointed hc_faithful_office = hc_appointed hc_forfeited_office \<and>
 hc_completed_event hc_faithful_office \<noteq> hc_completed_event hc_forfeited_office"
 by (simp add: hc_faithful_office_def hc_forfeited_office_def)
lemma culpable_departure_excludes_completed_state:
 fixes complete departure sin :: "'a \<Rightarrow> bool"
 assumes "\<And>a. departure a \<Longrightarrow> sin a"
   "\<And>a. complete a \<Longrightarrow> \<not> sin a" "departure a"
 shows "\<not> complete a" using assms by blast

definition hc_matrix :: "bool list list" where
 "hc_matrix = map (\<lambda>b. map (hc_allowed b) hc_trials) hc_bridges_list"
definition hc_signature :: "nat list" where
 "hc_signature = map (foldl (\<lambda>n bit. n*2 + (if bit then 1 else 0)) 0) hc_matrix"
definition hc_counts where "hc_counts = map (\<lambda>b. length (hc_viable b)) hc_bridges_list"
lemma exact_matrix: "hc_matrix = [[True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True], [True, True, False, False, True, True, True, True, True, True, False, False, True, True, True, True], [True, False, True, True, True, False, True, True, True, False, True, True, True, False, True, True], [True, False, False, False, True, False, True, True, True, False, False, False, True, False, True, True], [False, True, False, True, False, True, False, True, False, True, False, True, False, True, False, True], [False, True, False, False, False, True, False, True, False, True, False, False, False, True, False, True], [False, False, False, True, False, False, False, True, False, False, False, True, False, False, False, True], [False, False, False, False, False, False, False, True, False, False, False, False, False, False, False, True], [True, True, True, True, False, False, True, True, False, False, False, False, False, False, True, True], [True, True, False, False, False, False, True, True, False, False, False, False, False, False, True, True], [True, False, True, True, False, False, True, True, False, False, False, False, False, False, True, True], [True, False, False, False, False, False, True, True, False, False, False, False, False, False, True, True], [False, True, False, True, False, False, False, True, False, False, False, False, False, False, False, True], [False, True, False, False, False, False, False, True, False, False, False, False, False, False, False, True], [False, False, False, True, False, False, False, True, False, False, False, False, False, False, False, True], [False, False, False, False, False, False, False, True, False, False, False, False, False, False, False, True], [False, False, False, False, False, False, False, False, True, True, True, True, True, True, True, True], [False, False, False, False, False, False, False, False, True, True, False, False, True, True, True, True], [False, False, False, False, False, False, False, False, True, False, True, True, True, False, True, True], [False, False, False, False, False, False, False, False, True, False, False, False, True, False, True, True], [False, False, False, False, False, False, False, False, False, True, False, True, False, True, False, True], [False, False, False, False, False, False, False, False, False, True, False, False, False, True, False, True], [False, False, False, False, False, False, False, False, False, False, False, True, False, False, False, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, True, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, True, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, True, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, True, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, True], [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, True]]" by code_simp
lemma exact_signature: "hc_signature = [65535, 53199, 48059, 35723, 21845, 17733, 4369, 257, 62211, 49923, 45827, 33539, 20737, 16641, 4353, 257, 255, 207, 187, 139, 85, 69, 17, 1, 3, 3, 3, 3, 1, 1, 1, 1]"
 unfolding hc_signature_def exact_matrix by simp
lemma exact_counts: "hc_counts = [16, 12, 12, 8, 8, 6, 4, 2, 8, 6, 7, 5, 4, 3, 3, 2, 8, 6, 6, 4, 4, 3, 2, 1, 2, 2, 2, 2, 1, 1, 1, 1]" by code_simp
end
