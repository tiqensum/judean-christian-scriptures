#!/usr/bin/env python3
"""Verify source anchors and the typed promise dependency graph. No theology gate."""
import csv,hashlib,re,xml.etree.ElementTree as ET
import jcs
ROOT=jcs.ROOT
def sha(p):
    return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def make():
    reg=jcs.read("sources/promises/registry.json")
    for p,h in reg["local_sha256"].items():
        assert sha(p)==h, f"source changed: {p}"
    c=jcs.corpus()
    verses=ET.parse(ROOT/"sources/promises/hebrew-selected.xml").findall(".//o:verse",jcs.NS)
    heb={v.attrib["osisID"]:v for v in verses}
    assert len(verses)==len(heb)==224
    assert set(heb)=={r for b in reg["hebrew"]["books"] for r in b["verses"]}
    nt=dict(l.split(" ",1) for l in (ROOT/"sources/promises/greek-selected.txt").read_text(encoding="utf-8").splitlines())
    assert len(nt)==385 and set(nt)==set(reg["greek_nt"]["selected"]) and not reg["greek_nt"]["missing"]
    with (ROOT/"sources/promises/old-greek-selected.tsv").open(encoding="utf-8") as f:
        old={f"og:{r['book']}.{r['chapter']}.{r['verse']}":r["text"] for r in csv.DictReader(f,delimiter="\t")}
    assert len(old)==264 and set(old)=={f"og:{b['book']}.{r}" for b in reg["old_greek"]["books"] for r in b["selected"]}
    assert not any(b["missing"] for b in reg["old_greek"]["books"])
    def locate(ref):
        if ref in c:
            return {"ref":ref,"witness":"oshb-genesis","token_ids":[t["id"] for t in c[ref]["tokens"]]}
        if ref in heb:
            return {"ref":ref,"witness":"oshb-promises","token_ids":[w.get("id") for w in heb[ref].findall("o:w",jcs.NS)]}
        if ref in old:
            return {"ref":ref,"witness":"swete-openlxx","text_sha256":jcs.digest(old[ref])}
        assert ref in nt, f"absent reference: {ref}"
        return {"ref":ref,"witness":"nestle1904-verse-format","text_sha256":jcs.digest(nt[ref])}
    g=jcs.read("evidence/promise-structure.json")
    nodes={n["id"]:n for n in g["nodes"]}
    assert len(nodes)==len(g["nodes"])==10
    assert len({r["id"] for r in g["relations"]})==len(g["relations"])==15
    dep={k:set() for k in nodes}
    for r in g["relations"]:
        assert r["from"] in nodes and r["to"] in nodes and r["refs"] and r["boundary"]
        assert r["type"] in {"direct_hebrew","explicit_reception","scope_distinction","hypothesis_bridge"}
        dep[r["to"]].add(r["from"])
    # Acyclic relationship graph: foundations first and synthesis last.
    ranked=[]
    while dep:
        ready=sorted(k for k,v in dep.items() if not v)
        assert ready, "dependency cycle"
        ranked.extend(ready)
        for k in ready: del dep[k]
        for v in dep.values(): v.difference_update(ready)
    lean=jcs.read("evidence/promise-lean-receipt.json")
    assert sha(lean["module"])==lean["sha256"] and lean["exit_code"]==0
    code=(ROOT/lean["module"]).read_text(encoding="utf-8")
    assert not re.search(r"\b(sorry|admit|unsafe|axiom)\b",re.sub(r"/-.*?-/", "",code,flags=re.S))
    assert len(re.findall(r"^theorem ",code,re.M))==lean["theorem_count"]
    assert all(not v for v in lean["inspected_axioms"].values())
    assert g["unresolved"] and "no publication approval" in g["status"]
    bound=lambda rows:[dict(x,anchors=[locate(ref) for ref in x["refs"]]) for x in rows]
    return {"seed_ids":g["seed_ids"],"status":g["status"],"source_hashes":reg["local_sha256"],"genesis_source_blob":jcs.verify_source()["git_blob_sha1"],"counts":{"hebrew_selected_verses":len(heb),"old_greek_selected_verses":len(old),"greek_nt_selected_verses":len(nt),"nodes":len(nodes),"relations":len(g["relations"])},"dependency_order":ranked,"nodes":bound(g["nodes"]),"relations":bound(g["relations"]),"unresolved":g["unresolved"],"lean_receipt_sha256":sha("evidence/promise-lean-receipt.json")}
if __name__=="__main__":
    d=make();jcs.write("evidence/promise-structure-receipt.json",d);print(d["counts"])
