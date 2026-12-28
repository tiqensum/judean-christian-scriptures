theory Canonical_Spine
  imports Main
begin

text \<open>Constructive candidate. Semantic premises are explicit; scriptural interpretation
is not automatically a theorem of HOL. The same manifest supplies the research graph.\<close>

datatype age = MortalAge | Appearing | Reign | Consummation
datatype life = Dead | Mortal | Immortal | Excluded
datatype person = Abraham | David | Christ | Faithful | KingdomSubject | Judged

fun age_rank :: "age \<Rightarrow> nat" where
  "age_rank MortalAge = 0" |
  "age_rank Appearing = 1" |
  "age_rank Reign = 2" |
  "age_rank Consummation = 3"

fun living :: "life \<Rightarrow> bool" where
  "living Dead = False" |
  "living Mortal = True" |
  "living Immortal = True" |
  "living Excluded = False"

fun life_at :: "person \<Rightarrow> age \<Rightarrow> life" where
  "life_at Christ a = Immortal" |
  "life_at Abraham MortalAge = Dead" |
  "life_at David MortalAge = Dead" |
  "life_at Faithful MortalAge = Mortal" |
  "life_at Abraham a = Immortal" |
  "life_at David a = Immortal" |
  "life_at Faithful a = Immortal" |
  "life_at KingdomSubject Consummation = Immortal" |
  "life_at KingdomSubject a = Mortal" |
  "life_at Judged MortalAge = Dead" |
  "life_at Judged Appearing = Mortal" |
  "life_at Judged a = Excluded"

fun belongs :: "person \<Rightarrow> bool" where
  "belongs Abraham = True" |
  "belongs David = True" |
  "belongs Faithful = True" |
  "belongs p = False"
definition heir :: "person \<Rightarrow> bool" where "heir p = (p = Christ \<or> belongs p)"
definition received :: "person \<Rightarrow> age \<Rightarrow> bool" where
  "received p a = (heir p \<and> 2 \<le> age_rank a \<and> living (life_at p a))"

lemma no_mortal_at_close: "life_at p Consummation \<noteq> Mortal"
  by (cases p) simp_all

lemma constructive_history_exists:
  "\<exists>f::person \<Rightarrow> age \<Rightarrow> life.
     f Abraham MortalAge = Dead \<and> f Abraham Reign = Immortal \<and>
     f Faithful Reign = Immortal \<and> f KingdomSubject Reign = Mortal \<and>
     (\<forall>p. f p Consummation \<noteq> Mortal)"
  proof (rule exI[of _ life_at])
  show "life_at Abraham MortalAge = Dead \<and> life_at Abraham Reign = Immortal \<and>
    life_at Faithful Reign = Immortal \<and> life_at KingdomSubject Reign = Mortal \<and>
    (\<forall>p. life_at p Consummation \<noteq> Mortal)"
    by (simp add: no_mortal_at_close)
qed

lemma promises_converge:
  assumes "seed_rep = messiah" "david_heir = messiah" "messiah = risen_jesus"
  shows "seed_rep = risen_jesus \<and> david_heir = risen_jesus"
  using assms by simp

lemma covenant_inheritance_and_life:
  assumes "\<And>p. in_christ p \<Longrightarrow> is_heir p" "\<And>p. in_christ p \<Longrightarrow> raised p"
    "\<not> later_law_annuls" "in_christ p"
  shows "is_heir p \<and> raised p \<and> \<not> later_law_annuls"
  using assms by blast

lemma deceased_personal_receipt_requires_return_to_life:
  assumes "\<And>p. personal_receipt p \<Longrightarrow> alive_later p"
    "\<And>p. dead_before p \<Longrightarrow> alive_later p \<Longrightarrow> restored p"
    "dead_before p" "personal_receipt p"
  shows "restored p"
  using assms by blast

lemma present_heirship_not_receipt:
  "\<exists>p. heir p \<and> \<not> received p MortalAge"
  by (rule exI[of _ Abraham], simp add: heir_def received_def)

lemma resurrection_not_universal_immortality:
  "\<exists>p. life_at p MortalAge = Dead \<and> living (life_at p Appearing) \<and>
       life_at p Appearing \<noteq> Immortal"
  by (rule exI[of _ Judged], simp)

lemma personal_immortality_not_realm_deathlessness:
  "\<exists>p q. p \<noteq> q \<and> life_at p Reign = Immortal \<and> life_at q Reign = Mortal"
  by (rule exI[of _ Faithful], rule exI[of _ KingdomSubject], simp)

lemma completed_realm_no_mortal: "life_at p Consummation \<noteq> Mortal"
  by (cases p) simp_all

lemma sonship_and_completion_distinct:
  assumes "son Faithful" "\<not> complete Faithful"
  shows "\<not> (\<forall>p. son p \<longrightarrow> complete p)"
  using assms by blast

lemma marriage_excludes_heavenly_if_completed:
  assumes "\<And>p. heavenly p \<Longrightarrow> complete p" "\<And>p. complete p \<Longrightarrow> \<not> married p" "married p"
  shows "\<not> heavenly p"
  using assms by blast

lemma sin_excludes_heavenly_if_completed:
  assumes "\<And>p. heavenly p \<Longrightarrow> complete p" "\<And>p. complete p \<Longrightarrow> \<not> sinned p" "sinned p"
  shows "\<not> heavenly p"
  using assms by blast

definition node_count :: nat where "node_count = 30"
definition integration_edges :: "(nat \<times> nat) list" where
  "integration_edges = [(0,1), (1,2), (2,3), (2,4), (1,5), (3,6), (4,6), (5,6), (6,7), (7,8), (8,9), (9,10), (8,11), (10,11), (10,12), (10,13), (12,13), (8,14), (10,14), (12,15), (8,16), (12,16), (13,16), (3,17), (5,17), (16,17), (17,18), (11,19), (13,19), (16,19), (17,19), (8,20), (14,20), (19,20), (3,21), (18,21), (20,21), (5,22), (21,22), (16,23), (15,23), (21,23), (22,23), (23,24), (18,25), (23,25), (4,26), (5,26), (6,26), (22,27), (20,28), (21,28), (22,29), (25,29)]"
lemma graph_integrity: "\<forall>(a,b)\<in>set integration_edges. a < b \<and> b < node_count"
  by (simp add: integration_edges_def node_count_def)
end
