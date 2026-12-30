theory Visitation_Justice_Judgment imports Main begin

datatype agent = Source | Envoy
definition commissioned :: "agent \<Rightarrow> agent \<Rightarrow> bool" where
  "commissioned a b \<longleftrightarrow> a = Source \<and> b = Envoy"
definition executes :: "agent \<Rightarrow> bool" where "executes a \<longleftrightarrow> a = Envoy"
definition attributed :: "agent \<Rightarrow> bool" where "attributed a \<longleftrightarrow> a = Source"
lemma commissioned_execution_distinct_attribution:
  "commissioned Source Envoy \<and> executes Envoy \<and> attributed Source \<and> Source \<noteq> Envoy"
  by (simp add: commissioned_def executes_def attributed_def)

definition roleObserved :: "bool \<Rightarrow> bool" where "roleObserved n \<longleftrightarrow> True"
lemma appearance_role_not_nature: "roleObserved True \<and> roleObserved False"
  by (simp add: roleObserved_def)
definition nameRepeated :: "bool \<Rightarrow> bool" where "nameRepeated same \<longleftrightarrow> True"
lemma repeated_designation_underdetermined: "nameRepeated True \<and> nameRepeated False"
  by (simp add: nameRepeated_def)

record election_trial =
  known :: bool
  purposeJustice :: bool
  performance :: bool
  accountable :: bool
definition electionTrial :: election_trial where
  "electionTrial = \<lparr>known = True, purposeJustice = True, performance = False, accountable = True\<rparr>"
lemma election_purpose_not_performance:
  "known electionTrial \<and> purposeJustice electionTrial \<and> \<not> performance electionTrial"
  by (simp add: electionTrial_def)
lemma known_and_accountable_compatible: "known electionTrial \<and> accountable electionTrial"
  by (simp add: electionTrial_def)
lemma outcry_not_confirmation: "\<not> (\<forall> reported confirmed :: bool. reported \<longrightarrow> confirmed)"
  by auto

lemma ten_pledge_excludes_destruction_if_found:
  "(found \<longrightarrow> \<not> destroyed) \<Longrightarrow> found \<Longrightarrow> destroyed \<Longrightarrow> False"
  by auto
lemma ten_pledge_not_converse:
  "\<not> (\<forall> found destroyed :: bool. (found \<longrightarrow> \<not> destroyed) \<longrightarrow> \<not> found \<longrightarrow> destroyed)"
  by auto

record judgment_outcome =
  cityDestroyed :: bool
  personRescued :: bool
  compassion :: bool
  hesitated :: bool
definition lotOutcome :: judgment_outcome where
  "lotOutcome = \<lparr>cityDestroyed = True, personRescued = True, compassion = True, hesitated = True\<rparr>"
lemma city_judgment_personal_rescue_compatible: "cityDestroyed lotOutcome \<and> personRescued lotOutcome"
  by (simp add: lotOutcome_def)
lemma compassion_despite_hesitation: "compassion lotOutcome \<and> hesitated lotOutcome \<and> personRescued lotOutcome"
  by (simp add: lotOutcome_def)

record timing_trial =
  arrived :: bool
  executionPermitted :: bool
  capacity :: bool
definition preArrival :: timing_trial where
  "preArrival = \<lparr>arrived = False, executionPermitted = False, capacity = True\<rparr>"
lemma local_delay_not_intrinsic_incapacity:
  "\<not> arrived preArrival \<and> \<not> executionPermitted preArrival \<and> capacity preArrival"
  by (simp add: preArrival_def)

record moral_trial =
  righteousDesignation :: bool
  everyActApproved :: bool
definition lotTrial :: moral_trial where
  "lotTrial = \<lparr>righteousDesignation = True, everyActApproved = False\<rparr>"
lemma righteous_label_not_blanket_approval: "righteousDesignation lotTrial \<and> \<not> everyActApproved lotTrial"
  by (simp add: lotTrial_def)

record city_wrongdoing =
  pride :: bool
  neglect :: bool
  coercion :: bool
  sexualWrong :: bool
definition multidimensionalWrong :: city_wrongdoing where
  "multidimensionalWrong = \<lparr>pride = True, neglect = True, coercion = True, sexualWrong = True\<rparr>"
lemma multiple_wrongdoing_dimensions_compatible:
  "pride multidimensionalWrong \<and> neglect multidimensionalWrong \<and> coercion multidimensionalWrong \<and> sexualWrong multidimensionalWrong"
  by (simp add: multidimensionalWrong_def)

lemma reported_assertion_not_confirmed: "\<not> (\<forall> reported trueInWorld :: bool. reported \<longrightarrow> trueInWorld)"
  by auto

record lineage_trial =
  descent :: bool
  personalGuilt :: bool
definition descendantTrial :: lineage_trial where
  "descendantTrial = \<lparr>descent = True, personalGuilt = False\<rparr>"
lemma ancestry_not_inherited_verdict: "descent descendantTrial \<and> \<not> personalGuilt descendantTrial"
  by (simp add: descendantTrial_def)

record promise_trial =
  earlierQuestion :: bool
  laterFulfilled :: bool
definition sarahTrial :: promise_trial where
  "sarahTrial = \<lparr>earlierQuestion = True, laterFulfilled = True\<rparr>"
lemma question_and_fulfillment_compatible: "earlierQuestion sarahTrial \<and> laterFulfilled sarahTrial"
  by (simp add: sarahTrial_def)

end
