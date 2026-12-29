theory Covenant_Choice
  imports Sanctuary_Order
begin
definition cc_see_good :: " (nat \<times> nat list) list" where "cc_see_good = [(104,[7200, 2896]),(110,[7200, 2896]),(112,[7200, 2896]),(118,[7200, 2896]),(121,[7200, 2896]),(125,[7200, 2896]),(131,[7200, 2896]),(306,[7200, 2896, 3947]),(602,[7200, 2896, 3947, 977]),(4016,[7200, 2896]),(4122,[7200, 2896]),(4915,[7200, 2896])]"
definition cc_choose :: "nat list" where "cc_choose = [602, 1311]"
definition cc_birth :: "nat list" where "cc_birth = [504, 507, 510, 513, 516, 519, 522, 526, 530, 1111, 1113, 1115, 1117, 1119, 1121, 1123, 1125]"
definition cc_see_evil :: "nat list" where "cc_see_evil = [605, 2808, 4434, 5015]"
fun cc_subseq :: "nat list \<Rightarrow> nat list \<Rightarrow> bool" where
  "cc_subseq [] ys = True"
| "cc_subseq (x#xs) [] = False"
| "cc_subseq (x#xs) (y#ys) = (if x=y then cc_subseq xs ys else cc_subseq (x#xs) ys)"
definition cc_take where "cc_take = map fst (filter (\<lambda>p. cc_subseq [7200,2896,3947] (snd p)) cc_see_good)"
definition cc_preflood where "cc_preflood = filter (\<lambda>x. x<600) cc_birth"
lemma see_good_twelve: "length cc_see_good = 12" by (simp add: cc_see_good_def)
lemma god_sees_good_seven_genesis_one:
 "map fst (filter (\<lambda>p. fst p < 200) cc_see_good) = [104,110,112,118,121,125,131]"
 by (simp add: cc_see_good_def)
lemma see_good_take_exact: "cc_take = [306,602]"
 by (simp add: cc_take_def cc_see_good_def)
lemma choose_only_two: "cc_choose = [602,1311]" by (simp add: cc_choose_def)
lemma choice_and_taking_overlap: "filter (\<lambda>x. x \<in> set cc_choose) cc_take = [602]"
 by (simp add: cc_choose_def see_good_take_exact)
lemma birth_pair_preflood_nine: "cc_preflood = [504,507,510,513,516,519,522,526,530]"
 by (simp add: cc_preflood_def cc_birth_def)
lemma birth_pair_postflood_eight: "filter (\<lambda>x. x \<ge> 600) cc_birth = [1111,1113,1115,1117,1119,1121,1123,1125]"
 by (simp add: cc_birth_def)
lemma see_evil_four: "cc_see_evil = [605,2808,4434,5015]" by (simp add: cc_see_evil_def)
lemma father_does_not_determine_moral_relation:
 fixes father :: "'a \<Rightarrow> 'b" and righteous :: "'a \<Rightarrow> bool"
 assumes "father a = father b" "righteous a" "\<not> righteous b"
 shows "\<not> (\<exists>f. \<forall>x. righteous x = f (father x))" using assms by metis
lemma human_daughters_include_seth_line:
 fixes humanDaughter sethDaughter namedDaughter :: "'a \<Rightarrow> bool"
 assumes "\<And>x. sethDaughter x \<Longrightarrow> humanDaughter x" "\<And>x. humanDaughter x \<Longrightarrow> namedDaughter x"
 shows "\<And>x. sethDaughter x \<Longrightarrow> namedDaughter x" using assms by blast
lemma cain_only_requires_narrowing:
 fixes humanDaughter cainDaughter sethDaughter :: "'a \<Rightarrow> bool"
 assumes "\<exists>a. sethDaughter a" "\<And>x. sethDaughter x \<Longrightarrow> humanDaughter x"
  "\<And>x. sethDaughter x \<Longrightarrow> \<not> cainDaughter x"
 shows "\<not> (\<forall>x. humanDaughter x \<longrightarrow> cainDaughter x)" using assms by blast
lemma kinship_title_not_species:
 fixes human divineKinship nonhuman :: "'a \<Rightarrow> bool"
 assumes "human a" "divineKinship a" "\<And>x. human x \<Longrightarrow> \<not> nonhuman x"
 shows "\<not> (\<forall>x. divineKinship x \<longrightarrow> nonhuman x)" using assms by blast
lemma role_and_household_failures_can_share_covenant:
 fixes covenant :: "'a \<Rightarrow> 'c" and messengerBreak marriageBreak :: "'a \<Rightarrow> bool"
 assumes "covenant p = covenant j" "messengerBreak p" "marriageBreak j"
 shows "\<exists>c. (\<exists>a. covenant a = c \<and> messengerBreak a) \<and> (\<exists>b. covenant b = c \<and> marriageBreak b)"
 using assms by metis
lemma covenant_membership_not_ethnicity:
 fixes foreign faithful :: "'a \<Rightarrow> bool"
 assumes "foreign a" "faithful a"
 shows "\<not> (\<forall>x. foreign x \<longrightarrow> \<not> faithful x)" using assms by blast
lemma relational_holiness_not_automatic_belief:
 fixes sanctified believer :: "'a \<Rightarrow> bool"
 assumes "sanctified a" "\<not> believer a"
 shows "\<not> (\<forall>x. sanctified x \<longrightarrow> believer x)" using assms by blast
lemma counsel_can_link_both_failures:
 fixes counsel idolatry illicitUnion :: "'a \<Rightarrow> bool"
 assumes "\<exists>a. counsel a \<and> idolatry a \<and> illicitUnion a"
 shows "(\<exists>a. counsel a \<and> idolatry a) \<and> (\<exists>a. counsel a \<and> illicitUnion a)"
 using assms by blast
lemma kept_for_judgment_not_species:
 fixes kept human heavenly :: "'a \<Rightarrow> bool"
 assumes "kept a" "human a" "\<And>x. human x \<Longrightarrow> \<not> heavenly x"
 shows "\<not> (\<forall>x. kept x \<longrightarrow> heavenly x)" using assms by blast
lemma common_covenant_failure_not_necessary_identity:
 fixes failure :: "'a \<Rightarrow> bool"
 assumes "failure a" "failure b" "a \<noteq> b"
 shows "failure a \<and> failure b \<and> a \<noteq> b" using assms by blast
end
