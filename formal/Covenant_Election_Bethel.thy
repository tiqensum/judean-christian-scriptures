theory Covenant_Election_Bethel imports Main begin
lemma pre_sinai_obedience_not_sinai_identity: "\<not> (\<forall> obedience laterLawIdentity :: bool. obedience \<longrightarrow> laterLawIdentity)" by auto
lemma particular_prosperity_not_universal_rule: "\<not> (\<forall> particularProsperity universalProsperity :: bool. particularProsperity \<longrightarrow> universalProsperity)" by auto
lemma fear_not_actual_attack: "\<not> (\<forall> fear actualAttack :: bool. fear \<longrightarrow> actualAttack)" by auto
lemma potential_guilt_not_completed_act: "\<not> (\<forall> potentialGuilt completedAct :: bool. potentialGuilt \<longrightarrow> completedAct)" by auto
lemma recognized_presence_not_prior_fairness: "\<not> (\<forall> recognizedPresence priorFairness :: bool. recognizedPresence \<longrightarrow> priorFairness)" by auto
lemma election_not_every_act_approved: "\<not> (\<forall> election everyActApproved :: bool. election \<longrightarrow> everyActApproved)" by auto
lemma birthright_not_paternal_blessing: "\<not> (\<forall> birthright paternalBlessing :: bool. birthright \<longrightarrow> paternalBlessing)" by auto
lemma deceptive_claim_not_actual_identity: "\<not> (\<forall> identityClaim actualIdentity :: bool. identityClaim \<longrightarrow> actualIdentity)" by auto
lemma invoked_divine_name_not_divine_authorization: "\<not> (\<forall> divineNameInvocation divineAuthorization :: bool. divineNameInvocation \<longrightarrow> divineAuthorization)" by auto
lemma matching_touch_not_identity: "\<not> (\<forall> matchingTouch actualIdentity :: bool. matchingTouch \<longrightarrow> actualIdentity)" by auto
lemma grief_not_final_verdict: "\<not> (\<forall> grief finalVerdict :: bool. grief \<longrightarrow> finalVerdict)" by auto
lemma intended_harm_not_completed_harm: "\<not> (\<forall> intendedHarm completedHarm :: bool. intendedHarm \<longrightarrow> completedHarm)" by auto
lemma reported_intent_not_confirmed_outcome: "\<not> (\<forall> reportedIntent confirmedOutcome :: bool. reportedIntent \<longrightarrow> confirmedOutcome)" by auto
lemma vow_not_universal_law: "\<not> (\<forall> personalVow universalLaw :: bool. personalVow \<longrightarrow> universalLaw)" by auto
lemma dream_image_not_physical_structure: "\<not> (\<forall> dreamImage physicalStructure :: bool. dreamImage \<longrightarrow> physicalStructure)" by auto
lemma presence_here_not_exclusive_location: "\<not> (\<forall> presenceHere exclusiveLocation :: bool. presenceHere \<longrightarrow> exclusiveLocation)" by auto
lemma fulfillment_until_not_subsequent_abandonment: "\<not> (\<forall> untilFulfillment laterAbandonment :: bool. untilFulfillment \<longrightarrow> laterAbandonment)" by auto
lemma shared_imagery_not_numerical_identity: "\<not> (\<forall> sharedImagery numericalIdentity :: bool. sharedImagery \<longrightarrow> numericalIdentity)" by auto
datatype ceb_recipient = CEB_Esau | CEB_Jacob
record ceb_blessing_event =
  cebIntended :: ceb_recipient
  cebActual :: ceb_recipient
  cebInformed :: bool
  cebAbrahamic :: bool
definition cebMistaken :: ceb_blessing_event where
  "cebMistaken = \<lparr>cebIntended=CEB_Esau,cebActual=CEB_Jacob,cebInformed=False,cebAbrahamic=False\<rparr>"
definition cebKnowing :: ceb_blessing_event where
  "cebKnowing = \<lparr>cebIntended=CEB_Jacob,cebActual=CEB_Jacob,cebInformed=True,cebAbrahamic=True\<rparr>"
lemma intended_recipient_distinct_from_actual:
  "cebIntended cebMistaken \<noteq> cebActual cebMistaken" by (simp add: cebMistaken_def)
lemma knowing_covenant_blessing_distinct:
  "cebInformed cebKnowing \<and> cebAbrahamic cebKnowing \<and> \<not> cebInformed cebMistaken \<and> \<not> cebAbrahamic cebMistaken"
  by (simp add: cebMistaken_def cebKnowing_def)
lemma recipient_same_not_event_same:
  "cebActual cebMistaken = cebActual cebKnowing \<and> cebMistaken \<noteq> cebKnowing"
  by (simp add: cebMistaken_def cebKnowing_def)
lemma service_and_later_release_compatible:
  "\<exists> before after :: bool. before \<and> \<not> after" by auto
lemma vow_does_not_reverse_promise_order:
  fixes promiseTime vowTime :: nat
  assumes "promiseTime < vowTime"
  shows "\<not> vowTime \<le> promiseTime" using assms by simp
end
