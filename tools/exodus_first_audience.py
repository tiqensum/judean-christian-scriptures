"""Checkpoint 057, Hebrew-native Exodus 4–6; retained witness projections."""
import csv, hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-first-audience"
OUT=ROOT/"evidence/exodus-first-audience.json"
DRAFT=ROOT/"translation/exodus-04-06-candidate.md"
REGISTRY=SOURCE/"registry.json"
SOURCE_NAMES=("OSHB-Exodus-04-06.tsv","Swete-Exodus-04-06.tsv","Nestle1904-ExodusFirstAudience.tsv","decisions.tsv")
PARENTS={
 SOURCE_NAMES[0]:("Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible"),
 SOURCE_NAMES[1]:("Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek"),
 SOURCE_NAMES[2]:("Nestle1904-ExodusFirstAudience.tsv","bafa1ba9f80392b6a5d8fc32bc6f7f83eab67d28f503bb8395274d3f59fdc66b","Nestle 1904 Greek New Testament")}
ABSENT_SWETE={"4.26"}
def sha(data): return hashlib.sha256(data).hexdigest()
def tsv(name):
    with (SOURCE/name).open(encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f,delimiter="\t"))
def registry():
    return {"schema_version":1,"checkpoint":"057","sources":[
      {"path":"sources/exodus-first-audience/"+filename,"edition":edition,
       "parent_checkpoint":"ScriptureLean v0.74.0","parent_path":"Corpus/ExodusFoundation/"+parent,
       "parent_sha256":digest,"selection_sha256":sha((SOURCE/filename).read_bytes()),
       "selection":"native labels Exodus 4–6" if filename!=SOURCE_NAMES[2] else "complete previously retained first-audience reception selection; later passages marked forward context",
       "role":"local corpus projection, not an independent upstream collation"}
      for filename,(parent,digest,edition) in PARENTS.items()],
      "attribution":"Hebrew: original work of the Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def generate():
    expected=[f"{c}.{v}" for c,n in [(4,31),(5,23),(6,30)] for v in range(1,n+1)]
    def edition(name,allowed):
        rows=tsv(name)
        refs=[r["chapter"]+"."+r["verse"] for r in rows]
        if refs!=allowed: raise ValueError(f"unexpected sequence in {name}")
        return dict(zip(refs,[r["text"] for r in rows]))
    hb=edition(SOURCE_NAMES[0],expected)
    gr=edition(SOURCE_NAMES[1],[r for r in expected if r not in ABSENT_SWETE])
    rows=tsv(SOURCE_NAMES[3])
    if [r["reference"] for r in rows]!=expected: raise ValueError("decision sequence mismatch")
    ds=[]
    for r in rows:
        ref=r["reference"]
        if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]: raise ValueError(f"bad decision {ref}")
        if ref in ABSENT_SWETE and r["status"]!="O": raise ValueError("unmarked witness gap")
        gr_entry={"native_reference":ref,"text":gr[ref],"sha256":sha(gr[ref].encode()),"status":"PRESENT"} if ref in gr else {"native_reference":ref,"status":"NATIVE_LABEL_ABSENT","text":None,"sha256":None}
        ds.append({"reference":"Exod."+ref,"status":r["status"],"candidate":r["candidate"],
        "basis_and_alternatives":r["basis_and_alternatives"],"hebrew":{"native_reference":ref,"text":hb[ref],"sha256":sha(hb[ref].encode())},
        "swete":gr_entry,"candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
    reception=[{"reference":r["book"]+"."+r["chapter"]+"."+r["verse"],"text":r["text"],"sha256":sha(r["text"].encode()),
               "scope":"current lexical correspondence" if (r["book"],r["chapter"],r["verse"])==("Acts","13","17") else "forward context; not a direct quotation of Exodus 4–6"} for r in tsv(SOURCE_NAMES[2])]
    return {"schema_version":1,"checkpoint":"057","base_checkpoint":"056","book":"Exodus",
            "source_registry":"sources/exodus-first-audience/registry.json",
            "source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in SOURCE_NAMES},
            "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),
                       "hebrew_rows":len(hb),"greek_rows":len(gr),"greek_native_labels_absent":len(ABSENT_SWETE),"nt_reception_rows":len(reception)},
            "release":"BLOCKED","human_approved":0,
            "prior_evidence_reuse":["evidence/exodus-opening.json","ScriptureLean.Studies.Exodus.OpeningHebrew","ScriptureLean.Studies.Exodus.FirstAudienceHebrew","ScriptureLean.Studies.Exodus.ExodusOpeningReception","ScriptureLean.Studies.Exodus.FirstAudienceReception"],
            "reception_edges":[
              {"source":"Exod.6.1","target":"Acts.13.17","relation":"wording correspondence with Swete","scope":"high arm"},
              {"source":"Exod.6.6","target":"Acts.13.17","relation":"wording correspondence with Swete","scope":"high arm"},
              {"source":"Exod.5.22","target":"Acts.7.34","relation":"lexical correspondence","target_witness":"056"},
              {"source":"Exod.5.23","target":"Acts.7.34","relation":"lexical correspondence","target_witness":"056"},
              {"source":"Exod.6.5","target":"Acts.7.34","relation":"wording correspondence with Swete","target_witness":"056"},
              {"source":"Exod.4.21","target":"Rom.9.18","relation":"contextual comparison","scope":"hardening vocabulary; later Exod.7.3 is a lexical correspondence, not a direct quote"},
              {"source":"Exod.4.22","target":"Matt.2.15","relation":"contextual comparison","target_witness":"056","scope":"Israel sonship; Matthew explicitly quotes Hos.11.1, not Exod.4.22"}],
            "decisions":ds,"nt_reception_witnesses":reception}
def render(d):
    lines=["# Judean Christian Scriptures — Exodus 4–6","","**Checkpoint 057 — Hebrew-primary translation candidate.**","","‡ marks a bounded open decision; alternatives and witness differences remain in the evidence ledger.",""]
    last=None
    for row in d["decisions"]:
        _,chapter,verse=row["reference"].split(".")
        if chapter!=last:
            lines.extend(["## Exodus "+chapter,""]); last=chapter
        lines.extend(["**"+verse+("‡" if row["status"]=="O" else "")+"** "+row["candidate"],""])
    return "\n".join(lines)
def dump(x): return json.dumps(x,ensure_ascii=False,indent=2)+"\n"
def main():
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--check",action="store_true"); args=p.parse_args()
    d=generate()
    for path,content in {REGISTRY:dump(registry()),OUT:dump(d),DRAFT:render(d)}.items():
        if args.check:
            if path.read_text(encoding="utf-8")!=content: raise SystemExit(f"drift: {path}")
        else: path.write_text(content,encoding="utf-8")
    print(d["metrics"])
if __name__=="__main__": main()
