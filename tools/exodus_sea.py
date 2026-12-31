"""Checkpoint 060 — Exodus 13–15 source-linked draft and reception controls."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-sea"
OUT=ROOT/"evidence/exodus-sea.json"
DRAFT=ROOT/"translation/exodus-13-15-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-13-15.tsv","Swete-Exodus-13-15.tsv","Nestle1904-ExodusSea.tsv","OSHB-Psalm106.tsv","Swete-Psalm105.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","native Exodus 13–15"),
 NAMES[1]:("Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek","native Exodus 13–15"),
 NAMES[2]:("Nestle1904-ExodusSea.tsv","7e02efaee28bc65d56cf87dbb9f82ee0915515b6774dbeb182b9d0dab73e1eb5","Nestle 1904 Greek New Testament","30 retained rows in Luke, 1 Corinthians, Hebrews and Revelation; six rows reused from 059"),
 NAMES[3]:("OSHB-SeaControls.tsv","57cd9d407f080c6cf322674b3fb8fd65bd33455917e1abe80957fa7511b98952","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","Psalm 106:6–15"),
 NAMES[4]:("Swete-SeaControls.tsv","55b039920cb2a9910f1b347435e323092fc14d40415863a9bc3b5561f70cbf1d","H. B. Swete, The Old Testament in Greek","Psalm 105:6–15, corresponds to Hebrew Psalm 106:6–15")}
def sha(b): return hashlib.sha256(b).hexdigest()
def read_tsv(p):
    with p.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f,delimiter="\t"))
def rows(name): return read_tsv(SOURCE/name)
def normalize(s):
    return re.sub(r"\s+"," ","".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c)).replace("־"," ")).strip()
def registry():
    return {"schema_version":1,"checkpoint":"060","sources":[
      {"path":"sources/exodus-sea/"+n,"edition":edition,"parent_checkpoint":"ScriptureLean v0.77.0",
       "parent_path":"Corpus/ExodusFoundation/"+parent,"parent_sha256":digest,"selection_sha256":sha((SOURCE/n).read_bytes()),
       "selection":selection,"role":"local corpus projection, not independent upstream collation"} for n,(parent,digest,edition,selection) in PARENTS.items()],
      "attribution":"Hebrew: original work of the Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def edition(rs,expected):
    refs=[r["chapter"]+"."+r["verse"] for r in rs]
    if refs!=expected: raise ValueError("unexpected native reference sequence")
    return dict(zip(refs,[r["text"] for r in rs]))
def ev(ref,txt): return {"native_reference":ref,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
TRACE=[
 ("13.15","qashah","pharaoh","retrospective","refusal","הקשה פרעה לשלחנו","ἐσκλήρυνεν Φαραὼ"),
 ("14.4","chazaq","yhwh","prediction","pharaohHeart","וחזקתי את לב פרעה","σκληρυνῶ τὴν καρδίαν Φαραώ"),
 ("14.5","haphak","heart","narration","pharaohServantsHeart","ויהפך לבב פרעה ועבדיו",""),
 ("14.8","chazaq","yhwh","narration","pharaohHeart","ויחזק יהוה את לב פרעה","ἐσκλήρυνεν Κύριος"),
 ("14.17","chazaq","yhwh","announced","egyptHeart","ואני הנני מחזק את לב מצרים","σκληρυνῶ τὴν καρδίαν Φαραὼ καὶ τῶν Αἰγυπτίων")]
CONTROLS=[
 ("13.2","consecration_ownership","קדש לי כל בכור","Ἁγίασόν μοι πᾶν πρωτότοκον"),
 ("13.2","belongs_to_yhwh","לי הוא","ἐμοί ἐστιν"),
 ("13.9","sign_and_memory","לאות על ידך ולזכרון בין עיניך","σημεῖον"),
 ("13.12","male_first_issue","הזכרים ליהוה","τὰ ἀρσενικὰ"),
 ("13.13","donkey_substitution","כל פטר חמר תפדה בשה","ὄνου ἀλλάξεις προβάτῳ"),
 ("13.13","donkey_variant","ואם לא תפדה וערפתו","ἐὰν δὲ μὴ ἀλλάξῃς, λυτρώσῃ αὐτό"),
 ("13.13","human_redemption","וכל בכור אדם בבניך תפדה","ἀνθρώπου τῶν υἱῶν σου λυτρώσῃ"),
 ("13.15","sacrifice_and_redemption","וכל בכור בני אפדה","λυτρώσομαι"),
 ("13.17","short_route_return_risk","פן ינחם העם בראתם מלחמה ושבו מצרימה","μεταμελήσῃ"),
 ("13.18","equipped_vs_generation","וחמשים עלו בני ישראל","πέμπτῃ δὲ γενεᾷ"),
 ("13.19","bones_and_oath","ויקח משה את עצמות יוסף עמו","τὰ ὀστᾶ Ἰωσὴφ"),
 ("13.21","divine_guidance","ויהוה הלך לפניהם יומם בעמוד ענן","ὁ δὲ θεὸς ἡγεῖτο"),
 ("14.4","honor_not_hardening","ואכבדה בפרעה ובכל חילו","ἐνδοξασθήσομαι"),
 ("14.5","regret_service","כי שלחנו את ישראל מעבדנו",""),
 ("14.8","greek_servants_added","את לב פרעה מלך מצרים","καὶ τῶν θεραπόντων αὐτοῦ"),
 ("14.13","stand_and_see","התיצבו וראו את ישועת יהוה","στῆτε καὶ ὁρᾶτε"),
 ("14.14","divine_fight","יהוה ילחם לכם",""),
 ("14.15","go_forward","דבר אל בני ישראל ויסעו","ἀναζευξάτωσαν"),
 ("14.19","messenger_relocation","מלאך האלהים ההלך לפני מחנה ישראל וילך מאחריהם","ὁ ἄγγελος τοῦ θεοῦ"),
 ("14.19","pillar_relocation","ויסע עמוד הענן מפניהם ויעמד מאחריהם","ὁ στύλος τῆς νεφέλης"),
 ("14.20","light_darkness_variant","ויהי הענן והחשך ויאר את הלילה","σκότος καὶ γνόφος"),
 ("14.21","wind_direction","ברוח קדים עזה","ἐν ἀνέμῳ νότῳ βιαίῳ"),
 ("14.22","dry_ground","בתוך הים ביבשה",""),
 ("14.25","wheel_variant","ויסר את אפן מרכבתיו","συνέδησεν τοὺς ἄξονας"),
 ("14.28","entrant_scope","לכל חיל פרעה הבאים אחריהם בים לא נשאר בהם עד אחד","οὐ κατελείφθη ἐξ αὐτῶν οὐδὲ εἷς"),
 ("14.30","deliverance","ויושע יהוה ביום ההוא את ישראל","ἐρρύσατο Κύριος"),
 ("14.31","trust_and_servant","ויאמינו ביהוה ובמשה עבדו","ἐπίστευσαν τῷ θεῷ καὶ Μωυσῇ τῷ θεράποντι αὐτοῦ"),
 ("15.2","yah_and_deliverance","עזי וזמרת יה ויהי לי לישועה","βοηθὸς καὶ σκεπαστὴς"),
 ("15.3","warrior_idiom","יהוה איש מלחמה יהוה שמו","Κύριος συντρίβων πολέμους"),
 ("15.8","breath_of_nostrils","וברוח אפיך נערמו מים","διὰ πνεύματος τοῦ θυμοῦ σου"),
 ("15.9","nephesh_appetite","תמלאמו נפשי",""),
 ("15.10","breath_and_blowing","נשפת ברוחך כסמו ים","ἀπέστειλας τὸ πνεῦμά σου"),
 ("15.11","incomparability","מי כמכה באלם יהוה","ἐν θεοῖς"),
 ("15.13","chesed_variant","נחית בחסדך עם זו גאלת","τῇ δικαιοσύνῃ σου"),
 ("15.16","acquired_people","עם זו קנית","ὃν ἐκτήσω"),
 ("15.17","future_planting","תבאמו ותטעמו בהר נחלתך","καταφύτευσον"),
 ("15.20","miriam_prophetess","מרים הנביאה אחות אהרן",""),
 ("15.24","later_murmuring","וילנו העם על משה",""),
 ("15.26","named_disease_scope","כל המחלה אשר שמתי במצרים לא אשים עליך","πᾶσαν νόσον ἣν ἐπήγαγον τοῖς Αἰγυπτίοις")]
def generate():
    expected=[f"{c}.{v}" for c,n in [(13,22),(14,31),(15,27)] for v in range(1,n+1)]
    hb=edition(rows(NAMES[0]),expected); gr=edition(rows(NAMES[1]),expected)
    rs=rows(NAMES[5])
    if [r["reference"] for r in rs]!=expected: raise ValueError("decision sequence mismatch")
    ds=[]
    for r in rs:
        ref=r["reference"]
        if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]: raise ValueError("bad decision "+ref)
        ds.append({"reference":"Exod."+ref,"status":r["status"],"candidate":r["candidate"],"basis_and_alternatives":r["basis_and_alternatives"],
            "hebrew":ev(ref,hb[ref]),"swete":ev(ref,gr[ref]),"candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
    events=[]
    for ref,root,subject,mode,scope,clause,gword in TRACE:
        if clause not in normalize(hb[ref]) or (gword and gword not in gr[ref]): raise ValueError("hardening anchor drift "+ref)
        events.append({"reference":"Exod."+ref,"hebrew_root":root,"grammatical_subject":subject,"mode":mode,"scope":scope,
          "hebrew_clause_unpointed":clause,"greek_phrase":gword or None,"hebrew_witness_sha256":sha(hb[ref].encode()),
          "swete_witness_sha256":sha(gr[ref].encode())})
    formal=(ROOT/"formal/SeaConsecrationAgency.lean").read_text(encoding="utf-8")
    records=re.findall(r"⟨(\d+),(\d+),\.(\w+),\.(\w+),\.(\w+),\.(\w+)⟩",formal.split("def Attribution.reference")[0])
    if [(c+"."+v,r,s,m,t) for c,v,r,s,m,t in records]!=[x[:5] for x in TRACE]: raise ValueError("Lean trace divergence")
    controls=[]
    for ref,label,clause,greek in CONTROLS:
        if clause not in normalize(hb[ref]) or (greek and greek not in gr[ref]): raise ValueError("control anchor drift "+ref+" "+label)
        controls.append({"reference":"Exod."+ref,"claim":label,"hebrew_clause_unpointed":clause,"swete_phrase":greek or None,
           "hebrew_witness_sha256":sha(hb[ref].encode()),"swete_witness_sha256":sha(gr[ref].encode())})
    # Explicit native Psalm numbering. These are paired reception witnesses,
    # not independent reports of the same historical event.
    ph=edition(rows(NAMES[3]),[f"106.{v}" for v in range(6,16)])
    pg=edition(rows(NAMES[4]),[f"105.{v}" for v in range(6,16)])
    if "ויאמינו בדבריו" not in normalize(ph["106.12"]) or "שכחו מעשיו" not in normalize(ph["106.13"]): raise ValueError("Psalm belief/forgetting drift")
    if "ἐπίστευσαν" not in pg["105.12"] or "ἐπελάθοντο" not in pg["105.13"]: raise ValueError("Greek Psalm reception drift")
    ps=[{"reference":"Ps.106."+str(v),"hebrew":ev("106."+str(v),ph["106."+str(v)]),"swete":ev("105."+str(v),pg["105."+str(v)])} for v in range(6,16)]
    prior=ROOT/"sources/exodus-passover/Nestle1904-ExodusPassover.tsv"
    old={r["book"]+"."+r["chapter"]+"."+r["verse"]:r["text"] for r in read_tsv(prior)}
    reception=[]
    scopes={"Luke.2.23":"explicit dedication formula; Exodus 13:2,12 and related instruction","Heb.11.22":"Joseph's oath/bones; Genesis 50:25 and Exodus 13:19","Heb.11.29":"sea crossing and contrasting Egyptian outcome",
      "1Cor.10.1":"common cloud and sea experience","1Cor.10.2":"baptism into Moses in cloud and sea","1Cor.10.5":"many not approved despite common participation",
      "Heb.3.5":"Moses servant role","Heb.3.6":"Christ son role","Rev.15.3":"song of Moses and song of Lamb; distinct reception wording"}
    for r in rows(NAMES[2]):
        ref=r["book"]+"."+r["chapter"]+"."+r["verse"]
        if ref in old and old[ref]!=r["text"]: raise ValueError("reused NT witness drift "+ref)
        reception.append({"reference":ref,"text":r["text"],"sha256":sha(r["text"].encode()),"scope":scopes.get(ref,"contextual/forward reception"),
            "prior_exact_overlap":ref in old})
    nt={r["reference"]:r["text"] for r in reception}
    if "πάντες" not in nt["1Cor.10.1"] or "πλείοσιν" not in nt["1Cor.10.5"]: raise ValueError("participation and approval anchor drift")
    edges=[
      {"source":"Exod.13.2","target":"Luke.2.23","relation":"dedication formula correspondence","scope":"firstborn opener of womb; compare 13:12; no sacrifice of human firstborn implied"},
      {"source":"Exod.13.19","target":"Heb.11.22","relation":"oath and bones reception","scope":"Genesis 50:25 oath and Exodus fulfillment stage"},
      {"source":"Exod.14.22","target":"Heb.11.29","relation":"explicit historical narrative reception","scope":"faith and differing outcomes"},
      {"source":"Exod.13.21","target":"1Cor.10.1","relation":"cloud narrative and typology","scope":"common experience"},
      {"source":"Exod.14.22","target":"1Cor.10.2","relation":"explicit typological application","scope":"baptism into Moses; do not rewrite Exodus as physical immersion"},
      {"source":"Exod.14.31","target":"Heb.3.5","relation":"servant role comparison","scope":"Moses servant in both; Christ as son in 3:6"},
      {"source":"Exod.14.31","target":"Ps.106.12","relation":"belief and song reception","scope":"Hebrew 106:12 / Swete 105:12"},
      {"source":"Exod.15.24","target":"Ps.106.13","relation":"belief then forgetting/complaint contextual comparison","scope":"recapitulation not precise new episode identification"},
      {"source":"Exod.14.28","target":"Ps.106.11","relation":"narrative recapitulation","scope":"covered adversaries; no individual Pharaoh death inference"},
      {"source":"Exod.15.1","target":"Rev.15.3","relation":"explicit song of Moses reception","scope":"also song of Lamb; no claim same lyrics or chronology"},
      {"source":"Exod.15.24","target":"1Cor.10.5","relation":"contextual warning comparison","scope":"common deliverance and subsequent variable response; later examples in 10:6–10"}]
    return {"schema_version":1,"checkpoint":"060","base_checkpoint":"059","book":"Exodus","source_registry":"sources/exodus-sea/registry.json",
      "source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},"alignment":"80 same native Exodus chapter/verse labels; Psalm Hebrew 106 to Swete 105",
      "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"hardening_attributions":len(events),"source_controls":len(controls),"psalm_pairs":len(ps),"nt_reception_rows":len(reception),"nt_exact_reuse":sum(r["prior_exact_overlap"] for r in reception)},
      "release":"BLOCKED","human_approved":0,"prior_evidence_reuse":["evidence/exodus-passover.json","ScriptureLean.Studies.Exodus.SeaHebrew","ScriptureLean.Studies.Exodus.SeaReception","ScriptureLean.Studies.Exodus.LoveAndWitness"],
      "hardening_attributions":events,"source_controls":controls,"psalm_reception_witnesses":ps,"reception_edges":edges,"decisions":ds,"nt_reception_witnesses":reception}
def render(d):
    lines=["# Judean Christian Scriptures — Exodus 13–15","","**Checkpoint 060 — Hebrew-primary translation candidate.**","","‡ marks a bounded open decision; Hebrew numbering and separately retained Swete readings.",""]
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
