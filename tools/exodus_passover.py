"""Checkpoint 059: Exodus 10–12, Hebrew-native labels, source and model anchors."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-passover"
OUT=ROOT/"evidence/exodus-passover.json"
DRAFT=ROOT/"translation/exodus-10-12-candidate.md"
REGISTRY=SOURCE/"registry.json"
PRIOR=ROOT/"sources/exodus-plagues"
NAMES=("OSHB-Exodus-10-12.tsv","Swete-Exodus-10-12.tsv","Nestle1904-ExodusPassover.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible"),
 NAMES[1]:("Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek"),
 NAMES[2]:("Nestle1904-ExodusSea.tsv","7e02efaee28bc65d56cf87dbb9f82ee0915515b6774dbeb182b9d0dab73e1eb5","Nestle 1904 Greek New Testament")}
def sha(b): return hashlib.sha256(b).hexdigest()
def read_tsv(p):
    with p.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f,delimiter="\t"))
def rows(name): return read_tsv(SOURCE/name)
def normalize(s):
    return re.sub(r"\s+"," ","".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c)).replace("־"," ")).strip()
def registry():
    return {"schema_version":1,"checkpoint":"059","sources":[
      {"path":"sources/exodus-passover/"+n,"edition":edition,"parent_checkpoint":"ScriptureLean v0.76.0",
       "parent_path":"Corpus/ExodusFoundation/"+parent,"parent_sha256":digest,"selection_sha256":sha((SOURCE/n).read_bytes()),
       "selection":"native labels Exodus 10–12" if n!=NAMES[2] else "15 selected retained ExodusSea rows: Luke 2:22–24, John 19:32–37, 1 Cor 5:7–8, Gal 3:16–18, Heb 11:28",
       "role":"local corpus projection, not independent upstream collation"} for n,(parent,digest,edition) in PARENTS.items()],
      "attribution":"Hebrew: original work of the Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def edition(rs,allowed=None):
    refs=[r["chapter"]+"."+r["verse"] for r in rs]
    if allowed is not None and refs!=allowed: raise ValueError("unexpected native reference sequence")
    return dict(zip(refs,[r["text"] for r in rs]))
def ev(ref,txt): return {"native_reference":ref,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
TRACE=[
 ("9.12","chazaq","yhwh","narrated","pharaohHeart","ויחזק יהוה את לב פרעה","ἐσκλήρυνεν"),
 ("9.34","kabed","pharaoh","narrated","pharaohHeartServantsAppended","ויכבד לבו הוא ועבדיו","ἐβάρυνεν"),
 ("10.1","kabed","yhwh","retrospective","pharaohAndServants","אני הכבדתי את לבו ואת לב עבדיו","ἐσκλήρυνα"),
 ("10.20","chazaq","yhwh","narrated","pharaohHeart","ויחזק יהוה את לב פרעה","ἐσκλήρυνεν"),
 ("10.27","chazaq","yhwh","narrated","pharaohHeart","ויחזק יהוה את לב פרעה","ἐσκλήρυνεν"),
 ("11.10","chazaq","yhwh","summary","pharaohHeart","ויחזק יהוה את לב פרעה","ἐσκλήρυνεν")]
# Each claim binds the relevant exact unpointed Hebrew clause, plus Greek
# wording when that comparison is diagnostic. Translation alternatives are separate.
CONTROLS=[
 ("10.7","servants_protest","ויאמרו עבדי פרעה אליו","οἱ θεράποντες Φαραὼ"),
 ("10.9","whole_family_and_flocks","בבנינו ובבנותנו בצאננו ובבקרנו",""),
 ("10.11","men_only_offer","לכו נא הגברים",""),
 ("10.13","directional_ruach","רוח קדים","ἄνεμον νότον"),
 ("10.19","sea_wind","רוח ים","ἄνεμον ἀπὸ θαλάσσης"),
 ("10.19","sea_name","ימה סוף","ἐρυθρὰν θάλασσαν"),
 ("10.16","confession","חטאתי ליהוה אלהיכם ולכם",""),
 ("10.24","livestock_withheld","רק צאנכם ובקרכם יצג",""),
 ("10.26","not_one_hoof","לא תשאר פרסה",""),
 ("11.5","announced_firstborn_range","בכור השפחה אשר אחר הרחים",""),
 ("12.4","counted_persons","במכסת נפשת","ἀριθμὸν ψυχῶν"),
 ("12.5","flock_species","מן הכבשים ומן העזים","ἀπὸ τῶν ἀρνῶν καὶ τῶν ἐρίφων"),
 ("12.6","time_expression","בין הערבים","πρὸς ἑσπέραν"),
 ("12.13","blood_sign","הדם לכם לאת","τὸ αἷμα ὑμῖν ἐν σημείῳ"),
 ("12.13","pasach_shelter","ופסחתי עלכם","σκεπάσω ὑμᾶς"),
 ("12.15","person_cut_off","ונכרתה הנפש ההוא","ἡ ψυχὴ ἐκείνη"),
 ("12.16","food_for_person","לכל נפש","πάσῃ ψυχῇ"),
 ("12.19","native_sojourner_sanction","בגר ובאזרח הארץ",""),
 ("12.22","remain_indoors","לא תצאו איש מפתח ביתו עד בקר",""),
 ("12.23","withheld_permission","ולא יתן המשחית לבא אל בתיכם לנגף","οὐκ ἀφήσει τὸν ὀλεθρεύοντα"),
 ("12.27","sacrifice_and_rescue","זבח פסח הוא ליהוה","Θυσία τὸ πάσχα"),
 ("12.29","reported_firstborn_range","בכור השבי אשר בבית הבור",""),
 ("12.32","final_livestock_grant","גם צאנכם גם בקרכם קחו",""),
 ("12.38","mixed_company","ערב רב","ἐπίμικτος πολὺς"),
 ("12.40","duration_scope_numbers","במצרים שלשים שנה וארבע מאות שנה","ἐν γῇ Αἰγύπτῳ καὶ ἐν γῇ Χανάαν ἔτη τετρακόσια τριάκοντα πέντε"),
 ("12.41","duration_repeated","שלשים שנה וארבע מאות שנה","τετρακόσια τριάκοντα πέντε"),
 ("12.43","foreigner_excluded","כל בן נכר לא יאכל בו","πᾶς ἀλλογενὴς"),
 ("12.44","purchased_servant_condition","ומלתה אתו אז יאכל בו","περιτεμεῖς αὐτόν"),
 ("12.45","other_categories","תושב ושכיר לא יאכל בו","πάροικος ἢ μισθωτὸς"),
 ("12.46","bone_rule","ועצם לא תשברו בו","ὀστοῦν οὐ συντρίψετε"),
 ("12.48","household_circumcision","המול לו כל זכר","πᾶν ἀρσενικόν"),
 ("12.48","uncircumcised_excluded","וכל ערל לא יאכל בו","πᾶς ἀπερίτμητος"),
 ("12.49","shared_instruction","תורה אחת יהיה לאזרח ולגר","νόμος εἷς")]
def generate():
    expected=[f"{c}.{v}" for c,n in [(10,29),(11,10),(12,51)] for v in range(1,n+1)]
    hb=edition(rows(NAMES[0]),expected)
    gr=edition(rows(NAMES[1]),expected)
    rs=rows(NAMES[3])
    if [r["reference"] for r in rs]!=expected: raise ValueError("decision sequence mismatch")
    ds=[]
    for r in rs:
        ref=r["reference"]
        if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]: raise ValueError("bad decision "+ref)
        ds.append({"reference":"Exod."+ref,"status":r["status"],"candidate":r["candidate"],"basis_and_alternatives":r["basis_and_alternatives"],
            "hebrew":ev(ref,hb[ref]),"swete":ev(ref,gr[ref]),"candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
    oldh=edition(read_tsv(PRIOR/"OSHB-Exodus-07-09.tsv"))
    oldg=edition(read_tsv(PRIOR/"Swete-Exodus-07-09.tsv"))
    events=[]
    for ref,root,subject,mode,target,clause,gword in TRACE:
        h,g=(oldh[ref],oldg[ref]) if ref.startswith("9.") else (hb[ref],gr[ref])
        if clause not in normalize(h) or gword not in g: raise ValueError("hardening anchor drift "+ref)
        events.append({"reference":"Exod."+ref,"hebrew_root":root,"grammatical_subject":subject,"mode":mode,"object_scope":target,
          "hebrew_clause_unpointed":clause,"greek_verb":gword,"hebrew_witness_sha256":sha(h.encode()),"swete_witness_sha256":sha(g.encode()),
          "source_checkpoint":"058" if ref.startswith("9.") else "059"})
    formal=(ROOT/"formal/PassoverDeliverance.lean").read_text(encoding="utf-8")
    records=re.findall(r"⟨(\d+),(\d+),\.(\w+),\.(\w+),\.(\w+),\.(\w+)⟩",formal.split("def Attribution.reference")[0])
    if [(c+"."+v,r,s,m,t) for c,v,r,s,m,t in records]!=[x[:5] for x in TRACE]: raise ValueError("Lean trace divergence")
    controls=[]
    for ref,label,clause,greek in CONTROLS:
        if clause not in normalize(hb[ref]) or (greek and greek not in gr[ref]): raise ValueError("control anchor drift "+ref+" "+label)
        controls.append({"reference":"Exod."+ref,"claim":label,"hebrew_clause_unpointed":clause,"swete_phrase":greek or None,
           "hebrew_witness_sha256":sha(hb[ref].encode()),"swete_witness_sha256":sha(gr[ref].encode())})
    reception=[]
    scopes={"Luke.2.23":"firstborn dedication, forward context in Exodus 13","John.19.36":"scriptural fulfillment wording; possible Exodus 12:46, Numbers 9:12, Psalm 34:20 correspondence",
     "1Cor.5.7":"explicit Christ/Passover analogy and unleavened imagery","1Cor.5.8":"ethical application of unleavened imagery","Gal.3.17":"430 from covenant to law; interval scope distinguished",
     "Heb.11.28":"Passover and blood application, destroying agent and firstborn"}
    for r in rows(NAMES[2]):
        ref=r["book"]+"."+r["chapter"]+"."+r["verse"]
        reception.append({"reference":ref,"text":r["text"],"sha256":sha(r["text"].encode()),"scope":scopes.get(ref,"surrounding reception context"),"source_checkpoint":"059"})
    edges=[
      {"source":"Exod.12.46","target":"John.19.36","relation":"scriptural fulfillment wording correspondence","scope":"unbroken bone; related Numbers 9:12, Psalm 34:20; not exclusive source identification"},
      {"source":"Exod.12.27","target":"1Cor.5.7","relation":"explicit Passover analogy","scope":"Christ named as our Passover; no retroactive rewrite of Hebrew"},
      {"source":"Exod.12.15","target":"1Cor.5.8","relation":"ethical reception","scope":"leavened/unleavened feast imagery"},
      {"source":"Exod.12.13","target":"Heb.11.28","relation":"explicit narrative reception","scope":"blood sign and protection"},
      {"source":"Exod.12.23","target":"Heb.11.28","relation":"lexical and narrative correspondence","scope":"destroying agent and avoided contact"},
      {"source":"Exod.12.40","target":"Gal.3.17","relation":"chronology comparison","scope":"430 but covenant-to-law interval, not identical by number alone"},
      {"source":"Exod.12.29","target":"Luke.2.23","relation":"forward context","scope":"firstborn distinction; dedication formula pertains to Exodus 13"}]
    return {"schema_version":1,"checkpoint":"059","base_checkpoint":"058","book":"Exodus","source_registry":"sources/exodus-passover/registry.json",
      "source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},"alignment":"90 same native chapter/verse labels; no shifted or absent labels in the retained selection",
      "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"hardening_attributions":len(events),"source_controls":len(controls),"nt_reception_rows":len(reception)},
      "release":"BLOCKED","human_approved":0,"prior_evidence_reuse":["evidence/exodus-plagues.json","ScriptureLean.Studies.Exodus.PlaguesHebrew","ScriptureLean.Studies.Exodus.PlaguesReception","ScriptureLean.Studies.Exodus.SeaHebrew","ScriptureLean.Studies.Exodus.SeaReception"],
      "hardening_attributions":events,"source_controls":controls,"duration_witnesses":[{"edition":"OSHB","refs":["Exod.12.40","Exod.12.41"],"years":430,"place_wording":"Egypt"},
      {"edition":"Swete retained","refs":["Exod.12.40","Exod.12.41"],"years":435,"place_wording":"Egypt and Canaan (12:40)"},
      {"edition":"Nestle 1904","refs":["Gal.3.17"],"years":430,"interval_wording":"previously ratified covenant to law"}],
      "reception_edges":edges,"decisions":ds,"nt_reception_witnesses":reception}
def render(d):
    lines=["# Judean Christian Scriptures — Exodus 10–12","","**Checkpoint 059 — Hebrew-primary translation candidate.**","","‡ marks a bounded open decision; Hebrew numbering and separately retained Swete readings.",""]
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
