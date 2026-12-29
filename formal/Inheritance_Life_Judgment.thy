theory Inheritance_Life_Judgment imports Genesis_Reconciliation
begin

text \<open>Subject stipulated dead before prospective receipt with no earlier complete
personal receipt. Bridges are interpretive conditions; results are entailments
under these conditions, not source interpretation certificates.\<close>

datatype ilj_bridge = ILJB bool bool bool bool
datatype ilj_trial = ILJT bool bool bool bool bool
fun ilj_allowed :: "ilj_bridge \<Rightarrow> ilj_trial \<Rightarrow> bool" where
  "ilj_allowed (ILJB d f e r) (ILJT p a q c i) =
    ((\<not> (d \<and> f) \<or> p) \<and> (\<not> e \<or> \<not> p \<or> a) \<and> (\<not> r \<or> \<not> a \<or> q))"
fun ilj_raised :: "ilj_trial \<Rightarrow> bool" where "ilj_raised (ILJT p a q c i) = q"
fun ilj_collective :: "ilj_trial \<Rightarrow> bool" where "ilj_collective (ILJT p a q c i) = c"
fun ilj_personal :: "ilj_trial \<Rightarrow> bool" where "ilj_personal (ILJT p a q c i) = p"
definition ilj_bits :: "bool list" where "ilj_bits = [False, True]"
definition ilj_bridges :: "ilj_bridge list" where
  "ilj_bridges = concat (map (\<lambda>d. concat (map (\<lambda>f. concat (map (\<lambda>e. map (ILJB d f e) ilj_bits) ilj_bits)) ilj_bits)) ilj_bits)"
definition ilj_trials :: "ilj_trial list" where
  "ilj_trials = concat (map (\<lambda>p. concat (map (\<lambda>a. concat (map (\<lambda>q. concat (map (\<lambda>c. map (ILJT p a q c) ilj_bits) ilj_bits)) ilj_bits)) ilj_bits)) ilj_bits)"
definition ilj_viable :: "ilj_bridge \<Rightarrow> ilj_trial list" where
  "ilj_viable b = filter (ilj_allowed b) ilj_trials"
definition ilj_forces :: "ilj_bridge \<Rightarrow> bool" where
  "ilj_forces b = (ilj_viable b \<noteq> [] \<and> list_all ilj_raised (ilj_viable b))"
fun ilj_predicted :: "ilj_bridge \<Rightarrow> bool" where
  "ilj_predicted (ILJB d f e r) = (d \<and> f \<and> e \<and> r)"

lemma exact_bridge_count: "length ilj_bridges = 16" by (simp add: ilj_bridges_def ilj_bits_def)
lemma exact_trial_count: "length ilj_trials = 32" by (simp add: ilj_trials_def ilj_bits_def)
lemma all_bridge_sets_consistent: "list_all (\<lambda>b. ilj_viable b \<noteq> []) ilj_bridges"
  by (simp add: ilj_viable_def ilj_bridges_def ilj_trials_def ilj_bits_def)
lemma exact_minimal_dependency: "list_all (\<lambda>b. ilj_forces b = ilj_predicted b) ilj_bridges"
  by (simp add: ilj_forces_def ilj_viable_def ilj_bridges_def ilj_trials_def ilj_bits_def)
lemma no_personal_due_countermodel:
  "ilj_allowed (ILJB False True True True) (ILJT False False False True False)" by simp
lemma no_future_fulfillment_countermodel:
  "ilj_allowed (ILJB True False True True) (ILJT False False False True False)" by simp
lemma nonembodied_receipt_countermodel:
  "ilj_allowed (ILJB True True False True) (ILJT True False False True True)" by simp
lemma no_revival_bridge_countermodel:
  "ilj_allowed (ILJB True True True False) (ILJT True True False True False)" by simp
lemma collective_receipt_not_personal:
  "\<exists>t. ilj_collective t \<and> \<not> ilj_personal t \<and> ilj_allowed (ILJB True False True True) t"
  by (rule exI[of _ "ILJT False False False True False"], simp)
lemma both_interval_models_under_full_bridges:
  "ilj_allowed (ILJB True True True True) (ILJT True True True True False) \<and>
   ilj_allowed (ILJB True True True True) (ILJT True True True True True)" by simp
lemma personal_embodied_receipt_after_death_requires_raising:
  assumes fulfillment: "\<And>x. due x \<Longrightarrow> personalReceipt x"
    and embodiment: "\<And>x. personalReceipt x \<Longrightarrow> bodyAlive x"
    and revival: "\<And>x. deadBefore x \<Longrightarrow> bodyAlive x \<Longrightarrow> raised x"
  shows "\<forall>x. due x \<longrightarrow> deadBefore x \<longrightarrow> raised x"
  using fulfillment embodiment revival by blast

