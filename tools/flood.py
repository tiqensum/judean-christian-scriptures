#!/usr/bin/env python3
"""Source- and candidate-bound flood controls; tests relations, not theology."""
import csv, hashlib, re
import jcs, seedbed

REGISTRY = "sources/flood/registry.json"
OUTPUT = "evidence/flood-seedbed-receipt.json"

def read_witnesses():
    registry=jcs.read(REGISTRY)
    out={}
    for s in registry["sources"]:
        p=jcs.ROOT/s["path"]
        b=p.read_bytes()
        assert hashlib.sha256(b).hexdigest()==s["sha256"], s["id"]
        with p.open(encoding="utf-8") as f:
            rows=list(csv.DictReader(f,delimiter="\t"))
        assert len(rows)==s["rows"]
        m={}
        for r in rows:
            ref=f'{r.get("book","Gen")}.{r["chapter"]}.{r["verse"]}'
            assert ref not in m
            m[ref]=r["text"]
        out[s["id"]]=m
    return registry,out

# Each entry identifies actual tokens/rows, a discriminating comparison,
# the preferred local translation and what remains undecided.
CASES=[
 ("identity", "6.2 6.4", "3.6 4.25 4.26 5.22 5.24",
  [("Gen.6.2","ἄγγελοι τοῦ θεοῦ"),("Gen.6.4","υἱοὶ τοῦ θεοῦ"),("Gen.6.4","γίγαντες")],
  [("2Pet.2.4","ἀγγέλων ἁμαρτησάντων"),("2Pet.2.5","Νῶε"),("Jude.1.6","ἀγγέλους")],
  "Repeated Hebrew title and seeing/good/taking echo; Old Greek distinguishes angels and sons, an early competing interpretation. The Greek epistles place angelic and Noah judgment in proximity but do not explicitly name the Genesis marriage participants.",
  "Retain sons of God and Nephilim. Test human covenant-line, ruling class and heavenly-being models symmetrically; none identifies both groups by name in the Hebrew. Do not turn narrative analogy into genealogy.",
  "Further Job 1:6; 2:1; 38:7, Numbers 13:33, human divine sonship texts and Luke 20:35–36; independently collate Greek variants. A source-level naming or stronger referent constraint would reopen."),
 ("mortality120", "6.3 7.6 9.28 9.29", "5.32 11.10 11.11 11.12 11.13 25.7",
  [("Gen.6.3","καταμείνῃ τὸ πνεῦμά μου"),("Gen.6.3","ἑκατὸν εἴκοσι ἔτη")],
  [("1Pet.3.20","μακροθυμία"),("Heb.11.7","Νῶε")],
  "Swete supports remain as one early reading of yadon. Later post-flood humanity includes ages over 120. Patience and Noah's response are explicit in reception; no 120-year endpoint is named there.",
  "Preserve the 120 years, my spirit and flesh; immediate universal lifespan cap incompatible with post-flood ages. Reprieve and gradual lifespan change remain possible.",
  "If the number were an additive reprieve ending at Noah's 600-year age, its announcement would be 480; that is a conditional, not a date in the text. Establish the lexical force of yadon and the intended endpoint before selecting."),
 ("life_breath", "6.17 7.15 7.21 7.22 8.1 9.29", "1.2 2.7 3.19 5.5",
  [("Gen.7.22","πνοὴν ζωῆς"),("Gen.7.22","ἀπέθανεν")],
  [("1Pet.3.20","ὀκτὼ ψυχαί"),("1Pet.3.21","ἀναστάσεως")],
  "Ruach chayyim is repeated in 6:17 and 7:15; 7:22 adds neshamah, nostrils and explicit death. The same Hebrew ruach lemma occurs at 8:1 with wind over earth. Greek 7:22 compresses the expression.",
  "Preserve Hebrew distinctions among spirit, wind, breath, flesh and living being. Eight psychai in 1 Pet 3:20 are the saved persons, not entities disembodied by the flood.",
  "Neither preservation nor death vocabulary alone determines intermediate awareness. The referent/time of the imprisoned spirits in 1 Pet 3:19 remains open under GEN-LIFE-002."),
 ("chronology", "7.4 7.10 7.11 7.12 7.17 7.24 8.3 8.4 8.5 8.13 8.14", "",
  [("Gen.7.11","ἑβδόμῃ καὶ εἰκάδι"),("Gen.8.4","ἑβδόμῃ καὶ εἰκάδι"),("Gen.8.5","ἑνδεκάτῳ μηνί"),("Gen.8.14","ἑβδόμῃ καὶ εἰκάδι")],[],
  "Hebrew dates onset/rest day 17 while Swete has day 27; Hebrew peak visibility month 10 and Swete month 11. Both present onset/rest five month numbers apart. Rain is 40 days; prevailing waters 150 days.",
  "Retain witness-specific dates and durations. Both a shared start and consecutive placement satisfy the duration lengths alone; calendar conversion needs a premise.",
  "Collate other witnesses, determine counting convention and month lengths. No exact chronology or construction period is promoted."),
 ("creation_reprise", "6.5 8.17 8.21 8.22 9.1 9.2 9.3 9.7", "1.20 1.28 1.29 1.30 3.17 5.29",
  [("Gen.9.1","κατακυριεύσατε αὐτῆς")],[],
  "The three creation imperatives are repeated in 9:1; 6:5 and 8:21 share inclination and heart, with different temporal descriptions. Swete adds rule at 9:1.",
  "Keep the Hebrew renewed commission, added fear and food grant, explicit scope of the ground promise, and persistence of human evil. Do not add the Greek rule clause or inherited-guilt theory.",
  "Further Hebrew semantic and manuscript review; differentiate yetser from later doctrinal categories."),
 ("lifeblood", "9.4 9.5 9.6 9.10 9.12 9.15 9.16", "1.26 1.27 2.7 4.9 4.10",
  [("Gen.9.4","αἵματι ψυχῆς"),("Gen.9.5","ψυχὴν τοῦ ἀνθρώπου"),("Gen.9.6","ἀντὶ τοῦ αἵματος"),("Gen.9.6","ἐποίησα"),("Gen.9.10","ψυχῇ ζώσῃ")],[],
  "Three darash clauses in 9:5, blood and nephesh juxtaposed in 9:4, image rationale in 9:6, and repeated living-being phrase in covenant. Greek differs in 9:6 in agency and person.",
  "Life where blood/accounting governs; living being in creature phrases. Preserve dam, nephesh and flesh as distinct. The law's stated accountability is not a complete procedural code.",
  "Lev 17:10–14 is already retained in GEN-LIFE-002; narrower legal applications, agentive syntax and variants need independent review."),
 ("covenant_scope", "6.18 9.9 9.10 9.11 9.12 9.13 9.15 9.16 9.17", "3.15 12.1 12.3 12.7 17.7 17.8",
  [("Gen.9.11","κατακλυσμὸς ὕδατος"),("Gen.9.16","διαθήκην αἰώνιον")],
  [("2Pet.3.6","ὕδατι κατακλυσθείς"),("2Pet.3.7","πυρί"),("Rev.4.3","ἶρις"),("Rev.10.1","ἶρις")],
  "Covenant with Noah, offspring, creatures and earth; sign, duration and excluded flood outcome are separate. Second Peter distinguishes water judgment and fire; Revelation's iris differs lexically from Genesis bow.",
  "Covenant forbids again destroying earth or all flesh by flood waters. A preserved lineage is a necessary narrative bridge to later human promises, not identity of covenants. Do not turn bow imagery into a universal kingdom equation.",
  "Test explicit Isaiah 54:9–10 relation and land/seed/throne promise distinctions under GEN-PROM-003 and DAV-PROM-004. No final judgment chronology inferred."),
 ("family_oracle", "9.18 9.22 9.23 9.24 9.25 9.26 9.27", "10.6",
  [("Gen.9.25","Χανάαν"),("Gen.9.27","κατοικησάτω")],[],
  "Ham sees/tells, Canaan named in curse and both subsequent service clauses; Genesis 10:6 distinctly names other sons of Ham. Dwell verb has no separate named subject.",
  "Keep Canaan as the named recipient, do not generalize the curse to peoples or ethnicity. Preserve ambiguous he in 9:27.",
  "What the younger son did beyond the narration, why Canaan is named, whether God or Japheth dwells, and later application require separate evidence.")
]

