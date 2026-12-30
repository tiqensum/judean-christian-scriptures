theory Babel_Nations imports Main begin
datatype lineage = Canaan | Cush | Mizraim | Put | Shem | Japheth
definition namedInCurse :: "lineage \<Rightarrow> bool" where "namedInCurse l \<longleftrightarrow> l = Canaan"
definition hamLine :: "lineage \<Rightarrow> bool" where "hamLine l \<longleftrightarrow> l = Canaan \<or> l = Cush \<or> l = Mizraim \<or> l = Put"
lemma named_scope: "namedInCurse Canaan" by (simp add: namedInCurse_def)
lemma not_all_ham_line_named: "\<not> (\<forall> l. hamLine l \<longrightarrow> namedInCurse l)"
proof
  assume h: "\<forall> l. hamLine l \<longrightarrow> namedInCurse l"
  have "hamLine Cush" by (simp add: hamLine_def)
  with h have "namedInCurse Cush" by blast
  then show False by (simp add: namedInCurse_def)
qed
lemma named_curse_not_personal_guilt: "\<not> (\<forall> named guilty :: bool. named \<longrightarrow> guilty)" by auto
definition canContinue :: "bool \<Rightarrow> bool \<Rightarrow> bool" where "canContinue sharedLanguage alternateChannel \<longleftrightarrow> sharedLanguage \<or> alternateChannel"
lemma shared_channel_supports_collaboration: "canContinue True False" by (simp add: canContinue_def)
lemma disruption_blocks_without_alternate: "\<not> canContinue False False" by (simp add: canContinue_def)
lemma language_diversity_not_universal_barrier: "canContinue False True" by (simp add: canContinue_def)
datatype phase = Before | After
definition enabled :: "phase \<Rightarrow> bool" where "enabled p \<longleftrightarrow> p = Before"
lemma initial_capacity_not_unconditional: "enabled Before \<and> \<not> (\<forall> p. enabled p)"
proof
  show "enabled Before" by (simp add: enabled_def)
  show "\<not> (\<forall> p. enabled p)" by (metis enabled_def phase.distinct(1))
qed
datatype people = A | B
datatype tongue = X | Y
fun native :: "people \<Rightarrow> tongue" where "native A = X" | "native B = Y"
definition heard :: "people \<Rightarrow> tongue" where "heard = native"
definition comprehends :: "people \<Rightarrow> bool" where "comprehends p \<longleftrightarrow> heard p = native p"
lemma comprehension_with_distinct_native_tongues: "(\<forall> p. comprehends p) \<and> native A \<noteq> native B"
  by (simp add: comprehends_def heard_def)
datatype name_source = Self | Bestowed
definition babelSource :: name_source where "babelSource = Self"
definition abramSource :: name_source where "abramSource = Bestowed"
lemma different_source_of_name: "babelSource \<noteq> abramSource" by (simp add: babelSource_def abramSource_def)
datatype family = Selected | Other
definition chosen :: "family \<Rightarrow> bool" where "chosen f \<longleftrightarrow> f = Selected"
definition namedInBlessingScope :: "family \<Rightarrow> bool" where "namedInBlessingScope f \<longleftrightarrow> True"
lemma election_and_wide_scope_compatible: "chosen Selected \<and> (\<forall> f. namedInBlessingScope f)"
  by (simp add: chosen_def namedInBlessingScope_def)
lemma scope_not_same_as_election: "\<not> (\<forall> f. namedInBlessingScope f \<longrightarrow> chosen f)"
proof
  assume h: "\<forall> f. namedInBlessingScope f \<longrightarrow> chosen f"
  have "namedInBlessingScope Other" by (simp add: namedInBlessingScope_def)
  with h have "chosen Other" by blast
  then show False by (simp add: chosen_def)
qed
lemma promise_scope_not_individual_outcome: "\<not> (\<forall> scope actual :: bool. scope \<longrightarrow> actual)" by auto
end
