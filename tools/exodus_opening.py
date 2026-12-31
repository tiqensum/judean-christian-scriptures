"""Checkpoint 056: Hebrew-primary Exodus opening ledger and reproducible draft."""
import csv
import hashlib
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources/exodus-opening"
OUT = ROOT / "evidence/exodus-opening.json"
DRAFT = ROOT / "translation/exodus-01-03-candidate.md"
REGISTRY = SOURCE / "registry.json"
SOURCE_NAMES = ("OSHB-Exodus-01-03.tsv", "Swete-Exodus-01-03.tsv", "Nestle1904-ExodusOpening.tsv", "decisions.tsv")
PARENTS = {
 "OSHB-Exodus-01-03.tsv": ("Exodus.oshb.tsv", "cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd", "Westminster Leningrad Codex via Open Scriptures Hebrew Bible"),
 "Swete-Exodus-01-03.tsv": ("Swete-Exodus.tsv", "6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9", "H. B. Swete, The Old Testament in Greek"),
 "Nestle1904-ExodusOpening.tsv": ("Nestle1904-ExodusOpening.tsv", "9ca06cd3c930839238cb3cee60d98cf4ee861fc63fb63035b07b43400ad2e217", "Nestle 1904 Greek New Testament"),
}
def sha(data):
    return hashlib.sha256(data).hexdigest()
def tsv(name):
    with (SOURCE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))
def registry():
    entries=[]
    for filename, (parent, digest, edition) in PARENTS.items():
        entries.append({"path":f"sources/exodus-opening/{filename}",
                        "edition":edition, "parent_checkpoint":"ScriptureLean v0.73.0",
                        "parent_path":f"Corpus/ExodusFoundation/{parent}",
                        "parent_sha256":digest, "selection_sha256":sha((SOURCE/filename).read_bytes()),
                        "selection":"Hebrew-native Exodus 1–3" if filename!=SOURCE_NAMES[2] else "existing selected reception corpus, retained whole",
                        "role":"local corpus projection, not a new upstream collation"})
    return {"schema_version":1,"checkpoint":"056","sources":entries,
            "attribution":"Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb; Hebrew transcription public domain, OSHB annotations CC BY 4.0 (see ../oshb/LICENSE.md). Swete and Nestle 1904 editions are public domain; exact locally retained corpus projections."}
def generate():
    expected=[f"{c}.{v}" for c,n in [(1,22),(2,25),(3,22)] for v in range(1,n+1)]
    def edition(name):
        rows=tsv(name)
        refs=[r["chapter"]+"."+r["verse"] for r in rows]
        if refs!=expected: raise ValueError(f"unexpected native verse sequence in {name}")
        return dict(zip(refs, [r["text"] for r in rows]))
    hb=edition(SOURCE_NAMES[0]); gr=edition(SOURCE_NAMES[1])
    rows=tsv(SOURCE_NAMES[3])
    if [r["reference"] for r in rows]!=expected: raise ValueError("missing or duplicate translation decisions")
    decisions=[]
    for r in rows:
        ref=r["reference"]
        if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]:
            raise ValueError(f"invalid decision {ref}")
        decisions.append({"reference":"Exod."+ref,"status":r["status"],"candidate":r["candidate"],
                          "basis_and_alternatives":r["basis_and_alternatives"],
                          "hebrew":{"native_reference":ref,"text":hb[ref],"sha256":sha(hb[ref].encode())},
                          "swete":{"native_reference":ref,"text":gr[ref],"sha256":sha(gr[ref].encode())},
                          "candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
    reception=tsv(SOURCE_NAMES[2])
    return {"schema_version":1,"checkpoint":"056","base_checkpoint":"055","book":"Exodus",
            "source_registry":"sources/exodus-opening/registry.json",
            "source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in SOURCE_NAMES},
            "metrics":{"draft_verses":len(decisions),"reviewed":len(decisions),
                       "bounded_open":sum(d["status"]=="O" for d in decisions),
                       "hebrew_rows":len(hb),"greek_rows":len(gr),"nt_reception_rows":len(reception)},
            "release":"BLOCKED","human_approved":0,
            "existing_lean_reception_module":"ScriptureLean.Studies.Exodus.ExodusOpeningReception",
            "decisions":decisions,
            "nt_reception_witnesses":[{"reference":r["book"]+"."+r["chapter"]+"."+r["verse"],
                                       "text":r["text"],"sha256":sha(r["text"].encode())} for r in reception]}
def render(d):
    lines=["# Judean Christian Scriptures — Exodus 1–3", "",
           "**Checkpoint 056 — Hebrew-primary translation candidate.**",
           "", "‡ marks a bounded open decision; alternatives and witness distinctions are retained in the evidence ledger. All wording remains provisional.", ""]
    last=None
    for r in d["decisions"]:
        _,chapter,verse=r["reference"].split(".")
        if chapter!=last:
            lines.extend(["## Exodus "+chapter,""]); last=chapter
        lines.extend(["**"+verse+("‡" if r["status"]=="O" else "")+"** "+r["candidate"],""])
    return "\n".join(lines)
def dump(x): return json.dumps(x,ensure_ascii=False,indent=2)+"\n"
def main():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    d=generate()
    results={REGISTRY:dump(registry()), OUT:dump(d), DRAFT:render(d)}
    if args.check:
        for path, content in results.items():
            if path.read_text(encoding="utf-8") != content: raise SystemExit(f"drift: {path}")
    else:
        for path,content in results.items():
            path.write_text(content,encoding="utf-8")
    print(d["metrics"])
if __name__=="__main__": main()
