theory Land_Selection_Birthright imports Main begin
datatype lsb_parcel = BurialField | OtherLand
fun ownedAfterPurchase :: "lsb_parcel \<Rightarrow> bool" where
  "ownedAfterPurchase BurialField = True" | "ownedAfterPurchase OtherLand = False"
lemma burial_purchase_not_entire_land:
  "ownedAfterPurchase BurialField \<and> \<not> ownedAfterPurchase OtherLand" by simp
record lsb_land_trial =
  promised :: bool
  presentTitle :: bool
  permission :: bool
  purchased :: bool
  witnessed :: bool
definition sojourner :: lsb_land_trial where
  "sojourner = \<lparr>promised=True,presentTitle=False,permission=True,purchased=False,witnessed=False\<rparr>"
definition transfer :: lsb_land_trial where
  "transfer = \<lparr>promised=True,presentTitle=True,permission=True,purchased=True,witnessed=True\<rparr>"
lemma promise_not_present_title:
  "promised sojourner \<and> \<not> presentTitle sojourner" by (simp add: sojourner_def)
lemma permission_not_purchase:
  "permission sojourner \<and> \<not> purchased sojourner" by (simp add: sojourner_def)
lemma transfer_and_public_witness_compatible:
  "purchased transfer \<and> witnessed transfer" by (simp add: transfer_def)
datatype lsb_burial_location = Machpelah | Shechem
lemma distinct_burial_locations: "Machpelah \<noteq> Shechem" by simp

definition clearByWomanRefusal :: "bool \<Rightarrow> bool" where "clearByWomanRefusal willing = (\<not> willing)"
lemma refusal_releases_oath:
  fixes willing :: bool
  assumes "\<not> willing" shows "clearByWomanRefusal willing" using assms by (simp add: clearByWomanRefusal_def)
definition returnIsaacAllowed :: "bool \<Rightarrow> bool" where "returnIsaacAllowed willing = False"
lemma refusal_does_not_allow_return:
  "clearByWomanRefusal False \<and> \<not> returnIsaacAllowed False" by (simp add: clearByWomanRefusal_def returnIsaacAllowed_def)
record lsb_probe_state =
  signObserved :: bool
  kinshipConfirmed :: bool
  familyAssent :: bool
  personalAssent :: bool
  guidanceReported :: bool
definition initialProbe :: lsb_probe_state where
  "initialProbe = \<lparr>signObserved=True,kinshipConfirmed=False,familyAssent=False,personalAssent=False,guidanceReported=False\<rparr>"
definition familyOnly :: lsb_probe_state where
  "familyOnly = \<lparr>signObserved=True,kinshipConfirmed=True,familyAssent=True,personalAssent=False,guidanceReported=True\<rparr>"
definition finalProbe :: lsb_probe_state where
  "finalProbe = \<lparr>signObserved=True,kinshipConfirmed=True,familyAssent=True,personalAssent=True,guidanceReported=True\<rparr>"
lemma observed_sign_not_full_confirmation:
  "signObserved initialProbe \<and> \<not> kinshipConfirmed initialProbe" by (simp add: initialProbe_def)
lemma family_assent_not_personal_assent:
  "familyAssent familyOnly \<and> \<not> personalAssent familyOnly" by (simp add: familyOnly_def)
lemma guidance_and_personal_assent_compatible:
  "guidanceReported finalProbe \<and> personalAssent finalProbe" by (simp add: finalProbe_def)
lemma role_not_unique_identity:
  "\<not> (\<forall> servantRole namedIdentity :: bool. servantRole \<longrightarrow> namedIdentity)" by auto
lemma report_not_required_identical_sequence:
  "\<not> (\<forall> reported sameOrder :: bool. reported \<longrightarrow> sameOrder)" by auto

record lsb_estate_trial =
  residueToIsaac :: bool
  giftsToOthers :: bool
definition estateTrial :: lsb_estate_trial where
  "estateTrial = \<lparr>residueToIsaac=True,giftsToOthers=True\<rparr>"
lemma residue_and_separate_gifts_compatible:
  "residueToIsaac estateTrial \<and> giftsToOthers estateTrial" by (simp add: estateTrial_def)
record lsb_death_account =
  died :: bool
  gathered :: bool
  burialReported :: bool
  consciousAfter :: bool
definition reportA :: lsb_death_account where
  "reportA = \<lparr>died=True,gathered=True,burialReported=False,consciousAfter=True\<rparr>"
definition reportB :: lsb_death_account where
  "reportB = \<lparr>died=True,gathered=True,burialReported=False,consciousAfter=False\<rparr>"
lemma gathering_not_same_event_as_burial_report:
  "gathered reportA \<and> \<not> burialReported reportA" by (simp add: reportA_def)
lemma idiom_underdetermines_postmortem_consciousness:
  "gathered reportA \<and> gathered reportB \<and> consciousAfter reportA \<and> \<not> consciousAfter reportB"
  by (simp add: reportA_def reportB_def)
definition ishmaelPrinces :: "nat list" where "ishmaelPrinces = [1,2,3,4,5,6,7,8,9,10,11,12]"
lemma twelve_princes_count: "length ishmaelPrinces = 12" by (simp add: ishmaelPrinces_def)
lemma interval_between_marriage_and_birth: "(60::nat)-40 = 20" by simp

datatype lsb_son = Esau | Jacob
record lsb_succession_trial =
  firstborn :: lsb_son
  rightHolder :: lsb_son
  intendedBlessingRecipient :: lsb_son
  oracleBeforeBirth :: bool
definition afterSaleBeforeBlessing :: lsb_succession_trial where
  "afterSaleBeforeBlessing = \<lparr>firstborn=Esau,rightHolder=Jacob,intendedBlessingRecipient=Esau,oracleBeforeBirth=True\<rparr>"
lemma prior_oracle_compatible_with_later_transfer:
  "oracleBeforeBirth afterSaleBeforeBlessing \<and> rightHolder afterSaleBeforeBlessing = Jacob"
  by (simp add: afterSaleBeforeBlessing_def)
lemma birth_order_distinct_from_transferred_right:
  "firstborn afterSaleBeforeBlessing = Esau \<and> rightHolder afterSaleBeforeBlessing = Jacob"
  by (simp add: afterSaleBeforeBlessing_def)
lemma birthright_transfer_not_automatically_blessing:
  "rightHolder afterSaleBeforeBlessing \<noteq> intendedBlessingRecipient afterSaleBeforeBlessing"
  by (simp add: afterSaleBeforeBlessing_def)
lemma exhaustion_not_proof_of_imminent_death:
  "\<not> (\<forall> exhausted imminentDeath :: bool. exhausted \<longrightarrow> imminentDeath)" by auto
lemma disapproval_of_one_not_approval_of_other:
  "\<not> (\<forall> esauDisapproved jacobEveryActApproved :: bool. esauDisapproved \<longrightarrow> jacobEveryActApproved)" by auto
lemma national_oracle_not_total_individual_verdict:
  "\<not> (\<forall> nationalOracle individualVerdict :: bool. nationalOracle \<longrightarrow> individualVerdict)" by auto
end
