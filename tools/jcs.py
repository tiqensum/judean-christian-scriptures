#!/usr/bin/env python3
"""JCS offline source/translation validation; standard library only."""
import argparse, hashlib, html, json, pathlib, sys
import xml.etree.ElementTree as ET
if sys.flags.optimize:
    raise RuntimeError("Validation requires Python assertions enabled; do not run with -O")
ROOT = pathlib.Path(__file__).resolve().parents[1]
NS = {"o": "http://www.bibletechnologies.net/2003/OSIS/namespace"}
def read(p): return json.loads((ROOT/p).read_text(encoding="utf-8"))
def write(p, data): (ROOT/p).write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
def blobsha(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def verify_source():
    s = read("sources/registry.json")["sources"][0]
    b = (ROOT/s["local_path"]).read_bytes()
    assert blobsha(b)==s["git_blob_sha1"]=="09ac9cab0a47c5fae8d747c2868f1cf50d6d1131", "pinned source blob mismatch"
    assert hashlib.sha256(b).hexdigest()==s["sha256"], "source SHA-256 mismatch"
    assert blobsha((ROOT/s["license_path"]).read_bytes())==s["license_git_blob_sha1"], "license blob mismatch"
    return s
def corpus():
    s=verify_source()
    doc=ET.parse(ROOT/s["local_path"])
    out={}
    for v in doc.findall(".//o:verse",NS):
        ref=v.attrib["osisID"]
        assert ref not in out, "duplicate verse"
        # Only direct main-text words belong to this stream: notes and variants are separate.
        tokens=[{"id":w.get("id"),"raw":w.text or "", "display":(w.text or "").replace("/",""),"lemma":w.get("lemma"),"morph":w.get("morph")} for w in v.findall("o:w",NS)]
        notes=[ET.tostring(n,encoding="unicode") for n in v.findall("o:note",NS)]
        out[ref]={"source_id":s["id"],"source_blob_sha1":s["git_blob_sha1"],"tokens":tokens,"source_note_count":len(notes),"source_notes_xml":notes}
    assert len(out)==1533, "Genesis verse coverage"
    assert len({k.split(".")[1] for k in out})==50
    ids=[t["id"] for v in out.values() for t in v["tokens"]]
    assert all(ids) and len(set(ids))==len(ids), "token identity collision or absent id"
    return out
def ingest():
    c=corpus()
    # Retain the exact XML rather than duplicating a derived entire-book translation corpus.
    stats={"chapters":50,"verses":len(c),"main_text_tokens":sum(len(v["tokens"]) for v in c.values()),"source_note_count":sum(v["source_note_count"] for v in c.values()),"source_blob_sha1":next(iter(c.values()))["source_blob_sha1"]}
    write("evidence/corpus-receipt.json",stats)
    print(json.dumps(stats))
    return c

def chapter_paths():
    return sorted((ROOT/"translation").glob("genesis-*.json"))
def drafts_for(chapter):
    return read(f"translation/genesis-{chapter:02d}.json")["verses"]
def ledger_path(chapter):
    return f"evidence/genesis-{chapter:02d}-ledger.json"
def make_ledger(c, chapter):
    drafts=drafts_for(chapter)
    records=[]
    for ref,rendering,note,alts in drafts:
        v=c[ref]
        records.append({
            "verse":ref,"source_id":v["source_id"],"source_blob_sha1":v["source_blob_sha1"],
            "source_token_ids":[t["id"] for t in v["tokens"]],
            "scope":"whole verse only; no word-to-English alignment yet",
            "candidate_sha256":digest(rendering),
            "candidate":rendering,
            "model":{"status":"draft","origin":"AI-assisted preliminary rendering","hypothesis":note,"alternatives":alts},
            "probe":{"state":"pending","tests":["verify morphology against source tokens","test syntax within passage","compare lexical occurrences in Hebrew corpus","collate relevant textual witnesses"]},
            "repair":{"state":"not yet performed","history":[]},
            "verify":{"state":"blocked","independent_human_review":None,"variant_review":None,"approval":None}
        })
    write(ledger_path(chapter),{"schema_version":1,"records":records})
    return records

def validate(c=None):
    c=c or corpus()
    chapters=[read(p.relative_to(ROOT))["chapter"] for p in chapter_paths()]
    assert chapters and chapters==list(range(1,max(chapters)+1)), "chapters must be contiguous and unique"
    all_records=[]
    for chapter in chapters:
        drafts=drafts_for(chapter)
        records=read(ledger_path(chapter))["records"]
        required=[ref for ref in c if ref.startswith(f"Gen.{chapter}.")]
        assert [v[0] for v in drafts]==required, f"missing/duplicate/out-of-order chapter {chapter} drafts"
        assert [r["verse"] for r in records]==required, f"missing/duplicate ledger chapter {chapter}"
        for d,r in zip(drafts,records):
            ref, candidate, note, alts=d
            assert c[ref]["source_blob_sha1"]==r["source_blob_sha1"]
            assert c[ref]["source_id"]==r["source_id"]
            assert [t["id"] for t in c[ref]["tokens"]]==r["source_token_ids"]
            assert candidate==r["candidate"] and digest(candidate)==r["candidate_sha256"]
            assert r["model"]["hypothesis"]==note and r["model"]["alternatives"]==alts
            assert r["model"]["status"] in {"draft","linguistic_review","variant_review","approved"}
            assert r["probe"]["tests"] and r["repair"]["history"] is not None
            assert r["verify"]["state"] in {"blocked","pending","verified"}
        all_records.extend(records)
    print(f"Validated {len(all_records)} draft records across {len(chapters)} chapters; {len(c)} source verses; not a scholarly approval.")
    return all_records

def release_errors(records):
    errors=[]
    for r in records:
        v=r["verify"]; review=v.get("independent_human_review") or {}; variants=v.get("variant_review") or {}; approval=v.get("approval") or {}
        required_hash=r["candidate_sha256"]
        # Mechanical fail-closed checks only; external identities/claims are not authenticated by this script.
        checks=[
            r["model"]["status"]=="approved" and v["state"]=="verified",
            bool(review.get("reviewer_id") and review.get("evidence_locators") and review.get("reasoning") and review.get("candidate_sha256")==required_hash and review.get("source_blob_sha1")==r["source_blob_sha1"] and review.get("independent") is True),
            bool(variants.get("witnesses") and variants.get("reasoning") and variants.get("complete") is True and variants.get("candidate_sha256")==required_hash),
            bool(approval.get("reviewer_id") and approval.get("candidate_sha256")==required_hash and approval.get("source_blob_sha1")==r["source_blob_sha1"] and approval.get("approved") is True)
        ]
        if not all(checks): errors.append(r["verse"])
    return errors

def render():
    c=corpus(); records=validate(c)
    esc=lambda s:html.escape(str(s))
    blocks=[]
    previous_chapter=None
    for r in records:
        chapter=r["verse"].split(".")[1]
        if chapter!=previous_chapter:
            blocks.append(f'<h1 class="chapter" id="chapter-{chapter}">Genesis {chapter}</h1>')
            previous_chapter=chapter
        v=c[r["verse"]]
        words=" ".join(f'<span class="token" title="{esc(t["lemma"])} / {esc(t["morph"])}">{esc(t["display"])}</span>' for t in v["tokens"])
        details="".join(f'<tr><td dir="rtl">{esc(t["display"])}</td><td>{esc(t["id"])}</td><td>{esc(t["lemma"])}</td><td>{esc(t["morph"])}</td></tr>' for t in v["tokens"])
        alts="".join(f"<li>{esc(a)}</li>" for a in r["model"]["alternatives"])
        alt_html=f"<ul>{alts}</ul>" if alts else ""
        blocks.append(f'<article id="{r["verse"]}"><h2>{r["verse"].replace("Gen.","Genesis ").replace(".",":")} <small>Draft · unreviewed</small></h2><div class="he" dir="rtl" lang="he">{words}</div><p class="en">{esc(r["candidate"])}</p><details><summary>Evidence, morphology and open questions</summary><p>{esc(r["model"]["hypothesis"])}</p>{alt_html}<p>Verse-level anchor only; no English word alignment. Source notes: {v["source_note_count"]}. Manuscript collation and human review pending.</p><table><thead><tr><th>Hebrew</th><th>Token ID</th><th>Lemma code</th><th>Morphology code</th></tr></thead><tbody>{details}</tbody></table></details></article>')
    content='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Judean Christian Scriptures — Genesis</title><style>
    :root{color-scheme:light;--ink:#20252a;--muted:#535d62;--paper:#faf8f1;--rule:#dedbd3;--accent:#345c59}*{box-sizing:border-box}body{background:var(--paper);color:var(--ink);font-family:system-ui,sans-serif;margin:0}main{max-width:850px;margin:auto;padding:36px 22px}header{border-bottom:2px solid var(--accent);padding-bottom:20px}h1{font:2.6rem Georgia,serif;margin:.3em 0}.lede,p{line-height:1.55}.tag{font-weight:700;color:var(--accent)}h2{font-size:1.15rem;display:flex;gap:12px;align-items:baseline}small{font-weight:400;color:var(--muted)}.chapter{margin-top:40px;padding-bottom:9px;border-bottom:1px solid var(--accent)}article{border-bottom:1px solid var(--rule);padding:15px 0 22px}.he{font-family:Georgia,"Times New Roman",serif;font-size:1.8rem;line-height:2;text-align:right}.token{white-space:nowrap}.en{font:1.22rem/1.5 Georgia,serif}summary{cursor:pointer;color:var(--accent);font-weight:650}table{width:100%;border-collapse:collapse;font-size:.85rem;overflow-wrap:anywhere}td,th{border-top:1px solid var(--rule);padding:6px;text-align:left}footer{font-size:.85rem;color:var(--muted);margin-top:30px}a{color:var(--accent)}details{padding:5px 0}header nav{display:flex;gap:8px;flex-wrap:wrap}nav a{padding:3px 7px;border:1px solid var(--rule);text-decoration:none;border-radius:4px}
    </style><main><header><div class="tag">TIQEN · OPEN SCRIPTURE</div><h1>Genesis — working draft</h1><p class="lede">First-pass Hebrew translation candidates. All displayed verses remain unapproved; this preview is not a published Bible edition.</p><nav>'''+ " ".join(f'<a href="#chapter-{i}">Chapter {i}</a>' for i in sorted({int(r["verse"].split(".")[1]) for r in records}))+'''</nav></header>'''+ "\n".join(blocks)+'''<footer>Hebrew source and morphological data: Original work of the Open Scriptures Hebrew Bible available at <a href="https://github.com/openscriptures/morphhb">https://github.com/openscriptures/morphhb</a>. WLC public domain; OSHB annotations CC BY 4.0; original draft CC BY 4.0. Source words are grouped by verse; this is not a word-to-word English interlinear.</footer></main></html>'''
    (ROOT/"genesis-pilot.html").write_text(content,encoding="utf-8")
    print("Rendered genesis-pilot.html")

def main():
    p=argparse.ArgumentParser();p.add_argument("command",choices=["ingest","bootstrap-ledger","validate","render","release-check"]);a=p.parse_args()
    if a.command=="ingest": ingest()
    elif a.command=="bootstrap-ledger":
        c=corpus()
        created=0
        for path in chapter_paths():
            chapter=read(path.relative_to(ROOT))["chapter"]
            if (ROOT/ledger_path(chapter)).exists():
                continue
            make_ledger(c, chapter);created+=1
        if not created: p.error("all ledgers already exist; update via reviewed revision rather than overwrite")
    elif a.command=="validate": validate()
    elif a.command=="render": render()
    elif a.command=="release-check":
        errors=release_errors(validate())
        if errors:
            print("BLOCKED: unapproved or incomplete evidence:", ", ".join(errors),file=sys.stderr)
            return 1
        print("Mechanical check passed. External human authentication still required.")
    return 0
if __name__=="__main__": sys.exit(main())
