"""Checkpoint 062: Exodus 19–21 in Hebrew-native numbering."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-sinai"
OUT=ROOT/"evidence/exodus-sinai.json"
DRAFT=ROOT/"translation/exodus-19-21-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-19-21.tsv","Swete-Exodus-19-22-1.tsv","Nestle1904-1Pet-tokens.tsv","Nestle1904-Heb-tokens.tsv","Nestle1904-Rev-tokens.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Corpus/ExodusFoundation/Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","Lean 0.79.0","native Exodus 19–21"),
 NAMES[1]:("Corpus/ExodusFoundation/Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek","Lean 0.79.0","native Exodus 19–21 plus 22:1; native order preserved"),
 NAMES[2]:("sources/formation-providence/nestle1904-formation.tsv","9b3767a77f8ca215c565d3b55073b5be3589eb453f8056dc2f0d92fab225d7c5","Nestle 1904 Greek New Testament token witness","JCS 061","1Pet 2:9–10"),
 NAMES[3]:("sources/inheritance-succession/nestle1904-succession.tsv","8ef5eec0eac22420c2dd41262e138aa6f259c4aa00448b88311c4acf2e274b79","Nestle 1904 Greek New Testament token witness","JCS 061","Heb 12:18–24"),
 NAMES[4]:("sources/genesis-closure/nestle1904-closure.tsv","89ac84ed781e3789e8a9cb2298a1781b819a6fa39a79e7e830c2f193bc7de346","Nestle 1904 Greek New Testament token witness","JCS 061","Rev 5:9–10")}
def sha(b): return hashlib.sha256(b).hexdigest()
def rows(name):
    with (SOURCE/name).open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f,delimiter="\t"))
def normalize(s):
    # OSHB Exodus 20 has joined word surfaces in the existing projection.
    # Diagnostic matching strips marks and separators only; original is retained verbatim.
    return "".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c) and c.isalpha())
def registry():
    return {"schema_version":1,"checkpoint":"062","sources":[
      {"path":"sources/exodus-sinai/"+n,"edition":edition,"parent_checkpoint":base,"parent_path":parent,
       "parent_sha256":digest,"selection_sha256":sha((SOURCE/n).read_bytes()),"selection":selection,
       "role":"exact local corpus projection; NT tokens reused, not new independent witnesses"} for n,(parent,digest,edition,base,selection) in PARENTS.items()],
      "attribution":"Hebrew: original work of the Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def ref(r): return r["chapter"]+"."+r["verse"]
def edition(rs,expected):
    refs=[ref(r) for r in rs]
    if refs!=expected: raise ValueError("unexpected native reference sequence")
    return dict(zip(refs,[r["text"] for r in rs]))
def ev(ref,txt): return {"native_reference":ref,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
CONTROLS=[
 ("19.3","mountain_heaven_variant","מן ההר","ἐκ τοῦ οὐρανοῦ"),
 ("19.4","prior_deliverance","ואשא אתכם על כנפי נשרים ואבא אתכם אלי","πτερύγων ἀετῶν"),
 ("19.5","conditional_hearing","אם שמוע תשמעו בקלי","ἐὰν ἀκοῇ ἀκούσητε"),
 ("19.5","covenant_keeping","ושמרתם את בריתי","φυλάξητε τὴν διαθήκην μου"),
 ("19.5","treasured_possession","והייתם לי סגלה מכל העמים","λαὸς περιούσιος"),
 ("19.5","universal_possession","כי לי כל הארץ","ἐμὴ γάρ ἐστιν πᾶσα ἡ γῆ"),
 ("19.6","priestly_role","ממלכת כהנים וגוי קדוש","βασίλειον ἱεράτευμα καὶ ἔθνος ἅγιον"),
 ("19.8","pledge_variant","כל אשר דבר יהוה נעשה","ποιήσομεν καὶ ἀκουσόμεθα"),
 ("19.9","witnessed_commission","בעבור ישמע העם בדברי עמך וגם בך יאמינו","ἵνα ἀκούσῃ ὁ λαὸς"),
 ("19.10","consecration_washing","וקדשתם היום ומחר וכבסו שמלתם","ἅγνισον αὐτοὺς"),
 ("19.12","boundary","והגבלת את העם סביב","ἀφοριεῖς τὸν λαὸν"),
 ("19.13","signal_variant","במשך היבל המה יעלו בהר","καὶ ἡ νεφέλη ἀπέλθῃ"),
 ("19.18","trembling_variant","ויחרד כל ההר מאד","ἐξέστη πᾶς ὁ λαὸς σφόδρα"),
 ("19.20","summons","ויקרא יהוה למשה אל ראש ההר","ἐκάλεσεν Κύριος Μωυσῆν"),
 ("19.22","priest_consecration","וגם הכהנים הנגשים אל יהוה יתקדשו","οἱ ἱερεῖς"),
 ("19.24","named_access","ועלית אתה ואהרן עמך","ἀνάβηθι σὺ καὶ Ἀαρὼν"),
 ("19.24","renewed_boundary","והכהנים והעם אל יהרסו","οἱ δὲ ἱερεῖς καὶ ὁ λαὸς μὴ βιαζέσθωσαν"),
 ("20.2","deliverance_prologue","מבית עבדים","ἐξ οἴκου δουλίας"),
 ("20.3","allegiance","אלהים אחרים על פני","πλὴν ἐμοῦ"),
 ("20.4","image","פסל וכל תמונה","εἴδωλον"),
 ("20.5","worship_service","לא תשתחוה להם ולא תעבדם","οὐ προσκυνήσεις"),
 ("20.5","hate_scope","לשנאי","τοῖς μισοῦσίν με"),
 ("20.6","chesed_scope","ועשה חסד לאלפים לאהבי ולשמרי מצותי","ποιῶν ἔλεος εἰς χιλιάδας"),
 ("20.7","bearing_name","לא תשא את שם יהוה אלהיך לשוא","τὸ ὄνομα Κυρίου"),
 ("20.8","remember_consecrate","זכור את יום השבת לקדשו","Μνήσθητι"),
 ("20.10","servants_sojourner","עבדך ואמתך ובהמתך וגרך","ὁ παῖς σου καὶ ἡ παιδίσκη σου"),
 ("20.11","creation_rest","וינח ביום השביעי","κατέπαυσεν"),
 ("20.12","honor_variant","למען יארכון ימיך","ἵνα εὖ σοι γένηται"),
 ("20.13","murder","לא תרצח","Οὐ φονεύσεις"),
 ("20.14","adultery","לא תנאף","Οὐ μοιχεύσεις"),
 ("20.15","theft","לא תגנב","Οὐ κλέψεις"),
 ("20.16","false_witness","עד שקר","μαρτυρίαν ψευδῆ"),
 ("20.17","coveting_order","לא תחמד בית רעך לא תחמד אשת רעך","Οὐκ ἐπιθυμήσεις τὴν γυναῖκα"),
 ("20.19","death_fear","ואל ידבר עמנו אלהים פן נמות","μὴ ἀποθάνωμεν"),
 ("20.20","reassure","אל תיראו","Θαρσεῖτε"),
 ("20.20","test","לבעבור נסות אתכם בא האלהים","πειράσαι ὑμᾶς"),
 ("20.20","fear_deter_sin","תהיה יראתו על פניכם לבלתי תחטאו","ὅπως ἂν γένηται ὁ φόβος"),
 ("20.24","name_remembered","אזכיר את שמי אבוא אליך וברכתיך","ἐπονομάσω τὸ ὄνομά μου"),
 ("20.25","altar_profanation","חרבך הנפת עליה ותחללה","μεμίανται"),
 ("21.2","seventh_release","ובשבעת יצא לחפשי חנם","ἀπελεύσεται ἐλεύθερος δωρεάν"),
 ("21.4","family_constraint","האשה וילדיה תהיה לאדניה","ἡ γυνὴ καὶ τὰ παιδία"),
 ("21.5","explicit_refusal","לא אצא חפשי","οὐκ ἀποτρέχω ἐλεύθερος"),
 ("21.6","forum_variant","והגישו אדניו אל האלהים","τὸ κριτήριον τοῦ θεοῦ"),
 ("21.7","gendered_exit","לא תצא כצאת העבדים","αἱ δοῦλαι"),
 ("21.8","redemption_and_sale","והפדה לעם נכרי לא ימשל למכרה","ἀπολυτρώσει αὐτήν"),
 ("21.10","three_dues","שארה כסותה וענתה לא יגרע","τὰ δέοντα καὶ τὸν ἱματισμὸν"),
 ("21.11","free_exit","ויצאה חנם אין כסף","ἐξελεύσεται δωρεὰν ἄνευ ἀργυρίου"),
 ("21.12","fatal_strike","מכה איש ומת מות יומת","θανάτῳ θανατούσθω"),
 ("21.13","unintended_refuge","ואשר לא צדה","ὁ δὲ οὐχ ἑκών"),
 ("21.14","treachery","להרגו בערמה מעם מזבחי תקחנו למות","ἀποκτεῖναι αὐτὸν δόλῳ"),
 ("21.16","kidnap_variant","וגנב איש ומכרו","τῶν υἱῶν Ἰσραὴλ"),
 ("21.17","curse","ומקלל אביו ואמו","Ὁ κακολογῶν"),
 ("21.19","compensation","רק שבתו יתן ורפא ירפא","τῆς ἀργίας αὐτοῦ"),
 ("21.20","vengeance","נקם ינקם","δίκῃ ἐκδικηθήτω"),
 ("21.21","survival_property","לא יקם כי כספו הוא","τὸ γὰρ ἀργύριον αὐτοῦ ἐστίν"),
 ("21.22","no_harm_vs_unformed","ויצאו ילדיה ולא יהיה אסון","μὴ ἐξεικονισμένον"),
 ("21.22","adjudication","ונתן בפללים","δώσει μετὰ ἀξιώματος"),
 ("21.23","harm_vs_formed","ואם אסון יהיה ונתתה נפש תחת נפש","ἐὰν δὲ ἐξεικονισμένον ἦν"),
 ("21.24","proportional_formula","עין תחת עין שן תחת שן","ὀφθαλμὸν ἀντὶ ὀφθαλμοῦ"),
 ("21.26","eye_release","לחפשי ישלחנו תחת עינו","ἐλευθέρους ἐξαποστελεῖ"),
 ("21.27","tooth_release","לחפשי ישלחנו תחת שנו","ἐλευθέρους ἐξαποστελεῖ"),
 ("21.28","clear_owner","ובעל השור נקי","ὁ δὲ κύριος τοῦ ταύρου ἀθῷος"),
 ("21.29","prior_warning","והועד בבעליו ולא ישמרנו","διαμαρτύρωνται τῷ κυρίῳ"),
 ("21.30","ransom_life","ונתן פדין נפשו","λύτρα τῆς ψυχῆς"),
 ("21.32","status_dependent_payment","שלשים שקלים יתן לאדניו","τριάκοντα δίδραχμα"),
 ("21.33","uncovered_pit","ולא יכסנו","μὴ καλύψῃ αὐτόν"),
 ("21.34","restitution","בעל הבור ישלם","ὁ κύριος τοῦ λάκκου ἀποτίσει"),
 ("21.35","split_loss","וחצו את כספו","διελοῦνται τὸ ἀργύριον"),
 ("21.36","known_danger_replacement","שלם ישלם שור תחת השור","ἀποτίσει ταῦρον ἀντὶ ταύρου"),
 ("21.37","multifold_restitution","חמשה בקר ישלם תחת השור וארבע צאן תחת השה","πέντε μόσχους ἀποτίσει")]
FORMAL={
 "condition_requires_both":["19.5"],"prior_deliverance_not_sufficient":["19.4","19.5"],"pledge_not_performance":["19.5","19.8"],"same_pledge_different_truth":["19.5","19.8"],
 "possession_both":["19.5"],"distinct_address":["19.5","19.6"],"role_with_universal_possession":["19.5","19.6"],
 "moses_summoned":["19.20","19.24"],"aaron_summoned":["19.24"],"priests_not_permitted_to_break_through":["19.24"],"people_not_permitted_to_break_through":["19.24"],"priest_sanctification_not_identical_to_access":["19.22","19.24"],
 "reassurance_context":["20.19","20.20"],"deterrence_context":["20.20"],"objectives_distinct":["20.19","20.20"],
 "household_rest_all":["20.10"],"servants_included":["20.10"],"sojourner_included":["20.10"],
 "seventh_release":["21.2"],"unmet_three_release":["21.10","21.11"],"eye_release":["21.26"],"tooth_release":["21.27"],"injury_release_distinct_from_year":["21.2","21.26"],
 "intent_changes_disposition":["21.13","21.14"],"unintended_refuge":["21.13"],"recovery_compensation":["21.18","21.19"],
 "hb_no_harm":["21.22"],"hb_harm":["21.23"],"swete_unformed":["21.22"],"swete_formed":["21.23"],"predicates_not_interchangeable":["21.22","21.23"],
 "warned_unrestrained":["21.29"],"restraint_breaks_condition":["21.29"],"missing_warning_breaks_condition":["21.29"],"no_prior_danger_breaks_condition":["21.29"],
 "fatal_owner_distinction":["21.28","21.29","21.30"],"property_owner_distinction":["21.35","21.36"],"property_and_fatal_not_flattened":["21.29","21.30","21.36"]}
EDGES=[
 ("Exod.19.6","1Pet 2:9","direct lexical reception","Shared royal priesthood and holy nation expressions in Swete and 1 Peter, with purpose of proclaiming excellencies; distinct audiences preserved."),
 ("Exod.19.5","1Pet 2:10","thematic reception","People of God and mercy; also Hosea reception; not an exact quotation of Exodus 19:5."),
 ("Exod.19.6","Rev 5:10","kingdom and priests thematic reception","Distinct wording kingdom and priests; 5:9 includes every tribe, language, people and nation; no identity collapse."),
 ("Exod.19.13","Heb 12:20","explicit quotation/tradition","Mountain touching prohibition, animal case; the Greek NT quotation is not verbatim all of Swete Exodus 19:13."),
 ("Exod.19.16","Heb 12:18","Sinai reception","Fire and dark atmosphere; Hebrews contrasts approach to Zion in 12:22."),
 ("Exod.20.19","Heb 12:19","reception of fear and speech request","People requested cessation of direct speech; Hebrews 12:24 names Jesus mediator of new covenant; no retrojection into Exodus.")]
def nt_witnesses():
    want=[["1Pet 2:9","1Pet 2:10"],[f"Heb 12:{v}" for v in range(18,25)],["Rev 5:9","Rev 5:10"]]
    out=[]
    for n,refs in zip(NAMES[2:5],want):
        groups={}
        for r in rows(n): groups.setdefault(r["reference"],[]).append(r)
        if list(groups)!=refs: raise ValueError("NT token reference drift "+n)
        for r,ts in groups.items():
            if [int(t["ordinal"]) for t in ts]!=list(range(1,len(ts)+1)): raise ValueError("noncontiguous tokens "+r)
            out.append({"reference":r,"tokens":ts,"token_count":len(ts),"joined_text":" ".join(t["text"] for t in ts),"witness_kind":"exact retained token projection; joined display is not original verse-byte transcription","source":n,"sha256":sha(json.dumps(ts,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode())})
    return out
def generate():
    expected=[f"{c}.{v}" for c,n in [(19,25),(20,26),(21,37)] for v in range(1,n+1)]
    greek_order=[f"19.{v}" for v in range(1,26)]+[f"20.{v}" for v in [*range(1,13),14,15,13,*range(16,27)]]+[f"21.{v}" for v in [*range(1,16),17,16,*range(18,37)]]+["22.1"]
    hb=edition(rows(NAMES[0]),expected); gr=edition(rows(NAMES[1]),greek_order)
    mapping={x:("22.1" if x=="21.37" else x) for x in expected}
    if set(mapping.values())!=set(gr): raise ValueError("alignment mismatch")
    rs=rows(NAMES[5])
    if [r["reference"] for r in rs]!=expected: raise ValueError("decision sequence mismatch")
    ds=[]
    for r in rs:
        x=r["reference"]; g=mapping[x]
        if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]: raise ValueError("bad decision "+x)
        ds.append({"reference":"Exod."+x,"status":r["status"],"candidate":r["candidate"],"basis_and_alternatives":r["basis_and_alternatives"],"hebrew":ev(x,hb[x]),"swete":ev(g,gr[g]),"swete_native_position":greek_order.index(g)+1,"candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
    controls=[]
    for x,label,clause,greek in CONTROLS:
        g=mapping[x]
        if normalize(clause) not in normalize(hb[x]) or greek not in gr[g]: raise ValueError("control anchor drift "+x+" "+label+" | "+normalize(hb[x])+" | "+gr[g])
        controls.append({"reference":"Exod."+x,"claim":label,"hebrew_clause_unpointed":clause,"swete_native_reference":g,"swete_phrase":greek,"hebrew_witness_sha256":sha(hb[x].encode()),"swete_witness_sha256":sha(gr[g].encode())})
    nt=nt_witnesses(); lookup={r["reference"]:r["joined_text"] for r in nt}
    for r,s in [("1Pet 2:9","βασίλειον ἱεράτευμα"),("1Pet 2:9","ἔθνος ἅγιον"),("Rev 5:10","βασιλείαν καὶ ἱερεῖς"),("Heb 12:20","θηρίον θίγῃ"),("Heb 12:24","διαθήκης νέας μεσίτῃ Ἰησοῦ")]:
        if normalize(s) not in normalize(lookup[r]): raise ValueError("reception phrase drift "+r)
    edges=[{"source":a,"target":b,"relation":c,"scope":d} for a,b,c,d in EDGES if a[5:] in hb and b in lookup]
    if len(edges)!=len(EDGES): raise ValueError("edge drift")
    formal=(ROOT/"formal/SinaiCovenantJudgment.lean").read_text(encoding="utf-8")
    if re.findall(r"^theorem (\w+)",formal,re.M)!=list(FORMAL): raise ValueError("formal surface drift")
    mapped=[{"theorem":k,"source_references":["Exod."+r for r in v],"scope":"defined scoped model; not proof of interpretive premises","witnesses":[{"reference":r,"hebrew_sha256":sha(hb[r].encode()),"swete_native_reference":mapping[r],"swete_sha256":sha(gr[mapping[r]].encode())} for r in v]} for k,v in FORMAL.items()]
    return {"schema_version":1,"checkpoint":"062","base_checkpoint":"061","book":"Exodus","source_registry":"sources/exodus-sinai/registry.json","source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},
      "alignment":{"hebrew_native_order":expected,"swete_native_order":greek_order,"mapping":mapping,"note":"20:14,15,13 and 21:17,16 retained in Swete order; Hebrew 21:37 pairs with Swete 22:1"},
      "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"shifted_labels":sum(k!=v for k,v in mapping.items()),"reordered_groups":2,"source_controls":len(controls),"nt_reception_verses":len(nt),"nt_reception_tokens":sum(x["token_count"] for x in nt),"formal_theorems":len(mapped)},
      "release":"BLOCKED","human_approved":0,"prior_evidence_reuse":["formation-providence","inheritance-succession","genesis-closure","ScriptureLean.Studies.CovenantPeople"],
      "source_controls":controls,"reception_edges":edges,"formal_mapping":mapped,"decisions":ds,"nt_reception_witnesses":nt}
def render(d):
    lines=["# Judean Christian Scriptures — Exodus 19–21","","**Checkpoint 062 — Hebrew-primary translation candidate.**","","‡ marks bounded-open decisions; Hebrew-native numbering. Swete native order and Hebrew 21:37 / Swete 22:1 are documented in the ledger.",""]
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
if __name__=="__main__":main()
