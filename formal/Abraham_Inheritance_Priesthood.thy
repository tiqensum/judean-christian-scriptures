theory Abraham_Inheritance_Priesthood imports Main begin
datatype recipient = Abram | Descendants
definition named :: "recipient \<Rightarrow> bool" where "named r \<longleftrightarrow> True"
definition historicalReceipt :: "recipient \<Rightarrow> bool" where "historicalReceipt r \<longleftrightarrow> r = Descendants"
lemma joint_grant_historical_partial_receipt:
  "(\<forall> r. named r) \<and> historicalReceipt Descendants \<and> \<not> historicalReceipt Abram"
  by (simp add: named_def historicalReceipt_def)
lemma collective_receipt_not_personal_receipt:
  "\<not> (\<forall> receipt :: recipient \<Rightarrow> bool. receipt Descendants \<longrightarrow> receipt Abram)"
  using joint_grant_historical_partial_receipt by blast
datatype acquisition = PurchasedBurial | PromisedInheritance
definition acquired :: "acquisition \<Rightarrow> bool" where "acquired a \<longleftrightarrow> a = PurchasedBurial"
lemma purchase_not_promised_inheritance: "acquired PurchasedBurial \<and> \<not> acquired PromisedInheritance"
  by (simp add: acquired_def)
datatype place = Heaven | Earth
record city =
  origin :: place
  destination :: place
definition descendingCity :: city where "descendingCity = \<lparr>origin = Heaven, destination = Earth\<rparr>"
lemma heavenly_origin_earthly_destination: "origin descendingCity = Heaven \<and> destination descendingCity = Earth"
  by (simp add: descendingCity_def)
datatype person = AbramPerson | Melchizedek | Messiah
definition tenthGiver :: person where "tenthGiver = AbramPerson"
definition tenthRecipient :: person where "tenthRecipient = Melchizedek"
lemma tithe_roles_distinct: "tenthGiver \<noteq> tenthRecipient"
  by (simp add: tenthGiver_def tenthRecipient_def)
definition priest :: "person \<Rightarrow> bool" where "priest p \<longleftrightarrow> p = Melchizedek \<or> p = Messiah"
lemma similarity_not_numerical_identity: "priest Melchizedek \<and> priest Messiah \<and> Melchizedek \<noteq> Messiah"
  by (simp add: priest_def)
record genealogy =
  recorded :: bool
  parentsExist :: bool
definition undocumented :: genealogy where "undocumented = \<lparr>recorded = False, parentsExist = True\<rparr>"
lemma unrecorded_parentage_compatible: "\<not> recorded undocumented \<and> parentsExist undocumented"
  by (simp add: undocumented_def)
lemma no_record_not_no_parents: "\<not> (\<forall> g :: genealogy. \<not> recorded g \<longrightarrow> \<not> parentsExist g)"
proof
  assume h: "\<forall> g :: genealogy. \<not> recorded g \<longrightarrow> \<not> parentsExist g"
  have inst: "\<not> recorded undocumented \<longrightarrow> \<not> parentsExist undocumented" using h by (rule spec)
  with unrecorded_parentage_compatible show False by blast
qed
datatype appointment = Lineage | Oath
record service =
  appointment :: appointment
  living :: bool
  active :: bool
definition continuing :: "service \<Rightarrow> bool" where "continuing s \<longleftrightarrow> living s \<and> active s"
definition oathService :: service where "oathService = \<lparr>appointment = Oath, living = True, active = True\<rparr>"
definition mortalService :: service where "mortalService = \<lparr>appointment = Lineage, living = False, active = True\<rparr>"
lemma enduring_service_coherent: "continuing oathService"
  by (simp add: continuing_def oathService_def)
lemma death_interrupts_service: "\<not> continuing mortalService"
  by (simp add: continuing_def mortalService_def)
lemma oath_service_not_lineage_appointment: "appointment oathService \<noteq> Lineage"
  by (simp add: oathService_def)
record covenant_rite =
  divinePassageReported :: bool
  humanPassageReported :: bool
  humanResponse :: bool
definition rite :: covenant_rite where "rite = \<lparr>divinePassageReported = True, humanPassageReported = False, humanResponse = True\<rparr>"
lemma distinct_passage_and_response: "divinePassageReported rite \<and> \<not> humanPassageReported rite \<and> humanResponse rite"
  by (simp add: rite_def)
end
