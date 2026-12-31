"""Checkpoint 063: Hebrew-native Exodus 22–24 with Swete and NT witnesses."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-ratification"
OUT=ROOT/"evidence/exodus-ratification.json"
DRAFT=ROOT/"translation/exodus-22-24-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-22-24.tsv","Swete-Exodus-22-2-24.tsv","Nestle1904-Heb9-Gal3-tokens.tsv","Nestle1904-Heb12-24-tokens.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Corpus/ExodusFoundation/Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","Lean 0.80.0","native Exodus 22–24"),
 NAMES[1]:("Corpus/ExodusFoundation/Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek","Lean 0.80.0","native Exodus 22:2–31 and 23–24; 22:1 belongs to Hebrew 21:37, already in 062"),
 NAMES[2]:("sources/abraham-offering/nestle1904-offering.tsv","89741b98c654c923fa2b78a52550573e6a06a96198a3db948a1112e09b6178b4","Nestle 1904 Greek New Testament token witness","JCS 062","Gal 3:19 and Heb 9:18–22"),
 NAMES[3]:("sources/exodus-sinai/Nestle1904-Heb-tokens.tsv","d949b8a2f0cf367b35735be7cf86d071cf06d9b52306ef95264c4caa9159289f","Nestle 1904 Greek New Testament token witness","JCS 062","Heb 12:24")}
PRIOR={
 "sources/exodus-sinai/OSHB-Exodus-19-21.tsv":"a5b22b75f2d639e22f0f8fe70a83f9c3040641c0037e66bd029df337fd60f4a6",
 "sources/exodus-sinai/Swete-Exodus-19-22-1.tsv":"53e5c203e825f69cfbb320f76f74dfb461a3b5123e52aca0fa7b81159cbebbc6"}
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p):
    with p.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f,delimiter="\t"))
def rows(name):return read(SOURCE/name)
def normalize(s):
    return "".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c) and c.isalpha())
def registry():
    return {"schema_version":1,"checkpoint":"063","sources":[
      {"path":"sources/exodus-ratification/"+n,"edition":edition,"parent_checkpoint":base,"parent_path":parent,
       "parent_sha256":digest,"selection_sha256":sha((SOURCE/n).read_bytes()),"selection":selection,
       "role":"exact local corpus projection; NT tokens reused, not new independent witnesses"} for n,(parent,digest,edition,base,selection) in PARENTS.items()],
      "prior_source_sha256":PRIOR,"attribution":"Hebrew: original work of the Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def ref(r):return r["chapter"]+"."+r["verse"]
def edition(rs,expected):
    refs=[ref(r) for r in rs]
    if refs!=expected:raise ValueError("unexpected native reference sequence")
    return dict(zip(refs,[r["text"] for r in rs]))
def ev(ref,txt):return {"native_reference":ref,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
CONTROLS=[
 ("21.37","prior_multifold_restitution","חמשה בקר ישלם תחת השור וארבע צאן תחת השה","πέντε μόσχους ἀποτίσει"),
 ("22.1","breakin_bloodguilt","אין לו דמים","οὐκ ἔστιν αὐτῷ φόνος"),
 ("22.2","sunrise_bloodguilt","אם זרחה השמש עליו דמים לו","ἔνοχός ἐστιν, ἀνταποθανεῖται"),
 ("22.3","recovered_alive_double","חיים שנים ישלם","διπλᾶ αὐτὰ ἀποτίσει"),
 ("22.4","best_produce_variant","מיטב שדהו ומיטב כרמו ישלם","ἐὰν δὲ πάντα τὸν ἀγρὸν"),
 ("22.5","fire_repayment","שלם ישלם המבער את הבערה","ἀποτίσει ὁ τὸ πῦρ ἐκκαύσας"),
 ("22.6","identified_thief","אם ימצא הגנב ישלם שנים","ἐὰν εὑρεθῇ ὁ κλέψας"),
 ("22.7","unidentified_thief_review","אם לא ימצא הגנב ונקרב בעל הבית אל האלהים","ἐνώπιον τοῦ θεοῦ καὶ ὀμεῖται"),
 ("22.8","both_parties","יבא דבר שניהם","ἡ κρίσις ἀμφοτέρων"),
 ("22.8","adjudicated_repayment","אשר ירשיען אלהים ישלם שנים לרעהו","ὁ ἁλοὺς διὰ τοῦ θεοῦ"),
 ("22.9","unwitnessed_loss","ומת או נשבר או נשבה אין ראה","καὶ μηδεὶς γνῷ"),
 ("22.10","oath_accepted","שבעת יהוה תהיה בין שניהם","ὅρκος ἔσται τοῦ θεοῦ"),
 ("22.10","no_payment_accepted","ולקח בעליו ולא ישלם","οὐκ ἀποτίσει"),
 ("22.11","keeper_theft","ואם גנב יגנב מעמו ישלם לבעליו","ἀποτίσει τῷ κυρίῳ"),
 ("22.12","torn_evidence","יבאהו עד הטרפה לא ישלם","οὐκ ἀποτίσει"),
 ("22.13","owner_absent","בעליו אין עמו שלם ישלם","ὁ δὲ κύριος μὴ ᾖ μετ᾽ αὐτοῦ"),
 ("22.14","owner_present","אם בעליו עמו לא ישלם","ὁ κύριος ᾖ μετ᾽ αὐτοῦ"),
 ("22.14","hired","אם שכיר הוא בא בשכרו","ἐὰν δὲ μισθωτὸς ᾖ"),
 ("22.16","father_refusal_payment","אם מאן ימאן אביה לתתה לו כסף ישקל","ἀργύριον ἀποτίσει τῷ πατρὶ"),
 ("22.19","exclusive_sacrifice","בלתי ליהוה לבדו","πλὴν Κυρίῳ μόνῳ"),
 ("22.20","sojourner_experience","וגר לא תונה ולא תלחצנו כי גרים הייתם","ἦτε γὰρ προσήλυτοι"),
 ("22.21","widow_orphan","כל אלמנה ויתום לא תענון","πᾶσαν χήραν καὶ ὀρφανὸν"),
 ("22.22","divine_hearing","שמע אשמע צעקתו","ἀκοῇ εἰσακούσομαι"),
 ("22.23","reversal","והיו נשיכם אלמנות ובניכם יתמים","αἱ γυναῖκες ὑμῶν χῆραι"),
 ("22.24","poor_loan_no_interest","לא תשימון עליו נשך","οὐκ ἐπιθήσεις αὐτῷ τόκον"),
 ("22.25","pledge_return","עד בא השמש תשיבנו לו","πρὸ δυσμῶν ἡλίου"),
 ("22.26","gracious_hearing","ושמעתי כי חנון אני","ἐλεήμων γάρ εἰμι"),
 ("22.27","elohim_variant","אלהים לא תקלל","Θεοὺς οὐ κακολογήσεις"),
 ("22.28","firstborn","בכור בניך תתן לי","τὰ πρωτότοκα τῶν υἱῶν σου"),
 ("22.29","animal_eighth","ביום השמיני תתנו לי","τῇ δὲ ὀγδόῃ ἡμέρᾳ"),
 ("22.30","holiness","ואנשי קדש תהיון לי","ἄνδρες ἅγιοι ἔσεσθέ μοι"),
 ("23.1","false_report","לא תשא שמע שוא","Οὐ παραδέξῃ ἀκοὴν ματαίαν"),
 ("23.1","harmful_testimony","להית עד חמס","μάρτυς ἄδικος"),
 ("23.2","crowd_distortion","לא תהיה אחרי רבים לרעת","οὐκ ἔσῃ μετὰ πλειόνων ἐν κακίᾳ"),
 ("23.3","poor_favoritism","ודל לא תהדר בריבו","πένητα οὐκ ἐλεήσεις"),
 ("23.4","enemy_return","שור איבך או חמרו תעה השב תשיבנו לו","τοῦ ἐχθροῦ σου"),
 ("23.5","enemy_help","עזב תעזב עמו","συναρεῖς αὐτὸ μετ᾽ αὐτοῦ"),
 ("23.6","poor_disadvantage","לא תטה משפט אבינך בריבו","Οὐ διαστρέψεις κρίμα πένητος"),
 ("23.7","innocent_protected","ונקי וצדיק אל תהרג","ἀθῷον καὶ δίκαιον οὐκ ἀποκτενεῖς"),
 ("23.7","justification_subject","כי לא אצדיק רשע","οὐ δικαιώσεις τὸν ἀσεβῆ"),
 ("23.8","bribe_blinds","השחד יעור פקחים ויסלף דברי צדיקים","ἐκτυφλοῖ ὀφθαλμοὺς βλεπόντων"),
 ("23.9","nephesh_sojourner","ידעתם את נפש הגר","οἴδατε τὴν ψυχὴν τοῦ προσηλύτου"),
 ("23.11","fallow_year","והשביעת תשמטנה ונטשתה","τῷ δὲ ἑβδόμῳ ἄφεσιν"),
 ("23.11","poor_wildlife","ואכלו אביני עמך ויתרם תאכל חית השדה","οἱ πτωχοὶ τοῦ ἔθνους σου"),
 ("23.12","rest_refresh","למען ינוח שורך וחמרך וינפש בן אמתך והגר","ἵνα ἀναπαύσηται"),
 ("23.13","name_other_gods","ושם אלהים אחרים לא תזכירו","ὄνομα θεῶν ἑτέρων"),
 ("23.14","three_festivals","שלש רגלים תחג לי בשנה","Τρεῖς καιροὺς"),
 ("23.18","sacrifice_variant","לא תזבח על חמץ דם זבחי","Ὅταν γὰρ ἐκβάλω ἔθνη"),
 ("23.19","kid_lamb_variant","לא תבשל גדי בחלב אמו","οὐχ ἑψήσεις ἄρνα"),
 ("23.20","sent_messenger","הנה אנכי שלח מלאך לפניך","ἐγὼ ἀποστέλλω τὸν ἄγγελόν μου"),
 ("23.20","guard_and_bring","לשמרך בדרך ולהביאך אל המקום","ἵνα φυλάξῃ σε ἐν τῇ ὁδῷ"),
 ("23.21","hear_messenger","ושמע בקלו אל תמר בו","εἰσάκουε αὐτοῦ"),
 ("23.21","bear_transgression","כי לא ישא לפשעכם","οὐ γὰρ μὴ ὑποστείληταί σε"),
 ("23.21","name_within_vs_upon","כי שמי בקרבו","τὸ γὰρ ὄνομά μού ἐστιν ἐπ᾽ αὐτῷ"),
 ("23.22","voice_attribution","אם שמע תשמע בקלו ועשית כל אשר אדבר","τῆς ἐμῆς φωνῆς"),
 ("23.22","greek_repeated_covenant","ואיבתי את איביך","βασίλειον ἱεράτευμα καὶ ἔθνος ἅγιον"),
 ("23.23","agent_and_sender","כי ילך מלאכי לפניך","ὁ ἄγγελός μου"),
 ("23.24","worship_service","לא תשתחוה לאלהיהם ולא תעבדם","οὐ προσκυνήσεις τοῖς θεοῖς αὐτῶν"),
 ("23.25","pronoun_shift","וברך את לחמך ואת מימיך והסרתי מחלה","εὐλογήσω τὸν ἄρτον σου"),
 ("23.29","not_one_year","לא אגרשנו מפניך בשנה אחת","οὐκ ἐκβαλῶ αὐτοὺς ἐν ἐνιαυτῷ ἑνί"),
 ("23.29","ecological_reason","פן תהיה הארץ שממה ורבה עליך חית השדה","ἵνα μὴ γένηται ἡ γῆ ἔρημος"),
 ("23.30","gradual_inheritance","מעט מעט אגרשנו מפניך עד אשר תפרה ונחלת את הארץ","κατὰ μικρὸν"),
 ("23.31","river_variant","וממדבר עד הנהר","Εὐφράτου"),
 ("23.32","covenant_prohibition","לא תכרת להם ולאלהיהם ברית","διαθήκην"),
 ("23.33","snare","כי תעבד את אלהיהם כי יהיה לך למוקש","πρόσκομμα"),
 ("24.1","ascent_distance","ושבעים מזקני ישראל והשתחויתם מרחק","ἑβδομήκοντα τῶν πρεσβυτέρων"),
 ("24.2","moses_alone","ונגש משה לבדו אל יהוה","ἐγγιεῖ Μωσῆς μόνος"),
 ("24.3","oral_report","ויספר לעם את כל דברי יהוה ואת כל המשפטים","πάντα τὰ ῥήματα τοῦ θεοῦ"),
 ("24.3","pledge_variant","כל הדברים אשר דבר יהוה נעשה","ποιήσομεν καὶ ἀκουσόμεθα"),
 ("24.4","written_words","ויכתב משה את כל דברי יהוה","ἔγραψεν Μωυσῆς"),
 ("24.4","twelve_tribes","ושתים עשרה מצבה לשנים עשר שבטי ישראל","δώδεκα λίθους"),
 ("24.5","young_men_offering","וישלח את נערי בני ישראל","τοὺς νεανίσκους"),
 ("24.6","blood_halves_altar","חצי הדם וישם באגנת וחצי הדם זרק על המזבח","τὸ ἥμισυ τοῦ αἵματος"),
 ("24.7","book_read","ספר הברית ויקרא באזני העם","τὸ βιβλίον τῆς διαθήκης"),
 ("24.7","second_pledge","נעשה ונשמע","ποιήσομεν καὶ ἀκουσόμεθα"),
 ("24.8","people_blood","ויקח משה את הדם ויזרק על העם","κατεσκέδασεν τοῦ λαοῦ"),
 ("24.8","blood_covenant_words","הנה דם הברית אשר כרת יהוה עמכם על כל הדברים האלה","τὸ αἷμα τῆς διαθήκης"),
 ("24.10","perception_object_variant","ויראו את אלהי ישראל","εἶδον τὸν τόπον οὗ ἱστήκει"),
 ("24.11","no_hand_variant","לא שלח ידו ויחזו את האלהים","ὤφθησαν ἐν τῷ τόπῳ τοῦ θεοῦ"),
 ("24.11","meal","ויאכלו וישתו","ἔφαγον καὶ ἔπιον"),
 ("24.12","tablets_teaching","אשר כתבתי להורתם","ἃς ἔγραψα νομοθετῆσαι αὐτοῖς"),
 ("24.13","ascent_variant","ויעל משה אל הר האלהים","ἀνέβησαν εἰς τὸ ὄρος τοῦ θεοῦ"),
 ("24.14","delegated_disputes","אהרן וחור עמכם מי בעל דברים יגש אלהם","Ἀαρὼν καὶ Ὣρ"),
 ("24.15","joshua_variant","ויעל משה אל ההר","Μωυσῆς καὶ Ἰησοῦς"),
 ("24.16","seventh_call","ויקרא אל משה ביום השביעי","τῇ ἡμέρᾳ τῇ ἑβδόμῃ"),
 ("24.17","appearance_fire","ומראה כבוד יהוה כאש אכלת","τὸ δὲ εἶδος τῆς δόξης Κυρίου"),
 ("24.18","forty_days","ארבעים יום וארבעים לילה","τεσσεράκοντα ἡμέρας καὶ τεσσεράκοντα νύκτας")]
FORMAL={
 "alive_ox_double":["22.3"],"alive_sheep_double":["22.3"],"alive_donkey_double":["22.3"],"sold_ox_five":["21.37"],"sold_sheep_four":["21.37"],"no_sold_donkey_amount_given":["21.37"],
 "identified_thief_double":["22.6"],"unidentified_thief_review":["22.7","22.8"],"accepted_oath_not_payment":["22.9","22.10"],"theft_from_keeper_repayment":["22.11"],"torn_evidence_no_payment":["22.12"],"presence_changes_borrower_case":["22.13","22.14"],"hired_distinct_from_borrowed":["22.13","22.14"],
 "no_false_report":["23.1"],"no_crowd_distortion":["23.2"],"no_poor_favoritism":["23.3"],"no_poor_disadvantage":["23.6"],"no_bribe":["23.8"],"impartial_guard_all_clear":["23.1","23.2","23.3","23.6","23.8"],
 "enemy_stray_return":["23.4"],"enemy_burden_help":["23.5"],
 "sojourner_protected":["22.20","23.9"],"widow_orphan_protected":["22.21"],"poor_loan_protected":["22.24"],"pledged_garment_returned":["22.25","22.26"],"fallow_and_rest_distinct":["23.11","23.12"],
 "sender_sent_distinct":["23.20"],"name_bearer_distinct":["23.20","23.21"],"guard_recipient_distinct":["23.20"],"commissioned_guard_same_agent":["23.20","23.23"],
 "hearing_without_doing_fails":["23.22"],"doing_without_hearing_fails":["23.22"],"condition_both":["23.22"],
 "report_before_pledge":["24.3"],"write_before_read":["24.4","24.7"],"altar_before_book":["24.6","24.7"],"read_before_second_pledge":["24.7"],"second_pledge_before_people_blood":["24.7","24.8"],"altar_and_people_blood_distinct_events":["24.6","24.8"],"two_halves_account":["24.6"],"witness_objects_distinct":["24.10","24.11"]}
EDGES=[
 ("Exod.23.20","Gal 3:19","agency comparison","Law ordered through messengers in hand of mediator; no identification of Exodus 23's named messenger with all Galatians messengers."),
 ("Exod.24.8","Heb 9:18","covenant ratification reception","First covenant inaugurated with blood in Hebrews; do not infer universal blood-only covenant mechanism from Exodus alone."),
 ("Exod.24.8","Heb 9:19","expanded ritual reception","Hebrews reports calves and goats, water, scarlet wool, hyssop and book itself; not all details appear in Exodus 24:5–8."),
 ("Exod.24.8","Heb 9:20","explicit covenant-blood quotation","Hebrews commands (ἐνετείλατο) versus Swete established (διέθετο), God versus Lord; keep both."),
 ("Exod.24.8","Heb 9:22","contextual purification/remission argument","Hebrews qualifies purification with almost and then states no remission without shedding; distinguish ratification from all purification contexts."),
 ("Exod.24.8","Heb 12:24","new covenant mediator and sprinkling reception","Jesus explicitly named mediator; blood speaks better than Abel; no retrojection into original narrative.")]
def nt_witnesses():
    want=[["Gal 3:19"]+[f"Heb 9:{v}" for v in range(18,23)],["Heb 12:24"]]
    out=[]
    for n,refs in zip(NAMES[2:4],want):
        groups={}
        for r in rows(n):groups.setdefault(r["reference"],[]).append(r)
        if list(groups)!=refs:raise ValueError("NT token reference drift "+n)
        for r,ts in groups.items():
            if [int(t["ordinal"]) for t in ts]!=list(range(1,len(ts)+1)):raise ValueError("noncontiguous tokens "+r)
            out.append({"reference":r,"tokens":ts,"token_count":len(ts),"joined_text":" ".join(t["text"] for t in ts),"witness_kind":"exact retained tokens; joined display not original verse-byte transcription","source":n,"sha256":sha(json.dumps(ts,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode())})
    return out
def generate():
    expected=[f"{c}.{v}" for c,n in [(22,30),(23,33),(24,18)] for v in range(1,n+1)]
    greek_order=[f"22.{v}" for v in range(2,32)]+[f"{c}.{v}" for c,n in [(23,33),(24,18)] for v in range(1,n+1)]
    hb=edition(rows(NAMES[0]),expected);gr=edition(rows(NAMES[1]),greek_order)
    mapping={x:(f"22.{int(x.split('.')[1])+1}" if x.startswith("22.") else x) for x in expected}
    if list(mapping.values())!=greek_order:raise ValueError("alignment drift")
    for n,digest in PRIOR.items():
        if sha((ROOT/n).read_bytes())!=digest:raise ValueError("prior source drift "+n)
    hp,gp=[{ref(r):r["text"] for r in read(ROOT/n)} for n in PRIOR]
    hb["21.37"]=hp["21.37"];gr["22.1"]=gp["22.1"];mapping["21.37"]="22.1"
    rs=rows(NAMES[4])
    if [r["reference"] for r in rs]!=expected:raise ValueError("decision sequence mismatch")
    ds=[]
    for r in rs:
        x=r["reference"];g=mapping[x]
        if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]:raise ValueError("bad decision "+x)
        ds.append({"reference":"Exod."+x,"status":r["status"],"candidate":r["candidate"],"basis_and_alternatives":r["basis_and_alternatives"],"hebrew":ev(x,hb[x]),"swete":ev(g,gr[g]),"swete_native_position":greek_order.index(g)+1,"candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
    controls=[]
    for x,label,clause,greek in CONTROLS:
        g=mapping[x]
        if normalize(clause) not in normalize(hb[x]) or greek not in gr[g]:raise ValueError("control anchor drift "+x+" "+label+" | "+normalize(hb[x])+" | "+gr[g])
        controls.append({"reference":"Exod."+x,"claim":label,"hebrew_clause_unpointed":clause,"swete_native_reference":g,"swete_phrase":greek,"hebrew_witness_sha256":sha(hb[x].encode()),"swete_witness_sha256":sha(gr[g].encode())})
    repeats=["λαὸς περιούσιος ἀπὸ πάντων τῶν ἐθνῶν","ἐμὴ γάρ ἐστιν πᾶσα ἡ γῆ","βασίλειον ἱεράτευμα καὶ ἔθνος ἅγιον"]
    for phrase in repeats:
        if phrase not in gr["23.22"] or phrase not in gp["19.5"]+" "+gp["19.6"]:raise ValueError("repeat phrase drift "+phrase)
    nt=nt_witnesses();lookup={r["reference"]:r["joined_text"] for r in nt}
    for r,s in [("Heb 9:20","Τοῦτο τὸ αἷμα τῆς διαθήκης"),("Heb 9:19","τὸ βιβλίον καὶ πάντα τὸν λαὸν"),("Heb 9:22","σχεδὸν"),("Gal 3:19","ἀγγέλων"),("Heb 12:24","διαθήκης νέας μεσίτῃ")]:
        if normalize(s) not in normalize(lookup[r]):raise ValueError("reception phrase drift "+r)
    edges=[{"source":a,"target":b,"relation":c,"scope":d} for a,b,c,d in EDGES if a[5:] in hb and b in lookup]
    if len(edges)!=len(EDGES):raise ValueError("edge drift")
    formal=(ROOT/"formal/RestitutionCovenantRatification.lean").read_text(encoding="utf-8")
    if re.findall(r"^theorem (\w+)",formal,re.M)!=list(FORMAL):raise ValueError("formal surface drift")
    mapped=[{"theorem":k,"source_references":["Exod."+r for r in v],"scope":"defined scoped model; not proof of interpretive premises","witnesses":[{"reference":r,"hebrew_sha256":sha(hb[r].encode()),"swete_native_reference":mapping[r],"swete_sha256":sha(gr[mapping[r]].encode())} for r in v]} for k,v in FORMAL.items()]
    return {"schema_version":1,"checkpoint":"063","base_checkpoint":"062","book":"Exodus","source_registry":"sources/exodus-ratification/registry.json","source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},
      "alignment":{"hebrew_native_order":expected,"swete_native_order":greek_order,"mapping":{x:mapping[x] for x in expected},"note":"Hebrew 22:1–30 = Swete 22:2–31; Hebrew 21:37 / Swete 22:1 reused as contextual witness only"},
      "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(expected),"greek_rows":len(greek_order),"shifted_labels":sum(x!=mapping[x] for x in expected),"source_controls":len(controls),"nt_reception_verses":len(nt),"nt_reception_tokens":sum(x["token_count"] for x in nt),"formal_theorems":len(mapped)},
      "release":"BLOCKED","human_approved":0,"prior_context":{"restitution":{"hebrew":ev("21.37",hb["21.37"]),"swete":ev("22.1",gr["22.1"])},"greek_repeat":{"reference":"23.22","earlier_swete":[ev("19.5",gp["19.5"]),ev("19.6",gp["19.6"])],"shared_phrases":repeats,"note":"Swete addition; not inserted in Hebrew candidate"}},
      "source_controls":controls,"reception_edges":edges,"formal_mapping":mapped,"decisions":ds,"nt_reception_witnesses":nt}
def render(d):
    lines=["# Judean Christian Scriptures — Exodus 22–24","","**Checkpoint 063 — Hebrew-primary translation candidate.**","","‡ marks bounded-open decisions; Hebrew-native numbering. Hebrew 22:1–30 corresponds to Swete 22:2–31.",""]
    last=None
    for row in d["decisions"]:
        _,c,v=row["reference"].split(".")
        if c!=last:lines.extend(["## Exodus "+c,""]);last=c
        lines.extend(["**"+v+("‡" if row["status"]=="O" else "")+"** "+row["candidate"],""])
    return "\n".join(lines)
def dump(x):return json.dumps(x,ensure_ascii=False,indent=2)+"\n"
def main():
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    d=generate()
    for path,content in {REGISTRY:dump(registry()),OUT:dump(d),DRAFT:render(d)}.items():
        if a.check:
            if path.read_text(encoding="utf-8")!=content:raise SystemExit("drift: "+str(path))
        else:path.write_text(content,encoding="utf-8")
    print(d["metrics"])
if __name__=="__main__":main()
