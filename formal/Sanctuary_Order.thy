theory Sanctuary_Order
  imports Divine_Glory
begin
definition so_heb_exodus :: "nat list" where "so_heb_exodus = [124,6357,1304,5306,5601,3095,3958,7618,306,8658,7718,3471]"
definition so_heb_tyre :: "nat list" where "so_heb_tyre = [124,6357,3095,8658,7718,3471,5601,5306,1304]"
definition so_greek_exodus :: "nat list" where "so_greek_exodus = [1,2,3,4,5,6,7,8,9,10,11,12]"
definition so_greek_tyre_metals :: "nat list" where "so_greek_tyre_metals = [1,2,3,4,5,6,13,14,7,8,9,10,11,12]"
definition so_greek_tyre where "so_greek_tyre = filter (\<lambda>x. x \<noteq> 13 \<and> x \<noteq> 14) so_greek_tyre_metals"
definition so_greek_city :: "nat list" where "so_greek_city = [6,5,15,3,16,1,10,17,2,18,19,9]"
definition so_family :: "nat \<Rightarrow> nat" where "so_family x = (if x = 17 then 11 else x)"
definition so_intersect :: "nat list \<Rightarrow> nat list \<Rightarrow> nat list" where "so_intersect a b = filter (\<lambda>x. List.member b x) a"
definition so_missing :: "nat list \<Rightarrow> nat list \<Rightarrow> nat list" where "so_missing a b = filter (\<lambda>x. \<not> List.member b x) a"
lemma hebrew_tyre_nine: "length so_heb_tyre = 9" by code_simp
lemma hebrew_tyre_all_in_breastpiece: "so_intersect so_heb_tyre so_heb_exodus = so_heb_tyre" by code_simp
lemma hebrew_missing_third_row: "so_missing so_heb_exodus so_heb_tyre = [3958,7618,306]" by code_simp
lemma hebrew_order_not_same: "so_heb_tyre \<noteq> so_heb_exodus" by code_simp
lemma greek_twelve_same_order: "so_greek_tyre = so_greek_exodus" by code_simp
lemma greek_metals_distinct: "so_missing so_greek_tyre_metals so_greek_tyre = [13,14]" by code_simp
lemma city_exact_lexeme_overlap: "so_intersect so_greek_city so_greek_exodus = [6,5,3,1,10,2,9]" by code_simp
lemma city_family_overlap: "so_intersect (map so_family so_greek_city) so_greek_exodus = [6,5,3,1,10,11,2,9]" by code_simp
lemma city_not_same_order: "map so_family so_greek_city \<noteq> so_greek_exodus" by code_simp
definition so_adam :: "nat list" where "so_adam = [5647,8104]"
definition so_guardian :: "nat list" where "so_guardian = [8104]"
definition so_levite :: "nat list" where "so_levite = [8104,5647]"
lemma guard_duty_shared: "so_intersect so_adam so_guardian = [8104]" by code_simp
lemma eden_levite_both_roots: "so_intersect so_adam so_levite = so_adam" by code_simp

lemma culpable_priest_messenger:
 fixes priest messenger depart sin :: "'a \<Rightarrow> bool"
 assumes "\<And>a. priest a \<Longrightarrow> messenger a"
   "\<exists>a. priest a \<and> depart a" "\<And>a. depart a \<Longrightarrow> sin a"
 shows "\<exists>a. messenger a \<and> sin a" using assms by blast
lemma messenger_title_not_universal_completion:
 fixes messenger complete sin :: "'a \<Rightarrow> bool"
 assumes "\<exists>a. messenger a \<and> sin a" "\<And>a. complete a \<Longrightarrow> \<not> sin a"
 shows "\<not> (\<forall>a. messenger a \<longrightarrow> complete a)" using assms by blast
lemma consecrated_office_can_lack_completion:
 fixes holyOffice complete sin :: "'a \<Rightarrow> bool"
 assumes "holyOffice a" "sin a" "\<And>x. complete x \<Longrightarrow> \<not> sin x"
 shows "holyOffice a \<and> \<not> complete a" using assms by blast

datatype so_agent = SOPriest | SOGuardian | SOKing | SOAnotherPriest
definition so_messenger where "so_messenger x \<longleftrightarrow> x = SOPriest \<or> x = SOAnotherPriest \<or> x = SOGuardian"
definition so_fail where "so_fail x \<longleftrightarrow> x = SOPriest \<or> x = SOAnotherPriest"
definition so_complete where "so_complete x \<longleftrightarrow> x = SOGuardian"
lemma human_office_witness:
 "so_messenger SOPriest \<and> so_fail SOPriest \<and> \<not> so_complete SOPriest"
 by (simp add: so_messenger_def so_fail_def so_complete_def)
lemma same_failed_office_pattern_not_identity:
 "so_messenger SOPriest = so_messenger SOAnotherPriest \<and>
 so_fail SOPriest = so_fail SOAnotherPriest \<and> SOPriest \<noteq> SOAnotherPriest"
 by (simp add: so_messenger_def so_fail_def)
lemma faithful_guardian_distinct_from_failed_messenger:
 "so_messenger SOGuardian = so_messenger SOPriest \<and> so_fail SOGuardian \<noteq> so_fail SOPriest"
 by (simp add: so_messenger_def so_fail_def)
record so_scene =
  so_addressed_human :: bool
  so_image :: bool
  so_distinct :: bool
  so_blameless :: bool
  so_later_sin :: bool
definition so_mt where
 "so_mt = \<lparr>so_addressed_human=True,so_image=True,so_distinct=False,so_blameless=True,so_later_sin=True\<rparr>"
definition so_og where
 "so_og = \<lparr>so_addressed_human=True,so_image=False,so_distinct=True,so_blameless=True,so_later_sin=True\<rparr>"
lemma human_king_reading_in_both: "so_addressed_human so_mt \<and> so_addressed_human so_og"
 by (simp add: so_mt_def so_og_def)
lemma editions_not_identical_actor_relation:
 "so_image so_mt \<noteq> so_image so_og \<and> so_distinct so_mt \<noteq> so_distinct so_og"
 by (simp add: so_mt_def so_og_def)
lemma prior_blameless_not_immutable_completion: "so_blameless so_mt \<and> so_later_sin so_mt"
 by (simp add: so_mt_def)
lemma historical_angel_sin_excluded_if_completed:
 fixes heavenly complete sin :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>a t. heavenly a t \<Longrightarrow> complete a t"
   "\<And>a t. complete a t \<Longrightarrow> \<not> sin a t"
 shows "\<And>a t. sin a t \<Longrightarrow> \<not> heavenly a t" using assms by blast
lemma historical_angel_marriage_excluded_if_completed:
 fixes heavenly complete marries :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "\<And>a t. heavenly a t \<Longrightarrow> complete a t"
   "\<And>a t. complete a t \<Longrightarrow> \<not> marries a t"
 shows "\<And>a t. marries a t \<Longrightarrow> \<not> heavenly a t" using assms by blast
end
