theory Judgment_Closure
imports Heavenly_Continuity Sanctuary_Order
begin
(* Generated from the pinned full epistle ledger. *)
definition angelRows :: "nat list" where "angelRows = [10106,20204,20211]"
definition archangelRows :: "nat list" where "archangelRows = [10109]"
definition keepRows :: "nat list" where "keepRows = [10101,10106,10106,10113,10121,20204,20209,20217,20307]"
definition guardRows :: "nat list" where "guardRows = [10124,20205,20317]"
definition escapeRows :: "nat list" where "escapeRows = [20104,20218,20220]"
definition gloomRows :: "nat list" where "gloomRows = [10106,10113,20204,20217]"
definition dwellingRows :: "nat list" where "dwellingRows = [10106]"
definition tartarusRows :: "nat list" where "tartarusRows = [20204]"
definition satanRows :: "nat list" where "satanRows = []"
definition devilRows :: "nat list" where "devilRows = [10109]"
definition dominionRows :: "nat list" where "dominionRows = [10108,20210]"
definition masterRows :: "nat list" where "masterRows = [10104,20201]"
definition spareRows :: "nat list" where "spareRows = [20204,20205]"
definition sinRows :: "nat list" where "sinRows = [20204]"
definition judgmentRows :: "nat list" where "judgmentRows = [10106,10109,10115,20204,20209,20211,20307]"
definition corruptionRows :: "nat list" where "corruptionRows = [20104,20212,20212,20219]"
definition hand_overRows :: "nat list" where "hand_overRows = [10103,20204,20221]"
definition revileRows :: "nat list" where "revileRows = [10108,10110,20202,20210,20212]"
definition revilingNounRows :: "nat list" where "revilingNounRows = [10109]"
definition revilingAdjRows :: "nat list" where "revilingAdjRows = [20211]"
definition ifTokenRows :: "nat list" where "ifTokenRows = [20204,20220]"
definition heavenRows :: "nat list" where "heavenRows = [20118,20305,20307,20310,20312,20313]"
definition enochRows :: "nat list" where "enochRows = [10114]"
definition michaelRows :: "nat list" where "michaelRows = [10109]"
definition korahRows :: "nat list" where "korahRows = [10111]"
definition balaamRows :: "nat list" where "balaamRows = [10111,20215]"
definition noahRows :: "nat list" where "noahRows = [20205]"
definition sodomRows :: "nat list" where "sodomRows = [10107,20206]"
definition cainRows :: "nat list" where "cainRows = [10111]"
lemma angel_local_exact: "angelRows = [10106,20204,20211]" by (simp add: angelRows_def)
lemma archangel_and_devil_local: "archangelRows = devilRows \<and> devilRows = [10109]" by (simp add: archangelRows_def devilRows_def)
lemma no_satan_lexeme: "satanRows = []" by (simp add: satanRows_def)
lemma keep_local_exact: "keepRows = [10101,10106,10106,10113,10121,20204,20209,20217,20307]" by (simp add: keepRows_def)
lemma guard_local_exact: "guardRows = [10124,20205,20317]" by (simp add: guardRows_def)
lemma escape_local_exact: "escapeRows = [20104,20218,20220]" by (simp add: escapeRows_def)
lemma gloom_local_exact: "gloomRows = [10106,10113,20204,20217]" by (simp add: gloomRows_def)
lemma dwelling_and_tartarus_local: "dwellingRows = [10106] \<and> tartarusRows = [20204]" by (simp add: dwellingRows_def tartarusRows_def)
lemma power_master_parallel: "dominionRows = [10108,20210] \<and> masterRows = [10104,20201]" by (simp add: dominionRows_def masterRows_def)
lemma not_spared_pair: "spareRows = [20204,20205] \<and> sinRows = [20204]" by (simp add: spareRows_def sinRows_def)
lemma judgment_local_exact: "judgmentRows = [10106,10109,10115,20204,20209,20211,20307]" by (simp add: judgmentRows_def)
lemma corruption_local_exact: "corruptionRows = [20104,20212,20212,20219]" by (simp add: corruptionRows_def)
lemma handed_over_faith_command_judgment: "hand_overRows = [10103,20204,20221]" by (simp add: hand_overRows_def)
lemma reviling_local_exact: "revileRows = [10108,10110,20202,20210,20212] \<and> revilingNounRows = [10109] \<and> revilingAdjRows = [20211]" by (simp add: revileRows_def revilingNounRows_def revilingAdjRows_def)
lemma condition_scope_local: "ifTokenRows = [20204,20220]" by (simp add: ifTokenRows_def)
lemma heaven_local_exact: "heavenRows = [20118,20305,20307,20310,20312,20313]" by (simp add: heavenRows_def)
lemma named_examples_local: "enochRows = [10114] \<and> michaelRows = [10109] \<and> korahRows = [10111] \<and> balaamRows = [10111,20215] \<and> noahRows = [20205] \<and> sodomRows = [10107,20206] \<and> cainRows = [10111]" by (simp add: enochRows_def michaelRows_def korahRows_def balaamRows_def noahRows_def sodomRows_def cainRows_def)
lemma judgment_gloom_parallel: "list_all (\<lambda>v. v \<in> set keepRows \<and> v \<in> set gloomRows \<and> v \<in> set judgmentRows) [10106,20204]" by (simp add: keepRows_def gloomRows_def judgmentRows_def)
lemma human_gloom_parallel: "list_all (\<lambda>v. v \<in> set keepRows \<and> v \<in> set gloomRows) [10113,20217]" by (simp add: keepRows_def gloomRows_def)
lemma divine_nature_escape_and_relapse_parallel: "list_all (\<lambda>v. v \<in> set escapeRows) [20104,20220]" by (simp add: escapeRows_def)
lemma no_heaven_term_in_judged_messenger_verses: "list_all (\<lambda>v. v \<notin> set heavenRows) [10106,20204]" by (simp add: heavenRows_def)
lemma devil_not_named_in_judged_messenger_verses: "list_all (\<lambda>v. v \<notin> set devilRows) [10106,20204]" by (simp add: devilRows_def)
lemma no_explicit_korah_name_in_judgment_passages: "list_all (\<lambda>v. v \<notin> set korahRows) [10106,20204]" by (simp add: korahRows_def)
lemma conditional_past_cases_apply:
 fixes watchers flood sodom conclusion :: bool
 assumes "watchers \<and> flood \<and> sodom \<longrightarrow> conclusion" "watchers" "flood" "sodom"
 shows "conclusion" using assms by blast
