"""Checkpoint 061: source-linked Exodus 16–18 candidate."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-manna-governance"
OUT=ROOT/"evidence/exodus-manna-governance.json"
DRAFT=ROOT/"translation/exodus-16-18-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-16-18.tsv","Swete-Exodus-16-18.tsv","Nestle1904-ExodusManna.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","native Exodus 16–18"),
 NAMES[1]:("Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek","native Exodus 16–18"),
 NAMES[2]:("Nestle1904-ExodusManna.tsv","83c7bf66d8f69996bd5b955d075d51cf69d72b68885a76ed8947d99c7127b0c0","Nestle 1904 Greek New Testament","all 11 retained rows")}
def sha(b): return hashlib.sha256(b).hexdigest()
def rows(name):
    with (SOURCE/name).open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f,delimiter="\t"))
def normalize(s):
    return re.sub(r"\s+"," ","".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c)).replace("־"," ").replace("׀"," ")).strip()
def registry():
    return {"schema_version":1,"checkpoint":"061","sources":[
      {"path":"sources/exodus-manna-governance/"+n,"edition":edition,"parent_checkpoint":"ScriptureLean v0.78.0",
       "parent_path":"Corpus/ExodusFoundation/"+parent,"parent_sha256":digest,"selection_sha256":sha((SOURCE/n).read_bytes()),
       "selection":selection,"role":"local corpus projection, not independent upstream collation"} for n,(parent,digest,edition,selection) in PARENTS.items()],
      "attribution":"Hebrew: original work of the Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def edition(rs,expected):
    refs=[r["chapter"]+"."+r["verse"] for r in rs]
    if refs!=expected: raise ValueError("unexpected native reference sequence")
    return dict(zip(refs,[r["text"] for r in rs]))
def ev(ref,txt): return {"native_reference":ref,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
# The fourth and fifth fields are exact anchors in the existing editions.
CONTROLS=[
 ("16.4","directed_test","למען אנסנו הילך בתורתי אם לא","ὅπως πειράσω αὐτοὺς"),
 ("16.4","daily_portion","דבר יום ביומו","τὸ τῆς ἡμέρας εἰς ἡμέραν"),
 ("16.5","sixth_double","ביום הששי","διπλοῦν"),
 ("16.14","rare_texture","דק מחספס","κόριον λευκὸν"),
 ("16.15","question_and_name","מן הוא כי לא ידעו מה הוא","Τί ἐστιν τοῦτο"),
 ("16.16","per_person_nephesh","עמר לגלגלת מספר נפשתיכם","γόμορ κατὰ κεφαλὴν κατὰ ἀριθμὸν ψυχῶν"),
 ("16.17","different_collection","המרבה והממעיט","ὁ τὸ πολὺ καὶ ὁ τὸ ἔλαττον"),
 ("16.18","measurement_sufficiency","ולא העדיף המרבה והממעיט לא החסיר","οὐκ ἐπλεόνασεν"),
 ("16.19","ordinary_keeping_prohibition","איש אל יותר ממנו עד בקר","Μηδεὶς καταλιπέτω"),
 ("16.20","ordinary_spoilage","וירם תולעים ויבאש","ἐξέζεσεν σκώληκας καὶ ἐπώζεσεν"),
 ("16.22","two_omers","שני העמר לאחד","δύο γόμορ τῷ ἑνί"),
 ("16.23","cessation","שבתון שבת קדש ליהוה מחר","σάββατα ἀνάπαυσις ἁγία"),
 ("16.23","sixth_keeping_command","למשמרת עד הבקר","εἰς ἀποθήκην εἰς τὸ πρωί"),
 ("16.24","sixth_preservation","ולא הבאיש ורמה לא היתה בו","οὐκ ἐπώζεσεν"),
 ("16.26","no_seventh_field","שבת לא יהיה בו","οὐκ ἔσται ἐν αὐτῇ"),
 ("16.27","observed_failed_collection","ללקט ולא מצאו","συλλέξαι, καὶ οὐχ εὗρον"),
 ("16.29","sabbath_given","יהוה נתן לכם השבת","ἔδωκεν ὑμῖν τὴν ἡμέραν ταύτην"),
 ("16.29","two_days_supply","לחם יומים","ἄρτους δύο ἡμερῶν"),
 ("16.30","cessation_observed","וישבתו העם ביום השבעי","ἐσαββάτισεν ὁ λαὸς"),
 ("16.32","memorial_audience","למשמרת לדרתיכם","εἰς τὰς γενεὰς ὑμῶν"),
 ("16.33","jar_variant","קח צנצנת אחת","στάμνον χρυσοῦν"),
 ("16.34","testimony_variant","לפני העדת","ἐναντίον τοῦ θεοῦ"),
 ("16.35","duration","ארבעים שנה","ἔτη τεσσεράκοντα"),
 ("16.36","unit_relation","עשרית האיפה","τὸ δέκατον"),
 ("17.2","people_test_yhwh","מה תנסון את יהוה","τί πειράζετε Κύριον"),
 ("17.6","witness_variant","לעיני זקני ישראל","ἐναντίον τῶν υἱῶν Ἰσραήλ"),
 ("17.7","presence_question","היש יהוה בקרבנו אם אין","Εἰ ἔστιν Κύριος ἐν ἡμῖν ἢ οὔ"),
 ("17.11","raised_correlation","ירים משה ידו וגבר ישראל","ἐπῆρεν Μωυσῆς τὰς χεῖρας"),
 ("17.11","lowered_correlation","יניח ידו וגבר עמלק","καθῆκεν τὰς χεῖρας"),
 ("17.12","shared_support","ואהרן וחור תמכו בידיו","Ἀαρὼν καὶ Ὣρ ἐστήριζον"),
 ("17.12","emunah_steady","ידיו אמונה","ἐστηριγμέναι"),
 ("17.14","written_memorial","כתב זאת זכרון בספר","Κατάγραψον τοῦτο εἰς μνημόσυνον"),
 ("17.15","banner_refuge","יהוה נסי","Κύριος καταφυγή μου"),
 ("17.16","throne_hidden_hand","יד על כס יה","ἐν χειρὶ κρυφαίᾳ"),
 ("18.11","comparative_confession","גדול יהוה מכל האלהים","μέγας Κύριος παρὰ πάντας τοὺς θεούς"),
 ("18.12","communal_meal","לאכל לחם","συνφαγεῖν ἄρτον"),
 ("18.14","solo_load","אתה יושב לבדך","σὺ κάθησαι μόνος"),
 ("18.15","inquire","לדרש אלהים","ἐκζητῆσαι κρίσιν παρὰ τοῦ θεοῦ"),
 ("18.16","teach_statutes","והודעתי את חקי האלהים ואת תורתיו","τὰ προστάγματα τοῦ θεοῦ"),
 ("18.18","cannot_alone","לא תוכל עשהו לבדך","οὐ δυνήσῃ ποιεῖν μόνος"),
 ("18.19","counsel","איעצך","συμβουλεύσω σοι"),
 ("18.20","teaching","והזהרתה אתהם את החקים ואת התורת","διαμαρτυρῇ"),
 ("18.21","qualification_variant","אנשי חיל יראי אלהים אנשי אמת שנאי בצע","ἄνδρας δικαίους, μισοῦντας ὑπερηφανίαν"),
 ("18.22","great_escalation","כל הדבר הגדל יביאו אליך","ῥῆμα τὸ ὑπέρογκον"),
 ("18.22","small_local","כל הדבר הקטן ישפטו הם","κρινοῦσιν αὐτοί"),
 ("18.22","shared_burden","ונשאו אתך","συναντιλήμψονταί σοι"),
 ("18.23","divine_condition_variant","וצוך אלהים","κατισχύσει σε ὁ θεὸς"),
 ("18.24","counsel_adopted","וישמע משה לקול חתנו","ἤκουσεν δὲ Μωυσῆς"),
 ("18.25","selection","ויבחר משה אנשי חיל","ἐπέλεξεν Μωσῆς ἄνδρας δυνατοὺς"),
 ("18.26","hard_escalation","הדבר הקשה יביאון אל משה","πᾶν δὲ ῥῆμα ὑπέρογκον"),
 ("18.26","small_local_implemented","כל הדבר הקטן ישפוטו הם","ῥῆμα ἐλαφρὸν")]
EDGES=[
 ("Exod.16.15","John.6.31","manna and bread from heaven","Reported quotation uses scriptural bread language; possible Psalm 78:24 mediation; not exact single-verse quotation claim."),
 ("Exod.16.4","John.6.32","explicit reception","Jesus distinguishes Moses from Father as giver; Exodus 16:4 already attributes provision to YHWH."),
 ("Exod.16.15","John.6.35","typological development","Bread of life claim in John; do not insert it into Exodus candidate."),
 ("Exod.16.18","2Cor.8.15","explicit quotation","No excess/no shortage; 2Cor 8:12–14 applies it to present surplus and deficiency, not a claim about how manna was redistributed."),
 ("Exod.16.33","Heb.9.4","memorial jar reception","Golden jar matches Swete detail; Hebrew material unspecified; distinguish testimony wording and later ark reference.")]
FORMAL={
 "ordinary_daily":["16.4"],"sixth_double":["16.5","16.22"],"seventh_no_field":["16.25","16.26"],"sixth_and_seventh_supply":["16.22","16.29"],
 "sixth_carry_per_person":["16.22","16.23"],"daily_no_carry":["16.19"],"seventh_no_carry":["16.25","16.26"],"allocation_additive":["16.16"],
 "ordinary_spoiled":["16.20"],"sixth_preserved":["16.24"],"memorial_separate":["16.32","16.33","16.34"],
 "directed_tests_distinct":["16.4","17.2","17.7"],"tester_reverses":["16.4","17.2"],"tested_reverses":["16.4","17.7"],
 "raised_observation":["17.11"],"lowered_observation":["17.11"],"both_support":["17.12"],"one_support_not_both":["17.12"],
 "all_qualifications":["18.21"],"capability_alone_insufficient":["18.21"],"truth_without_integrity_insufficient":["18.21"],
 "appointment_requires_teaching":["18.20","18.21"],"appointment_requires_condition":["18.23"],"appointment_requires_qualification":["18.21"],
 "small_local":["18.22","18.26"],"great_counsel_escalates":["18.22"],"hard_implementation_escalates":["18.26"],
 "great_hard_distinct":["18.22","18.26"],"unresolved_escalates":["18.22","18.26"],
 "delegation_never_increases":["18.18","18.22"],"delegation_strict_with_local":["18.18","18.22"],"hard_cases_retained":["18.26"],"capacity_restored":["18.18","18.23"]}
def generate():
    expected=[f"{c}.{v}" for c,n in [(16,36),(17,16),(18,27)] for v in range(1,n+1)]
    hb=edition(rows(NAMES[0]),expected); gr=edition(rows(NAMES[1]),expected)
    rs=rows(NAMES[3])
    if [r["reference"] for r in rs]!=expected: raise ValueError("decision sequence mismatch")
    ds=[]
    for r in rs:
        ref=r["reference"]
        if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]: raise ValueError("bad decision "+ref)
        ds.append({"reference":"Exod."+ref,"status":r["status"],"candidate":r["candidate"],"basis_and_alternatives":r["basis_and_alternatives"],"hebrew":ev(ref,hb[ref]),"swete":ev(ref,gr[ref]),"candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
    controls=[]
    for ref,label,clause,greek in CONTROLS:
        if clause not in normalize(hb[ref]) or greek not in gr[ref]: raise ValueError("control anchor drift "+ref+" "+label+" | "+normalize(hb[ref]))
        controls.append({"reference":"Exod."+ref,"claim":label,"hebrew_clause_unpointed":clause,"swete_phrase":greek,"hebrew_witness_sha256":sha(hb[ref].encode()),"swete_witness_sha256":sha(gr[ref].encode())})
    nt={}
    for r in rows(NAMES[2]):
        ref=r["book"]+"."+r["chapter"]+"."+r["verse"]
        if ref in nt: raise ValueError("duplicate reception reference")
        nt[ref]=ev(ref,r["text"])
    if list(nt)!=[f"John.6.{v}" for v in range(30,36)]+[f"2Cor.8.{v}" for v in range(12,16)]+["Heb.9.4"]: raise ValueError("NT sequence")
    if "Ὁ τὸ πολὺ οὐκ ἐπλεόνασεν" not in nt["2Cor.8.15"]["text"] or "στάμνος χρυσῆ" not in nt["Heb.9.4"]["text"]: raise ValueError("NT anchor drift")
    edges=[{"source":a,"target":b,"relation":c,"scope":d} for a,b,c,d in EDGES if a[5:] in hb and b in nt]
    if len(edges)!=len(EDGES): raise ValueError("edge drift")
    formal=(ROOT/"formal/MannaSabbathDelegatedJudgment.lean").read_text(encoding="utf-8")
    if re.findall(r"^theorem (\w+)",formal,re.M)!=list(FORMAL): raise ValueError("formal surface drift")
    mapped=[{"theorem":k,"source_references":["Exod."+r for r in v],"scope":"defined model; source witnesses do not prove model assumptions","witnesses":[{"reference":r,"hebrew_sha256":sha(hb[r].encode()),"swete_sha256":sha(gr[r].encode())} for r in v]} for k,v in FORMAL.items()]
    return {"schema_version":1,"checkpoint":"061","base_checkpoint":"060","book":"Exodus","source_registry":"sources/exodus-manna-governance/registry.json",
      "source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},"alignment":"79 same native Exodus chapter/verse labels",
      "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"source_controls":len(controls),"nt_reception_rows":len(nt),"formal_theorems":len(mapped)},
      "release":"BLOCKED","human_approved":0,"prior_evidence_reuse":["ScriptureLean.Studies.Exodus.Manna","ScriptureLean.Studies.Exodus.MannaModels","ScriptureLean.Studies.Exodus.MannaData"],
      "source_controls":controls,"reception_edges":edges,"formal_mapping":mapped,"decisions":ds,"nt_reception_witnesses":list(nt.values())}
def render(d):
    lines=["# Judean Christian Scriptures — Exodus 16–18","","**Checkpoint 061 — Hebrew-primary translation candidate.**","","‡ marks a bounded open decision; Hebrew numbering and separately retained Swete readings.",""]
    last=None
    for row in d["decisions"]:
        _,c,v=row["reference"].split(".")
        if c!=last: lines.extend(["## Exodus "+c,""]); last=c
        lines.extend(["**"+v+("‡" if row["status"]=="O" else "")+"** "+row["candidate"],""])
    return "\n".join(lines)
def dump(x): return json.dumps(x,ensure_ascii=False,indent=2)+"\n"
def main():
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--check",action="store_true"); a=p.parse_args()
    d=generate()
    for path,content in {REGISTRY:dump(registry()),OUT:dump(d),DRAFT:render(d)}.items():
        if a.check:
            if path.read_text(encoding="utf-8")!=content: raise SystemExit("drift: "+str(path))
        else: path.write_text(content,encoding="utf-8")
    print(d["metrics"])
if __name__=="__main__": main()
