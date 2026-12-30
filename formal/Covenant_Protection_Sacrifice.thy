theory Covenant_Protection_Sacrifice imports Main begin
record protection =
  integrity :: bool
  prevented :: bool
  completedHarm :: bool
  restoreRequired :: bool
definition abimelechTrial :: protection where
  "abimelechTrial = \<lparr>integrity=True, prevented=True, completedHarm=False, restoreRequired=True\<rparr>"
lemma integrity_and_restoration_compatible:
  "integrity abimelechTrial \<and> restoreRequired abimelechTrial"
  by (simp add: abimelechTrial_def)
lemma prevention_and_noncompletion_compatible:
  "prevented abimelechTrial \<and> \<not> completedHarm abimelechTrial"
  by (simp add: abimelechTrial_def)
lemma accurate_fragment_not_full_disclosure:
  "\<not> (\<forall> kinshipTrue marriageDisclosed :: bool. kinshipTrue \<longrightarrow> marriageDisclosed)"
  by auto
lemma prophet_role_not_act_approval:
  "\<not> (\<forall> office actApproved :: bool. office \<longrightarrow> actApproved)"
  by auto
lemma restoration_and_life_condition:
  fixes restored lives :: bool
  assumes "restored \<longrightarrow> lives" and "restored"
  shows "lives" using assms by simp
record son_facts =
  descent :: bool
  namedInheritance :: bool
  promisedNation :: bool
  divinePresence :: bool
definition isaac :: son_facts where
  "isaac = \<lparr>descent=True, namedInheritance=True, promisedNation=True, divinePresence=True\<rparr>"
definition ishmael :: son_facts where
  "ishmael = \<lparr>descent=True, namedInheritance=False, promisedNation=True, divinePresence=True\<rparr>"
lemma both_descent_distinct_inheritance:
  "descent isaac \<and> descent ishmael \<and> namedInheritance isaac \<and> \<not> namedInheritance ishmael"
  by (simp add: isaac_def ishmael_def)
lemma separate_promise_and_presence_compatible:
  "promisedNation ishmael \<and> divinePresence ishmael \<and> \<not> namedInheritance ishmael"
  by (simp add: ishmael_def)
lemma witnessed_action_not_determined_motive:
  "\<not> (\<forall> actionSeen motiveKnown :: bool. actionSeen \<longrightarrow> motiveKnown)"
  by auto
lemma newly_seen_not_necessarily_newly_created:
  "\<not> (\<forall> nowSeen newlyCreated :: bool. nowSeen \<longrightarrow> newlyCreated)"
  by auto
record treaty_facts =
  oath :: bool
  witnessWell :: bool
  transfersLand :: bool
definition treatyTrial :: treaty_facts where
  "treatyTrial = \<lparr>oath=True, witnessWell=True, transfersLand=False\<rparr>"
lemma limited_witness_not_land_transfer:
  "oath treatyTrial \<and> witnessWell treatyTrial \<and> \<not> transfersLand treatyTrial"
  by (simp add: treatyTrial_def)
lemma test_not_necessitates_evil_solicitation:
  "\<not> (\<forall> tested solicitsEvil :: bool. tested \<longrightarrow> solicitsEvil)"
  by auto
lemma unique_role_not_only_descendant:
  "namedInheritance isaac \<and> descent ishmael"
  by (simp add: isaac_def ishmael_def)
lemma projected_return_not_known_mechanism:
  "\<not> (\<forall> returnExpected mechanismKnown :: bool. returnExpected \<longrightarrow> mechanismKnown)"
  by auto
record offering_facts =
  prepared :: bool
  prohibited :: bool
  sonKilled :: bool
  ramOffered :: bool
  substitution :: bool
definition offeringTrial :: offering_facts where
  "offeringTrial = \<lparr>prepared=True, prohibited=True, sonKilled=False, ramOffered=True, substitution=True\<rparr>"
lemma preparation_not_completion:
  "prepared offeringTrial \<and> \<not> sonKilled offeringTrial"
  by (simp add: offeringTrial_def)
lemma prohibition_and_substitute_compatible:
  "prohibited offeringTrial \<and> ramOffered offeringTrial \<and> substitution offeringTrial \<and> \<not> sonKilled offeringTrial"
  by (simp add: offeringTrial_def)
lemma local_substitution_not_general_mechanism:
  "\<not> (\<forall> localSub generalAtonement :: bool. localSub \<longrightarrow> generalAtonement)"
  by auto
lemma demonstrated_action_not_global_ignorance:
  "\<not> (\<forall> demonstrated globalIgnorance :: bool. demonstrated \<longrightarrow> globalIgnorance)"
  by auto
lemma omission_not_absence:
  "\<not> (\<forall> omitted absent :: bool. omitted \<longrightarrow> absent)"
  by auto
lemma prior_promise_later_obedience_compatible:
  "\<exists> priorPromise laterObedience :: bool. priorPromise \<and> laterObedience"
  by auto
end