lemma disputed_illustration_not_required:
 fixes watchers flood sodom conclusion :: bool
 assumes "flood \<and> sodom \<longrightarrow> conclusion" "flood" "sodom"
 shows "conclusion \<and> (watchers \<longrightarrow> conclusion)" using assms by blast
lemma conclusion_does_not_affirm_antecedent: "\<not> ((False \<longrightarrow> True) \<longrightarrow> True \<longrightarrow> False)" by simp
lemma quotation_not_whole_document:
 fixes endorsed :: "'a \<Rightarrow> bool"
 assumes "endorsed quoted" "\<not> endorsed unquoted"
 shows "\<not> (\<forall>x. endorsed x)" using assms by blast
lemma actual_false_accusation_excludes_claim:
 fixes watcherClaim accusationContent :: bool
 assumes "watcherClaim = accusationContent" "\<not> accusationContent"
 shows "\<not> watcherClaim" using assms by blast
lemma truthful_report_and_no_reviling_compatible:
 "\<exists>truthfulReport reviling::bool. truthfulReport \<and> \<not> reviling" by auto
lemma relapse_excludes_prior_irreversible_state:
 fixes escaped complete relapse :: "'a \<Rightarrow> nat \<Rightarrow> bool"
 assumes "escaped a t" "t \<le> u" "relapse a u"
   "\<And>x v w. complete x v \<Longrightarrow> v \<le> w \<Longrightarrow> \<not> relapse x w"
 shows "escaped a t \<and> \<not> complete a t" using assms by blast