datatype ilj_status = ILJS bool bool bool bool
fun ilj_heir :: "ilj_status \<Rightarrow> bool" where "ilj_heir (ILJS h p d i) = h"
fun ilj_present_life :: "ilj_status \<Rightarrow> bool" where "ilj_present_life (ILJS h p d i) = p"
fun ilj_delivery :: "ilj_status \<Rightarrow> bool" where "ilj_delivery (ILJS h p d i) = d"
fun ilj_incorruptible :: "ilj_status \<Rightarrow> bool" where "ilj_incorruptible (ILJS h p d i) = i"
lemma present_heirship_not_completed_delivery:
  "\<exists>s. ilj_heir s \<and> ilj_present_life s \<and> \<not> ilj_delivery s \<and> \<not> ilj_incorruptible s"
  by (rule exI[of _ "ILJS True True False False"], simp)

datatype ilj_body = ILJMortal | ILJDead | ILJIncorruptible
datatype ilj_verdict = ILJLife | ILJAdverse | ILJUnrecorded
datatype ilj_event = ILJE bool bool ilj_body ilj_verdict
fun ilj_event_raised :: "ilj_event \<Rightarrow> bool" where "ilj_event_raised (ILJE r c b v) = r"
fun ilj_event_changed :: "ilj_event \<Rightarrow> bool" where "ilj_event_changed (ILJE r c b v) = c"
fun ilj_event_body :: "ilj_event \<Rightarrow> ilj_body" where "ilj_event_body (ILJE r c b v) = b"
fun ilj_event_verdict :: "ilj_event \<Rightarrow> ilj_verdict" where "ilj_event_verdict (ILJE r c b v) = v"
lemma raising_not_one_verdict:
  "\<exists>a b. ilj_event_raised a \<and> ilj_event_raised b \<and> ilj_event_verdict a = ILJLife \<and> ilj_event_verdict b = ILJAdverse"
  by (rule exI[of _ "ILJE True True ILJIncorruptible ILJLife"], rule exI[of _ "ILJE True False ILJMortal ILJAdverse"], simp)
lemma living_change_without_raising:
  "\<exists>e. \<not> ilj_event_raised e \<and> ilj_event_changed e \<and> ilj_event_body e = ILJIncorruptible"
  by (rule exI[of _ "ILJE False True ILJIncorruptible ILJLife"], simp)
lemma same_event_mortal_raising_incompatible:
  assumes "initial = pauline" "ilj_event_body pauline = ILJIncorruptible" "ilj_event_body initial = ILJMortal"
  shows False using assms by simp
lemma distinct_event_staged_candidate:
  "\<exists>initial completion. initial \<noteq> completion \<and> ilj_event_raised initial \<and>
    ilj_event_raised completion \<and> ilj_event_body initial = ILJMortal \<and> ilj_event_body completion = ILJIncorruptible"
  by (rule exI[of _ "ILJE True False ILJMortal ILJUnrecorded"], rule exI[of _ "ILJE True True ILJIncorruptible ILJLife"], simp)

lemma universal_tomb_domain_requires_coverage:
  assumes "\<And>p. inTombs p \<Longrightarrow> raised p" "\<And>p. dead p \<Longrightarrow> inTombs p"
  shows "\<forall>p. dead p \<longrightarrow> raised p" using assms by blast
lemma restricted_domain_countermodel:
  "\<exists>(dead :: bool \<Rightarrow> bool) inTombs raised.
    (\<forall>p. inTombs p \<longrightarrow> raised p) \<and> (\<exists>p. dead p \<and> \<not> raised p)"
  by (rule exI[of _ "\<lambda>p. True"], rule exI[of _ "\<lambda>p. p"], rule exI[of _ "\<lambda>p. p"], auto)

datatype ilj_punishment = ILJP bool bool
fun ilj_outcome :: "ilj_punishment \<Rightarrow> bool" where "ilj_outcome (ILJP b p) = b"
fun ilj_process :: "ilj_punishment \<Rightarrow> bool" where "ilj_process (ILJP b p) = p"
lemma duration_of_outcome_not_process:
  "\<exists>a b. ilj_outcome a \<and> ilj_outcome b \<and> ilj_process a \<noteq> ilj_process b"
  by (rule exI[of _ "ILJP True False"], rule exI[of _ "ILJP True True"], simp)
lemma named_subject_ascription_not_universal:
  "\<exists>t :: bool \<Rightarrow> bool. t True \<and> \<not> t False"
  by (rule exI[of _ "\<lambda>p. p"], simp)
lemma ordered_events_distinct:
  fixes christ coming consummation :: nat
  assumes "christ < coming" "coming < consummation"
  shows "christ \<noteq> coming \<and> coming \<noteq> consummation \<and> christ < consummation"
  using assms by auto

end
