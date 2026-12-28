#!/usr/bin/env python3
"""Bind scoped life/death study assertions to reproducible source anchors, not theological proof."""
import csv, hashlib, re, unicodedata, xml.etree.ElementTree as ET
import jcs
ROOT=jcs.ROOT
def sha(p): return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def make():
    reg=jcs.read("sources/anthropology/registry.json")
    for p,h in reg["local_sha256"].items():
        assert sha(p)==h, f"source changed: {p}"
    c=jcs.corpus()
    heb=ET.parse(ROOT/"sources/anthropology/hebrew-selected.xml").findall(".//o:verse",jcs.NS)
    selected={v.attrib["osisID"]:v for v in heb}
    assert len(heb)==len(selected)==98
    assert set(selected)=={r for b in reg["hebrew"]["books"] for r in b["verses"]}
    greek={}
    for line in (ROOT/"sources/anthropology/greek-selected.txt").read_text(encoding="utf-8").splitlines():
        key,txt=line.split(" ",1)
        assert re.fullmatch(r"\d\d\.\d\d\.\d\d",key) and key not in greek
        greek[key]=txt
    assert len(greek)==299
    assert set(reg["greek"]["selection"])-set(greek)==set(reg["greek"]["missing"])=={"02.09.44","02.09.46"}
    with (ROOT/"sources/anthropology/old-greek-selected.tsv").open(encoding="utf-8") as f:
        old=list(csv.DictReader(f,delimiter="\t"))
    assert {r["ref"] for r in old}==set(reg["old_greek"]["rows"])
    def norm(txt):
        return "".join(ch for ch in unicodedata.normalize("NFD",txt.lower()) if unicodedata.category(ch)!="Mn")
    today_lines=(ROOT/"sources/anthropology/luke-acts-today.txt").read_text(encoding="utf-8").splitlines()
    assert len(today_lines)==20 and all("σημερον" in norm(l) and l[:2] in ("03","05") for l in today_lines)
    with (ROOT/"sources/anthropology/gospels-amen-say.tsv").open(encoding="utf-8") as f:
        amen=list(csv.DictReader(f,delimiter="\t"))
    assert len(amen)==77 and all("αμην" in norm(r["text"]) and "λεγω" in norm(r["text"]) for r in amen)
    both=[r["ref"] for r in amen if "σημερον" in norm(r["text"])]
    assert both==["02.14.30","03.23.43"]
    inverted=[r["ref"] for r in amen if "αμην σοι λεγω" in norm(r["text"])]
    assert inverted==["03.23.43"]
    th=ET.parse(ROOT/"sources/anthropology/deut-today.xml").findall(".//o:verse",jcs.NS)
    assert [v.attrib["osisID"] for v in th]==reg["today_probe"]["hebrew_deuteronomy"]["references"]
    assert "αναγγελλω σοι σημερον οτι" in norm((ROOT/"sources/anthropology/swete-deut-today.tsv").read_text(encoding="utf-8"))
    today_probe={"gospel_lexical_candidates":len(amen),"luke_acts_today_rows":len(today_lines),"amen_and_say_and_today":both,"recipient_before_verb_contiguous_formula":inverted,"deuteronomy_controls":len(th),"status":"both attachment readings retained; no doctrinal punctuation rule"}
    def locate(ref):
        if ref in c:
            return {"ref":ref,"witness":"oshb-genesis","token_ids":[t["id"] for t in c[ref]["tokens"]]}
        if ref in selected:
            return {"ref":ref,"witness":"oshb-selected","token_ids":[w.get("id") for w in selected[ref].findall("o:w",jcs.NS)]}
        assert ref in greek, f"missing claim anchor {ref}"
        return {"ref":ref,"witness":"nestle1904-verse-format","text_sha256":jcs.digest(greek[ref])}
    claims=jcs.read("evidence/anthropology-claims.json")["claims"]
    assert len({x["id"] for x in claims})==len(claims)
    assert all(x["falsifier"] and x["status"] in {"preferred_scoped_translation","preferred_explanatory_model","bounded_open"} for x in claims)
    bound=[dict(x,anchors=[locate(ref) for ref in x["refs"]]) for x in claims]
    # The proof is a separate conditional model; the receipt binds the locally
    # recorded successful run to the exact checked module bytes.
    lean=jcs.read("evidence/anthropology-lean-receipt.json")
    assert sha(lean["module"])==lean["sha256"] and lean["exit_code"]==0
    code=(ROOT/lean["module"]).read_text(encoding="utf-8")
    assert not re.search(r"\b(sorry|admit|unsafe|axiom)\b",code)
    assert len(re.findall(r"^theorem ",code,re.M))==lean["theorem_count"]
    assert all(not v for v in lean["inspected_axioms"].values())
    drafts={row[0]:row[1] for i in (2,3,5) for row in jcs.drafts_for(i)}
    governed=["Gen.2.7","Gen.2.17","Gen.3.19","Gen.3.22","Gen.3.24","Gen.5.5"]
    assert "became a living being" in drafts["Gen.2.7"] and "surely die" in drafts["Gen.2.17"]
    assert "to dust you shall return" in drafts["Gen.3.19"] and "live forever" in drafts["Gen.3.22"]
    return {"seed_id":"GEN-LIFE-002","scope":"Selected source corpus, not exhaustive canonical scan or independent manuscript collation", "status":"draft; unresolved boundaries retained; no publication approval","genesis_source_blob":jcs.verify_source()["git_blob_sha1"],"source_hashes":reg["local_sha256"],"claims":bound,"counts":{"hebrew_selected_verses":len(selected),"greek_selected_verses":len(greek),"old_greek_rows":len(old),"claims":len(bound)},"governed_candidates":{ref:jcs.digest(drafts[ref]) for ref in governed},"today_probe":today_probe,"lean_receipt_sha256":sha("evidence/anthropology-lean-receipt.json")}
if __name__=="__main__":
    d=make(); jcs.write("evidence/anthropology-study-receipt.json",d); print(d["counts"])
