theory Noah_Covenant imports Main begin
datatype judgment_kind = Flood | Other
definition floodPledge :: "(judgment_kind \<Rightarrow> bool) \<Rightarrow> bool" where
  "floodPledge occurs \<longleftrightarrow> \<not> occurs Flood"
definition altJudgment :: "judgment_kind \<Rightarrow> bool" where
  "altJudgment j \<longleftrightarrow> j = Other"
lemma later_judgment_consistent: "floodPledge altJudgment \<and> altJudgment Other"
  by (simp add: floodPledge_def altJudgment_def)
lemma repeated_flood_conflicts: "floodPledge occurs \<Longrightarrow> occurs Flood \<Longrightarrow> False"
  by (simp add: floodPledge_def)
lemma no_flood_not_no_judgment: "\<not> (\<forall> occurs :: judgment_kind \<Rightarrow> bool. floodPledge occurs \<longrightarrow> (\<forall> j. \<not> occurs j))"
proof
  assume h: "\<forall> occurs :: judgment_kind \<Rightarrow> bool. floodPledge occurs \<longrightarrow> (\<forall> j. \<not> occurs j)"
  have inst: "floodPledge altJudgment \<longrightarrow> (\<forall> j. \<not> altJudgment j)" using h by (rule spec)
  have none: "\<forall> j. \<not> altJudgment j" using inst later_judgment_consistent by blast
  have "\<not> altJudgment Other" using none by (rule spec)
  with later_judgment_consistent show False by blast
qed

datatype creature = Noah | Animal
definition protectedByPledge :: "creature \<Rightarrow> bool" where "protectedByPledge c \<longleftrightarrow> True"
definition redeemed :: "creature \<Rightarrow> bool" where "redeemed c \<longleftrightarrow> c = Noah"
lemma scope_does_not_distribute_redemption: "(\<forall> c. protectedByPledge c) \<and> \<not> (\<forall> c. redeemed c)"
  unfolding protectedByPledge_def redeemed_def by (metis creature.distinct(1))
lemma sign_not_sufficient_for_redemption: "\<not> (\<forall> sign salvation :: bool. sign \<longrightarrow> salvation)"
  by auto

datatype food = FleshWithoutBlood | FleshWithBlood
definition eligible :: "food \<Rightarrow> bool" where "eligible f \<longleftrightarrow> True"
definition prohibited :: "food \<Rightarrow> bool" where "prohibited f \<longleftrightarrow> f = FleshWithBlood"
definition permitted :: "food \<Rightarrow> bool" where "permitted f \<longleftrightarrow> eligible f \<and> \<not> prohibited f"
lemma qualified_food_grant: "permitted FleshWithoutBlood"
  by (simp add: permitted_def eligible_def prohibited_def)
lemma blood_exception_not_overridden: "\<not> permitted FleshWithBlood"
  by (simp add: permitted_def prohibited_def)
lemma eligibility_not_unqualified_permission: "\<not> (\<forall> f. eligible f \<longrightarrow> permitted f)"
proof
  assume h: "\<forall> f. eligible f \<longrightarrow> permitted f"
  have inst: "eligible FleshWithBlood \<longrightarrow> permitted FleshWithBlood" using h by (rule spec)
  have "permitted FleshWithBlood" using inst by (simp add: eligible_def)
  with blood_exception_not_overridden show False by blast
qed

record world_state =
  acceptedOffering :: bool
  humanInclinationToEvil :: bool
  humanityBearsImage :: bool
  noahMortal :: bool
definition postFlood :: world_state where
  "postFlood = \<lparr>acceptedOffering = True, humanInclinationToEvil = True, humanityBearsImage = True, noahMortal = True\<rparr>"
lemma offering_and_inclination_compatible: "acceptedOffering postFlood \<and> humanInclinationToEvil postFlood"
  by (simp add: postFlood_def)
lemma image_and_inclination_compatible: "humanityBearsImage postFlood \<and> humanInclinationToEvil postFlood"
  by (simp add: postFlood_def)
lemma preservation_not_immortality: "acceptedOffering postFlood \<and> noahMortal postFlood"
  by (simp add: postFlood_def)
lemma acceptance_not_eradication: "\<not> (\<forall> s :: world_state. acceptedOffering s \<longrightarrow> \<not> humanInclinationToEvil s)"
proof
  assume h: "\<forall> s :: world_state. acceptedOffering s \<longrightarrow> \<not> humanInclinationToEvil s"
  have inst: "acceptedOffering postFlood \<longrightarrow> \<not> humanInclinationToEvil postFlood" using h by (rule spec)
  with offering_and_inclination_compatible show False by blast
qed
lemma accountability_not_private_permission: "\<not> (\<forall> accountability privatePermission :: bool. accountability \<longrightarrow> privatePermission)"
  by auto
end
