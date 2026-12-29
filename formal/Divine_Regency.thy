theory Divine_Regency
  imports Covenant_Choice
begin
definition genElohimHist :: "nat list" where "genElohimHist = [164, 23, 3]"
definition exoElohimHist :: "nat list" where "exoElohimHist = [92, 15, 1, 1, 2]"
definition imageRows :: "(nat \<times> nat) list" where "imageRows = [(10126, 1), (10127, 2), (10503, 1), (10906, 1)]"
definition likenessVerses :: "nat list" where "likenessVerses = [10126, 10501, 10503]"
definition radahVerses :: "nat list" where "radahVerses = [10126, 10128]"
definition mashalVerses :: "nat list" where "mashalVerses = [10118, 10316, 10407, 12402, 13708, 14508, 14526]"
definition kabashVerses :: "nat list" where "kabashVerses = [10128]"
definition beForElohim :: "nat list" where "beForElohim = [11707, 11708, 20416, 20607, 22945]"
definition giveElohim :: "nat list" where "giveElohim = [12804, 13018, 13107, 20701]"
definition giveDirectSecondPerson :: "nat list" where "giveDirectSecondPerson = [20701]"
definition psalmQuote :: "nat list" where "psalmQuote = [1, 2, 3, 4, 5, 6, 7, 8]"
definition johnQuote :: "nat list" where "johnQuote = [1, 2, 3, 4]"
fun dr_hist_total :: "nat => nat list => nat" where
 "dr_hist_total n [] = 0"
| "dr_hist_total n (x#xs) = n*x + dr_hist_total (n+1) xs"
lemma genesis_elohim_tokens: "dr_hist_total 1 genElohimHist = 219" by (simp add: genElohimHist_def)
lemma genesis_elohim_verses: "sum_list genElohimHist = 190" by (simp add: genElohimHist_def)
lemma exodus_elohim_tokens: "dr_hist_total 1 exoElohimHist = 139" by (simp add: exoElohimHist_def)
lemma exodus_elohim_verses: "sum_list exoElohimHist = 111" by (simp add: exoElohimHist_def)
lemma genesis_image_exact: "imageRows = [(10126,1),(10127,2),(10503,1),(10906,1)]" by (simp add: imageRows_def)
lemma image_after_flood:
 "map fst (filter (\<lambda>p. fst p \<ge> 10900) imageRows) = [10906]" by (simp add: imageRows_def)
lemma likeness_exact: "likenessVerses = [10126,10501,10503]" by (simp add: likenessVerses_def)
lemma radah_exact: "radahVerses = [10126,10128]" by (simp add: radahVerses_def)
lemma mashal_exact: "mashalVerses = [10118,10316,10407,12402,13708,14508,14526]" by (simp add: mashalVerses_def)
lemma kabash_exact: "kabashVerses = [10128]" by (simp add: kabashVerses_def)
lemma covenant_relation_five: "beForElohim = [11707,11708,20416,20607,22945]" by (simp add: beForElohim_def)
lemma divine_title_give_four: "giveElohim = [12804,13018,13107,20701]" by (simp add: giveElohim_def)
lemma direct_grant_second_person_unique: "giveDirectSecondPerson = [20701]" by (simp add: giveDirectSecondPerson_def)
lemma psalm_john_exact_quote: "take 4 psalmQuote = johnQuote \<and> length psalmQuote = 8 \<and> length johnQuote = 4"
 by (simp add: psalmQuote_def johnQuote_def)

lemma given_title_does_not_identify_source:
 fixes divineTitle :: "'a \<Rightarrow> bool"
 assumes "divineTitle agent" "agent \<noteq> source"
 shows "\<not> (\<forall>a. divineTitle a \<longrightarrow> a = source)" using assms by blast
lemma appointed_elohim_can_die_and_fail:
 fixes appointedElohim committedFault dies :: "'a \<Rightarrow> bool"
 assumes "appointedElohim a" "committedFault a" "dies a"
 shows "\<exists>x. appointedElohim x \<and> committedFault x \<and> dies x" using assms by blast
lemma royal_sonship_not_impeccability:
 fixes son sin :: "'a \<Rightarrow> bool"
 assumes "son a" "sin a"
 shows "\<not> (\<forall>x. son x \<longrightarrow> \<not> sin x)" using assms by blast
lemma royal_sonship_before_completion:
 fixes son complete sin :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "son a t" "t \<le> u" "sin a u"
  "\<And>x v w. complete x v \<Longrightarrow> v \<le> w \<Longrightarrow> \<not> sin x w"
 shows "son a t \<and> \<not> complete a t" using assms by blast
lemma death_sentence_excludes_prior_perfection:
 fixes complete dies :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "t \<le> u" "dies a u"
  "\<And>x v w. complete x v \<Longrightarrow> v \<le> w \<Longrightarrow> \<not> dies x w"
 shows "\<not> complete a t" using assms by blast
lemma image_need_not_entail_deathlessness:
 fixes image mortal :: "'a \<Rightarrow> bool"
 assumes "image a" "mortal a"
 shows "\<not> (\<forall>x. image x \<longrightarrow> \<not> mortal x)" using assms by blast
lemma delegated_judges_remain_accountable:
 fixes grants judges :: "'a \<Rightarrow> 'a \<Rightarrow> bool"
 assumes "grants source officer" "judges source officer"
 shows "\<exists>a. grants source a \<and> judges source a" using assms by blast
lemma subdelegation_preserves_source_exception:
 fixes christScope saintScope :: "'a \<Rightarrow> bool"
 assumes "\<not> christScope source" "\<And>x. saintScope x \<Longrightarrow> christScope x"
 shows "\<not> saintScope source" using assms by blast
lemma repeated_subdelegation_preserves_source_exception:
 fixes scope :: "nat \<Rightarrow> 'a \<Rightarrow> bool"
 assumes "\<not> scope 0 source" "\<And>n x. scope (Suc n) x \<Longrightarrow> scope n x"
 shows "\<not> scope n source" using assms
 by (induction n) blast+
lemma common_divine_work_allows_distinct_agents:
 fixes servesIn :: "'a \<Rightarrow> 'e \<Rightarrow> bool"
 assumes "servesIn p event" "servesIn m event" "p \<noteq> m"
 shows "\<exists>x y. servesIn x event \<and> servesIn y event \<and> x \<noteq> y" using assms by blast
end
