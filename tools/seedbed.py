#!/usr/bin/env python3
"""Generate deterministic Genesis-wide seedbed receipt. Interpretive labels are testable hypotheses."""
import jcs, lexical_probes, hashlib, csv, unicodedata
from pathlib import Path

# Review every token in its clause, including counterexamples to a universal English gloss.
GROUPS = {
    "living_being": ("1.20 1.21 1.24 1.30 2.7 2.19 9.10 9.12 9.15 9.16", "Living being/creature; Gen 1:30 locative construction permits idiomatic 'in which there is life'."),
    "life_blood": ("9.4 9.5", "Blood/life relationship and accountability for taking human life; distinguish blood and nephesh lexically."),
    "persons": ("12.5 14.21 17.14 36.6 46.15 46.18 46.22 46.25 46.26 46.27", "Person(s), household members or counted individuals. The being cut off in 17:14 is the covenant member."),
    "life_survival": ("12.13 19.17 19.19 19.20 32.31 37.21", "Life/survival in threats, rescue and killing; 37:21 is an idiom for taking a life."),
    "will_affection_self": ("23.8 27.4 27.19 27.25 27.31 34.3 34.8 42.21 44.30 49.6", "Willingness, self acting, attachment, distress, life bound to life or personal participation; distinguish local idioms, not one automatic gloss."),
    "death_departure": ("35.18", "Life departing as Rachel dies. Preserve departure imagery; the clause supplies no destination or continued independent agency.")
}
PHRASE = ["Gen."+s for s in GROUPS["living_being"][0].split()]
CLAUSE_IDS = ["01ZtS","01gMU","01nWb","01GXk"]
WITNESSES = ["sources/greek/swete-nephesh.tsv","sources/greek/nestle1904-1cor15.tsv"]

def normalized(s):
    return "".join(c for c in unicodedata.normalize("NFD",s).casefold() if unicodedata.category(c)!="Mn")

def make(c=None):
    c=c or jcs.corpus()
    probes=lexical_probes.probe(c)
    pairs=probes["nephesh_chayyah_adjacent_candidates"]
    assert [p["verse"] for p in pairs]==PHRASE
    groups={ "Gen."+ref:(name,reason) for name,(refs,reason) in GROUPS.items() for ref in refs.split()}
    hits=next(q["hits"] for q in probes["queries"] if q["id"]=="nephesh")
    assert len(hits)==43 and set(groups)=={h["verse"] for h in hits}
    classified=[dict(h, contextual_group=groups[h["verse"]][0], rationale=groups[h["verse"]][1]) for h in hits]
    clause=c["Gen.2.7"]["tokens"][-4:]
    assert [t["id"] for t in clause]==CLAUSE_IDS
    assert [t["lemma"] for t in clause]==["c/1961","d/120","l/5315","2416 a"]
    assert clause[0]["morph"]=="HC/Vqw3ms" and clause[-1]["morph"]=="HAafsa"
    # Compare only the explicit shared Greek phrase; do not conflate editorial or theological claims.
    def rows(path):
        with (jcs.ROOT/path).open(encoding="utf-8") as f: return list(csv.DictReader(f,delimiter="\t"))
    sw=next(r["text"] for r in rows(WITNESSES[0]) if r["chapter"]=="2" and r["verse"]=="7")
    nt=next(r["text"] for r in rows(WITNESSES[1]) if r["verse"]=="45")
    assert normalized("ἐγένετο ὁ ἄνθρωπος εἰς ψυχὴν ζῶσαν") in normalized(sw)
    assert normalized("Ἐγένετο ὁ πρῶτος ἄνθρωπος Ἀδὰμ εἰς ψυχὴν ζῶσαν") in normalized(nt)
    assert normalized("γέγραπται") in normalized(nt)
    assert normalized("πνεῦμα ζωοποιοῦν") in normalized(nt)
    assert normalized("πνεῦμα ζωοποιοῦν") not in normalized(sw)
    draft=next(r[1] for r in jcs.drafts_for(2) if r[0]=="Gen.2.7")
    assert "the human became a living being" in draft, "Seedbed candidate changed; revisit dossier"
    return {
        "schema_version":1,"seed_id":"GEN-NEPHESH-001",
        "source_blob_sha1":jcs.verify_source()["git_blob_sha1"],
        "scope":"Complete Genesis main text; selected Greek comparison; contextual groups provisional, not a universal dictionary.",
        "state":"preferred scoped draft; independent linguistic and variant review pending",
        "pair_occurrences":pairs,"nephesh_token_occurrences":classified,
        "result_clause_tokens":clause,"candidate_sha256":jcs.digest(draft),
        "greek_witness_files":[{"path":p,"sha256":hashlib.sha256((jcs.ROOT/p).read_bytes()).hexdigest()} for p in WITNESSES],
        "reception":{"source":"Gen.2.7","comparison":"1Cor.15.45","relationship":"explicit adapted quotation; last-Adam clause is Paul's further argument"},
        "constraints":[
            "Keep the becoming construction and shared living-being category; no added giving of an immortal entity.",
            "Distinguish breath of life, living being, dust, life, blood and spirit; cross-language equivalents are contextual.",
            "For later uses preserve supported senses and test counterexamples, not a mechanically uniform English word."
        ],
        "falsifiers":["A materially different source reading or syntactic analysis with evidence","A demonstrable context where this candidate excludes meaning required by the source"],
        "open_tests":["Full variant collation","Independent review of each sense classification","Gen 35:18 life departure; 1 Kgs 17:21–22 return; Ezek 18:4; Matt 10:28; 1 Cor 15:42–49","Test death warning, return to dust, loss of tree access, resurrection relationships; do not infer a complete metaphysics from a lexical pair."]
    }

if __name__=="__main__":
    data=make(); jcs.write("evidence/genesis-nephesh-seedbed.json",data)
    print("Genesis seedbed: %d phrase candidates, %d lexical tokens, scoped draft only"%(len(data["pair_occurrences"]),len(data["nephesh_token_occurrences"])))