lemma judgment_formula_not_heavenly_only:
 fixes formula heavenly :: "'a \<Rightarrow> bool"
 assumes "formula teacher" "\<not> heavenly teacher"
 shows "\<not> (\<forall>x. formula x \<longrightarrow> heavenly x)" using assms by blast
lemma confined_group_cannot_be_unrestricted:
 fixes confined unrestricted :: "'a \<Rightarrow> bool"
 assumes "\<And>x. confined x \<Longrightarrow> \<not> unrestricted x"
 shows "\<not> (\<exists>x. confined x \<and> unrestricted x)" using assms by blast
lemma christadelphian_historical_exclusion:
 fixes historic heavenly sinned :: bool
 assumes "historic \<longrightarrow> sinned" "heavenly \<longrightarrow> \<not> sinned"
 shows "\<not> (historic \<and> heavenly)" using assms by blast
lemma historical_human_route:
 fixes historic heavenly human sinned :: bool
 assumes "historic" "historic \<longrightarrow> sinned" "heavenly \<longrightarrow> \<not> sinned"
   "historic \<longrightarrow> human \<or> heavenly"
 shows "human" using assms by blast
lemma rhetorical_route_for_heavenly_imagery:
 fixes historic heavenly sinned :: bool
 assumes "heavenly" "historic \<longrightarrow> sinned" "heavenly \<longrightarrow> \<not> sinned"
 shows "\<not> historic" using assms by blast
lemma human_route_not_specific_identity:
 "\<exists>human korah::bool. human \<and> \<not> korah" by auto
lemma integrated_original_heavenly_route:
 fixes original human :: "'a \<Rightarrow> bool" and complete sin marries :: "'a \<Rightarrow> nat \<Rightarrow> bool"
   and historic :: bool
 assumes created: "\<And>a. original a \<Longrightarrow> complete a 0"
   and forward: "\<And>a s t. s \<le> t \<Longrightarrow> complete a s \<Longrightarrow> complete a t"
   and noSin: "\<And>a t. complete a t \<Longrightarrow> \<not> sin a t"
   and noMarriage: "\<And>a t. complete a t \<Longrightarrow> \<not> marries a t"
   and report: "historic \<longrightarrow> sin a t"
   and partition: "historic \<longrightarrow> human a \<or> original a"
 shows "(historic \<longrightarrow> human a) \<and> (original a \<longrightarrow> \<not> historic) \<and> (original a \<longrightarrow> \<not> marries a t)"
proof -
 have hist: "\<And>x n. original x \<Longrightarrow> complete x n"
   by (rule Heavenly_Continuity.from_creation_and_permanence[where original=original and complete=complete]) (auto intro: created forward)
 have excluded: "\<And>x n. original x \<Longrightarrow> \<not> sin x n \<and> \<not> marries x n"
   by (rule Heavenly_Continuity.historical_completion_excludes_both_actions[where original=original and complete=complete and sin=sin and marries=marries]) (blast intro: hist dest: noSin noMarriage)+
 show ?thesis using excluded report partition by blast
qed
lemma integrated_priest_control:
 fixes priest messenger depart sin complete :: "'a \<Rightarrow> bool"
 assumes office: "\<And>a. priest a \<Longrightarrow> messenger a"
   and failure: "\<exists>a. priest a \<and> depart a"
   and culpable: "\<And>a. depart a \<Longrightarrow> sin a"
   and noSin: "\<And>a. complete a \<Longrightarrow> \<not> sin a"
 shows "(\<exists>a. messenger a \<and> sin a) \<and> \<not> (\<forall>a. messenger a \<longrightarrow> complete a)"
proof -
 have witness: "\<exists>a. messenger a \<and> sin a"
   by (rule Sanctuary_Order.culpable_priest_messenger[where priest=priest and messenger=messenger and depart=depart and sin=sin]) (auto intro: office culpable simp: failure)
 have exclusion: "\<not> (\<forall>a. messenger a \<longrightarrow> complete a)"
   by (rule Sanctuary_Order.messenger_title_not_universal_completion[where messenger=messenger and complete=complete and sin=sin]) (blast intro: witness dest: noSin)+
 show ?thesis using witness exclusion by blast
qed
end