def make(c=None):
    c=c or jcs.corpus()
    registry,w=read_witnesses()
    sw,nt=w["swete-flood"],w["nestle1904-flood"]
    refs=[r for r in c if 6<=int(r.split(".")[1])<=9]
    assert list(sw)==refs and len(refs)==97
    drafts={d[0]:d for ch in range(6,10) for d in jcs.drafts_for(ch)}
    assert list(drafts)==refs
    codes=lambda ref:[re.match(r"\d+",t["lemma"].split("/")[-1])[0] if re.match(r"\d+",t["lemma"].split("/")[-1]) else t["lemma"] for t in c[ref]["tokens"]]
    def subseq(ref,seq):
        l=codes(ref)
        return any(l[i:i+len(seq)]==seq for i in range(len(l)))
    def ordered(ref,seq):
        it=iter(codes(ref));return all(any(t==x for t in it) for x in seq)
    for ref in ("Gen.6.2","Gen.6.4"): assert subseq(ref,["1121","430"])
    for ref in ("Gen.3.6","Gen.6.2"): assert ordered(ref,["7200","2896","3947"])
    for ref in ("Gen.6.17","Gen.7.15"): assert subseq(ref,["7307","2416"])
    assert subseq("Gen.7.22",["5397","7307","2416","639"])
    assert codes("Gen.7.22")[-1]=="4191" and codes("Gen.9.29")[-1]=="4191"
    for ref in ("Gen.1.28","Gen.9.1"): assert subseq(ref,["6509","7235","4390"])
    for ref in ("Gen.6.5","Gen.8.21"): assert ordered(ref,["3336","3820"])
    assert subseq("Gen.9.4",["1320","5315","1818"])
    assert codes("Gen.9.5").count("1875")==3
    for ref in ("Gen.9.10","Gen.9.12","Gen.9.15","Gen.9.16"): assert subseq(ref,["5315","2416"])
    for ref in ("Gen.6.18","Gen.9.9","Gen.9.11"): assert subseq(ref,["6965","853","1285"])
    assert subseq("Gen.9.13",["226","1285"])
    assert "3667" in codes("Gen.9.22") and "2526" in codes("Gen.9.22")
    for ref in ("Gen.9.25","Gen.9.26","Gen.9.27"): assert "3667" in codes(ref)
    n=seedbed.normalized
    def phrase_rows(mapping,pairs):
        out=[]
        for ref,phrase in pairs:
            s=mapping[ref]
            assert n(phrase) in n(s),(ref,phrase)
            out.append({"verse":ref,"matched_phrase":phrase,"row_sha256":jcs.digest(s)})
        return out
    def anchors(s):
        return [{"verse":ref,"token_ids":[t["id"] for t in c[ref]["tokens"]],**({"candidate_sha256":jcs.digest(drafts[ref][1])} if ref in drafts else {})} for ref in ["Gen."+x for x in s.split()]]
    cases=[{"id":i,"translation_anchors":anchors(main),"context_anchors":anchors(context),
            "swete_probes":phrase_rows(sw,sp),"nestle_probes":phrase_rows(nt,np),
            "observation":obs,"preferred_draft":decision,"reopen_if":falsifier,
            "verify":"blocked pending independent linguistic review and variant collation"}
           for i,main,context,sp,np,obs,decision,falsifier in CASES]
    # Illustrative finite models: not linguistic proof.
    models=[{"water_flood":water,"all_flesh_cut_off":flesh,"earth_destroyed":earth,
             "excluded":water and (flesh or earth)}
            for water in (False,True) for flesh in (False,True) for earth in (False,True)]
    assert sum(x["excluded"] for x in models)==3
    assert not next(x["excluded"] for x in models if x["water_flood"] and not x["all_flesh_cut_off"] and not x["earth_destroyed"])
    month_lengths={ "thirty_day_months":150,"alternating_29_30_from_month2":sum(29 if m%2==0 else 30 for m in range(2,7))}
    assert month_lengths["alternating_29_30_from_month2"]==147
    return {"schema_version":1,"id":"GEN-FLOOD-005","source_blob_sha1":jcs.verify_source()["git_blob_sha1"],
            "seed_dependencies":["GEN-NEPHESH-001","GEN-LIFE-002","GEN-PROM-003","DAV-PROM-004"],
            "state":"provisional translation and scoped source probes; release blocked",
            "witnesses":registry["sources"],"source_scope":len(refs),"cases":cases,
            "model_checks":{"promise_countermodels":models,"month_difference_models":month_lengths,"conditional_reprieve_announcement_age":600-120,"year_level_noah_total":600+350},
            "limits":["Source locators, lemma checks and Greek phrase checks are mechanical; semantic judgments are reasoned candidates.",
                     "Selected Greek comparisons, not full variant collation.",
                     "Parallel Scripture Lean models consulted, not newly compiled. Python countermodels check stated premises only.",
                     "No reviewer or approval asserted."]}

if __name__=="__main__":
    data=make()
    jcs.write(OUTPUT,data)
    print(f'Flood study: {data["source_scope"]} source verses, {len(data["cases"])} scoped cases, release blocked')
