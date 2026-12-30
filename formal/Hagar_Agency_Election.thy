theory Hagar_Agency_Election imports Main begin
datatype actor = Sender | Messenger | Hearer
definition commissioned :: "actor \<Rightarrow> actor \<Rightarrow> bool" where "commissioned a b \<longleftrightarrow> a = Sender \<and> b = Messenger"
definition directSpeaker :: actor where "directSpeaker = Messenger"
definition ultimateSource :: actor where "ultimateSource = Sender"
definition speaksFor :: "actor \<Rightarrow> actor \<Rightarrow> bool" where "speaksFor a b \<longleftrightarrow> commissioned b a"
lemma authorized_representative_distinct: "speaksFor directSpeaker ultimateSource \<and> directSpeaker \<noteq> ultimateSource"
  by (simp add: speaksFor_def commissioned_def directSpeaker_def ultimateSource_def)
lemma attributed_speech_not_identity: "\<not> (\<forall> a b. speaksFor a b \<longrightarrow> a = b)"
  using authorized_representative_distinct by blast
definition receives :: "actor \<Rightarrow> bool" where "receives a \<longleftrightarrow> a = Hearer"
definition deliveredTo :: "actor \<Rightarrow> bool" where "deliveredTo a \<longleftrightarrow> receives a \<and> speaksFor directSpeaker ultimateSource"
lemma hears_commissioned_delivery: "deliveredTo Hearer"
  using authorized_representative_distinct by (simp add: deliveredTo_def receives_def)
datatype household_member = Ishmael | Isaac | OtherHousehold
definition biological :: "household_member \<Rightarrow> bool" where "biological m \<longleftrightarrow> m = Ishmael \<or> m = Isaac"
definition appointed :: "household_member \<Rightarrow> bool" where "appointed m \<longleftrightarrow> m = Isaac"
definition blessed :: "household_member \<Rightarrow> bool" where "blessed m \<longleftrightarrow> m = Ishmael \<or> m = Isaac"
definition bearsSign :: "household_member \<Rightarrow> bool" where "bearsSign m \<longleftrightarrow> True"
lemma ishmael_blessed_not_named_successor: "blessed Ishmael \<and> \<not> appointed Ishmael"
  by (simp add: blessed_def appointed_def)
lemma biological_seed_not_unique_appointment: "biological Ishmael \<and> \<not> appointed Ishmael"
  by (simp add: biological_def appointed_def)
lemma sign_not_appointment: "\<not> (\<forall> m. bearsSign m \<longrightarrow> appointed m)"
  by (metis appointed_def bearsSign_def household_member.distinct(1))
lemma sign_not_biological_descent: "bearsSign OtherHousehold \<and> \<not> biological OtherHousehold"
  by (simp add: bearsSign_def biological_def)
lemma appointed_and_other_blessing_compatible: "appointed Isaac \<and> blessed Ishmael"
  by (simp add: appointed_def blessed_def)
record response =
  sign :: bool
  heart :: bool
  priorFaith :: bool
definition beforeSign :: response where "beforeSign = \<lparr>sign = False, heart = True, priorFaith = True\<rparr>"
definition outwardOnly :: response where "outwardOnly = \<lparr>sign = True, heart = False, priorFaith = False\<rparr>"
lemma faith_before_sign: "priorFaith beforeSign \<and> \<not> sign beforeSign"
  by (simp add: beforeSign_def)
lemma outward_sign_not_heart: "sign outwardOnly \<and> \<not> heart outwardOnly"
  by (simp add: outwardOnly_def)
lemma sign_does_not_entail_heart: "\<not> (\<forall> r :: response. sign r \<longrightarrow> heart r)"
proof
  assume h: "\<forall> r :: response. sign r \<longrightarrow> heart r"
  have inst: "sign outwardOnly \<longrightarrow> heart outwardOnly" using h by (rule spec)
  with outward_sign_not_heart show False by blast
qed
record incident =
  returnCommand :: bool
  afflictionReported :: bool
  generalPermission :: bool
definition hagarIncident :: incident where "hagarIncident = \<lparr>returnCommand = True, afflictionReported = True, generalPermission = False\<rparr>"
lemma return_command_not_general_permission: "returnCommand hagarIncident \<and> afflictionReported hagarIncident \<and> \<not> generalPermission hagarIncident"
  by (simp add: hagarIncident_def)
end
