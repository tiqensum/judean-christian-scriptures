"""Checkpoint 058: native-label Exodus 7–9, separately retained witnesses."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-plagues"
OUT=ROOT/"evidence/exodus-plagues.json"
DRAFT=ROOT/"translation/exodus-07-09-candidate.md"
REGISTRY=SOURCE/"registry.json"
PRIOR=ROOT/"sources/exodus-first-audience"
NAMES=("OSHB-Exodus-07-09.tsv","Swete-Exodus-07-09.tsv","Nestle1904-ExodusPlagues.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible"),
 NAMES[1]:("Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek"),
 NAMES[2]:("Nestle1904-ExodusPlagues.tsv","32fd9e006f391d9ad43018bcc7b689c2e12a2148a0576782e398a2701dc13f3d","Nestle 1904 Greek New Testament")}
def sha(b): return hashlib.sha256(b).hexdigest()
def read_tsv(p):
    with p.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f,delimiter="\t"))
def rows(name): return read_tsv(SOURCE/name)
def normalize(s):
    return re.sub(r"\s+"," ","".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c)).replace("־"," ")).strip()
def align(ref):
    c,v=map(int,ref.split("."))
    if c==7 and v>=26: return f"8.{v-25}"
    if c==8: return f"8.{v+4}"
    return ref
# Hebrew root, grammatical subject, discourse mode, stem, normalized clause, Greek wording.
# 4:21 is reused, not retranslated or counted as a new verse.
TRACE=[
 ("4.21","chazaq","yhwh","prediction","piel","ואני אחזק את לבו","σκληρυνῶ"),
 ("7.3","qashah","yhwh","prediction","hiphil","ואני אקשה את לב פרעה","σκληρυνῶ"),
 ("7.13","chazaq","heart","narration","qal","ויחזק לב פרעה","κατίσχυσεν"),
 ("7.14","kabed","heart","reportedState","adjectival","כבד לב פרעה","Βεβάρηται"),
 ("7.22","chazaq","heart","narration","qal","ויחזק לב פרעה","ἐσκλήρυνεν"),
 ("8.11","kabed","pharaoh","narration","hiphil","והכבד את לבו","ἐβαρύνθη"),
 ("8.15","chazaq","heart","narration","qal","ויחזק לב פרעה","ἐσκληρύνθη"),
 ("8.28","kabed","pharaoh","narration","hiphil","ויכבד פרעה את לבו","ἐβάρυνεν"),
 ("9.7","kabed","heart","narration","qal","ויכבד לב פרעה","ἐβαρύνθη"),
 ("9.12","chazaq","yhwh","narration","piel","ויחזק יהוה את לב פרעה","ἐσκλήρυνεν"),
 ("9.34","kabed","pharaoh","narration","hiphil","ויכבד לבו הוא ועבדיו","ἐβάρυνεν"),
 ("9.35","chazaq","heart","narration","qal","ויחזק לב פרעה","ἐσκληρύνθη")]
def registry():
    return {"schema_version":1,"checkpoint":"058","sources":[
      {"path":"sources/exodus-plagues/"+n,"edition":edition,"parent_checkpoint":"ScriptureLean v0.75.0",
       "parent_path":"Corpus/ExodusFoundation/"+parent,"parent_sha256":digest,"selection_sha256":sha((SOURCE/n).read_bytes()),
       "selection":"native labels Exodus 7–9" if n!=NAMES[2] else "complete retained plague reception selection",
       "role":"local corpus projection, not independent upstream collation"} for n,(parent,digest,edition) in PARENTS.items()],
      "attribution":"Hebrew: original work of the Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def edition(rs,allowed):
    refs=[r["chapter"]+"."+r["verse"] for r in rs]
    if refs!=allowed: raise ValueError("unexpected native reference sequence")
    return dict(zip(refs,[r["text"] for r in rs]))
def evidence_text(ref,txt):
    return {"native_reference":ref,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
def generate():
    expected=[f"{c}.{v}" for c,n in [(7,29),(8,28),(9,35)] for v in range(1,n+1)]
    greek_expected=[f"{c}.{v}" for c,n in [(7,25),(8,32),(9,35)] for v in range(1,n+1)]
    hb=edition(rows(NAMES[0]),expected); gr=edition(rows(NAMES[1]),greek_expected)
    if [align(r) for r in expected]!=greek_expected: raise ValueError("nonbijective alignment")
    rs=rows(NAMES[3])
    if [r["reference"] for r in rs]!=expected: raise ValueError("decision sequence mismatch")
    ds=[]
    for r in rs:
        ref=r["reference"]; gre=align(ref)
        if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]: raise ValueError("bad decision "+ref)
        ds.append({"reference":"Exod."+ref,"status":r["status"],"candidate":r["candidate"],"basis_and_alternatives":r["basis_and_alternatives"],
            "hebrew":evidence_text(ref,hb[ref]),"swete":evidence_text(gre,gr[gre]),
            "candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
    oldh=next(r["text"] for r in read_tsv(PRIOR/"OSHB-Exodus-04-06.tsv") if (r["chapter"],r["verse"])==("4","21"))
    oldg=next(r["text"] for r in read_tsv(PRIOR/"Swete-Exodus-04-06.tsv") if (r["chapter"],r["verse"])==("4","21"))
    events=[]
    for ref,root,subject,mode,stem,clause,gword in TRACE:
        h,g=(oldh,oldg) if ref=="4.21" else (hb[ref],gr[align(ref)])
        if clause not in normalize(h) or gword not in g: raise ValueError("witness anchor drift "+ref)
        events.append({"reference":"Exod."+ref,"hebrew_root":root,"grammatical_subject":subject,"mode":mode,"stem":stem,
            "hebrew_clause_unpointed":clause,"hebrew_witness_sha256":sha(h.encode()),"swete_native_reference":align(ref),
            "swete_verb":gword,"swete_witness_sha256":sha(g.encode()),"source_checkpoint":"057" if ref=="4.21" else "058"})
    # Verify the formal trace has exactly the same classifications as the text ledger.
    formal=(ROOT/"formal/PlagueHardeningAgency.lean").read_text(encoding="utf-8")
    records=re.findall(r"⟨(\d+),(\d+),\.(\w+),\.(\w+),\.(\w+),\.(\w+)⟩",formal.split("def Event.reference")[0])
    if [(c+"."+v,r,s,m,t) for c,v,r,s,m,t in records]!=[x[:5] for x in TRACE]: raise ValueError("Lean trace divergence")
    reception=[]
    for r in rows(NAMES[2]):
        ref=r["book"]+"."+r["chapter"]+"."+r["verse"]
        scope={"Luke.11.20":"lexical echo: finger of God","Matt.12.28":"contextual parallel to Luke 11:20","Rev.8.7":"hail/fire/blood imagery correspondence","Rev.16.21":"hail imagery correspondence","Rev.16.11":"boils/pain and response comparison"}.get(ref,"forward or contextual plague imagery")
        reception.append({"reference":ref,"text":r["text"],"sha256":sha(r["text"].encode()),"scope":scope,"source_checkpoint":"058"})
    for r in read_tsv(PRIOR/"Nestle1904-ExodusFirstAudience.tsv"):
        ref=r["book"]+"."+r["chapter"]+"."+r["verse"]
        if ref in ("Rom.9.17","Rom.9.18","2Tim.3.8","2Tim.3.9"):
            reception.append({"reference":ref,"text":r["text"],"sha256":sha(r["text"].encode()),"scope":"quotation with variant wording" if ref=="Rom.9.17" else "contextual reception","source_checkpoint":"057"})
    if not {"Rom.9.17","Rom.9.18"}.issubset({r["reference"] for r in reception}): raise ValueError("missing Romans witnesses")
    edges=[
      {"source":"Exod.9.16","target":"Rom.9.17","relation":"explicit quotation with variant wording","scope":"Hebrew caused to stand; Swete preserved; Romans raised up"},
      {"source":"Exod.9.12","target":"Rom.9.18","relation":"contextual hardening reception","scope":"not a direct quotation; divine agency"},
      {"source":"Exod.7.3","target":"Rom.9.18","relation":"lexical correspondence","scope":"skleruno, future announcement versus reception"},
      {"source":"Exod.8.15","target":"Luke.11.20","relation":"lexical echo","scope":"finger of God; Greek native Exodus 8:19"},
      {"source":"Exod.8.15","target":"Matt.12.28","relation":"contextual synoptic comparison","scope":"Spirit of God wording; not an isolated lexical identity"},
      {"source":"Exod.9.23","target":"Rev.8.7","relation":"imagery correspondence","scope":"hail and fire, not identification of events"},
      {"source":"Exod.9.25","target":"Rev.16.21","relation":"imagery correspondence","scope":"hail"},
      {"source":"Exod.9.11","target":"Rev.16.11","relation":"contextual comparison","scope":"sores, response; no identity of events"}]
    return {"schema_version":1,"checkpoint":"058","base_checkpoint":"057","book":"Exodus","source_registry":"sources/exodus-plagues/registry.json",
      "source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},"alignment":"Hebrew 7:26–29 = Swete 8:1–4; Hebrew 8:v = Swete 8:v+4; otherwise same native labels",
      "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"shifted_labels":sum(align(r)!=r for r in expected),"hardening_trace_events":len(events),"nt_reception_rows":len(reception)},
      "release":"BLOCKED","human_approved":0,"prior_evidence_reuse":["evidence/exodus-first-audience.json","ScriptureLean.Studies.Exodus.FirstAudienceHebrew","ScriptureLean.Studies.Exodus.FirstAudienceReception","ScriptureLean.Studies.Exodus.PlaguesHebrew","ScriptureLean.Studies.Exodus.PlaguesReception"],
      "hardening_trace":events,"reception_edges":edges,"decisions":ds,"nt_reception_witnesses":reception}
def render(d):
    lines=["# Judean Christian Scriptures — Exodus 7–9","","**Checkpoint 058 — Hebrew-primary translation candidate.**","","‡ marks a bounded open decision; native Hebrew numbering used. Greek labels and alternatives are in the evidence ledger.",""]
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
