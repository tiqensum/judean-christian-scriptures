"""Checkpoint 067: Exodus 34–36, native Swete order and Hebrew instruction/execution comparison."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-renewal"
OUT=ROOT/"evidence/exodus-renewal.json"
DRAFT=ROOT/"translation/exodus-34-36-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-34-36.tsv","Swete-Exodus-34-36.tsv","Greek-2Cor3-14-18.txt","OSHB-Exodus-26-plan.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Corpus/ExodusFoundation/Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","Lean 0.84.0","native Exodus 34–36"),
 NAMES[1]:("Corpus/ExodusFoundation/Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek","Lean 0.84.0","native Exodus 34–36 all rows in source order"),
 NAMES[2]:("sources/divine-sonship/greek-selected.txt","9462520a2a1bf25c5b11f91e30d2a14afc1203d4246b6eab0bc584196b29407e","Nestle 1904 Greek New Testament verse witness","JCS 038 via 066","2 Cor 3:14–18; exact retained verse lines; parent full edition blob 7d8c4fb1ec10a23e6d5bdc2f7fd14f680dd6379a"),
 NAMES[3]:("sources/exodus-sanctuary/OSHB-Exodus-25-27.tsv","6593704cb23bf015dfb35b0a50dcdc0b21616b0a25648d060c594bb44acfb655","Westminster Leningrad Codex via OSHB","JCS 064 via 066","Exodus 26 instructions")}
PINNED=dict(zip(NAMES[:4],["3ac415bef79e27bd8668f757c3daa192cc0e39562e16dd1fa55971715622e9b4","44b1715c51e616252cf08bba274f8ba12651226d142513c403b169f0f0c9ccdf","0eace56ffce8bf0a0b5876f1fb07fa2434666cbc589aacfbd7237ca14d802f40","1d97f93a8729f50b9ac469028d1fe070be829ff95b15f3185f4d0ca08245ae18"]))
EXPECTED=[f"{c}.{v}" for c,n in [(34,35),(35,35),(36,38)] for v in range(1,n+1)]
ABSENT={"35.8","35.18"}|{f"36.{i}" for i in range(10,34)}
GREEK_ORDER=[f"34.{i}" for i in range(1,36)]+[f"35.{i}" for i in [1,2,3,4,5,6,7,9,10,11,12,17,13,14,16,19,15]+list(range(20,36))]+[f"36.{i}" for i in range(1,10)]+["36.35","36.36a","36.37","36.38","36.34,36b"]
MAPPING={r:(None if r in ABSENT else {"36.34":"36.34,36b","36.36":"36.36a"}.get(r,r)) for r in EXPECTED}
GROUPS=[
 {"hebrew":[f"35.{i}" for i in range(8,20)],"swete":[f"35.{i}" for i in [9,10,11,12,17,13,14,16,19,15]],"note":"Swete 35:8 and 35:18 absent; oil/incense overlap 35:17 and 35:15, but no full 35:8; reordered 17,13,14,16,19,15. No fictional primary rows."},
 {"hebrew":["36.7","36.8"],"swete":["36.7","36.8"],"note":"Worker-introduction clause at end of Swete 36:7; 36:8 short curtain count."},
 {"hebrew":[f"36.{i}" for i in range(10,39)],"swete":["36.35","36.36a","36.37","36.38","36.34,36b"],"note":"24 native primary labels 36:10–33 absent. Combined 36:34,36b is placed last with overlapping rings, bars, pillars, clasps, bases and capitals; exact dimension clauses not restored. 36:36 split; native joint row linked without treating every clause as equivalent."}]
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(n):
 with (SOURCE/n).open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def norm(s):return "".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c) and c.isalpha()).casefold()
def registry():
 return {"schema_version":1,"checkpoint":"067","sources":[{"path":"sources/exodus-renewal/"+n,"edition":ed,"parent_path":p,"parent_sha256":h,"parent_checkpoint":b,"selection":s,"selection_sha256":PINNED[n],"role":"exact local corpus projection; retained NT and plan references not new independent manuscripts"} for n,(p,h,ed,b,s) in PARENTS.items()],"attribution":"Hebrew: Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def edition(n):
 rs=rows(n);refs=[r["chapter"]+"."+r["verse"] for r in rs]
 if refs!=(GREEK_ORDER if n==NAMES[1] else EXPECTED):raise ValueError("reference sequence drift "+n)
 return dict(zip(refs,[r["text"] for r in rs]))
def ev(r,txt):return {"native_reference":r,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
CONTROLS=[
 ("34.1","replacement","שני לחת אבנים כראשנים","34.1","δύο πλάκας λιθίνας"),
 ("34.1","divine_writing_promise","וכתבתי על הלחת","34.1","γράψω ἐπὶ τῶν πλακῶν"),
 ("34.3","approach_restriction","ואיש לא יעלה עמך","34.3","μηδεὶς ἀναβήτω μετὰ σοῦ"),
 ("34.4","cut_two","ויפסל שני לחת אבנים","34.4","ἐλάξευσεν δύο πλάκας λιθίνας"),
 ("34.5","cloud_presence","וירד יהוה בענן","34.5","κατέβη Κύριος ἐν νεφέλῃ"),
 ("34.6","compassion_grace","אל רחום וחנון","34.6","οἰκτείρμων καὶ ἐλεήμων"),
 ("34.6","slow_anger","ארך אפים","34.6","μακρόθυμος"),
 ("34.6","love_truth","ורב חסד ואמת","34.6","πολυέλεος καὶ ἀληθινός"),
 ("34.7","love_thousands","נצר חסד לאלפים","34.7","ἔλεος εἰς χιλιάδας"),
 ("34.7","three_offenses","נשא עון ופשע וחטאה","34.7","ἀφαιρῶν ἀνομίας καὶ ἀδικίας καὶ ἁμαρτίας"),
 ("34.7","no_clearance","ונקה לא ינקה","34.7","οὐ καθαριεῖ τὸν ἔνοχον"),
 ("34.7","visitation","פקד עון אבות על בנים","34.7","ἐπάγων ἀνομίας πατέρων ἐπὶ τέκνα"),
 ("34.7","generations","על שלשים ועל רבעים","34.7","τρίτην καὶ τετάρτην γενεάν"),
 ("34.9","presence_petition","ילך נא אדני בקרבנו","34.9","συνπορευθήτω ὁ κύριός μου"),
 ("34.9","pardon_inheritance","וסלחת לעוננו ולחטאתנו ונחלתנו","34.9","ἐσόμεθα σοί"),
 ("34.10","covenant_response","הנה אנכי כרת ברית","34.10","Ἰδοὺ ἐγὼ τίθημί σοι διαθήκην"),
 ("34.12","covenant_snare","פן תכרת ברית ליושב הארץ","34.12","μή ποτε θῇς διαθήκην"),
 ("34.13","cult_objects","את מזבחתם תתצון","34.13","τοὺς βωμοὺς αὐτῶν καθελεῖτε"),
 ("34.14","exclusive_worship","לא תשתחוה לאל אחר","34.14","οὐ γὰρ μὴ προσκυνήσητε θεοῖς ἑτέροις"),
 ("34.14","jealous_name","יהוה קנא שמו אל קנא הוא","34.14","θεὸς ζηλωτής"),
 ("34.15","sacrifice_entanglement","וקרא לך ואכלת מזבחו","34.15","καλέσωσίν σε καὶ φάγῃς"),
 ("34.16","intermarriage_entanglement","ולקחת מבנתיו לבניך","34.16","λάβῃς τῶν θυγατέρων αὐτῶν τοῖς υἱοῖς σου"),
 ("34.16","enticed_sons","והזנו את בניך אחרי אלהיהן","34.16","ἐκπορνεύσωσιν οἱ υἱοί σου"),
 ("34.17","cast_gods","אלהי מסכה לא תעשה לך","34.17","θεοὺς χωνευτοὺς οὐ ποιήσεις"),
 ("34.18","unleavened_seven","שבעת ימים תאכל מצות","34.18","ἑπτὰ ἡμέρας φάγῃ ἄζυμα"),
 ("34.19","firstborn","כל פטר רחם לי","34.19","πᾶν διανοῖγον μήτραν"),
 ("34.20","donkey_alternative","ואם לא תפדה וערפתו","34.20","τιμὴν δώσεις"),
 ("34.20","sons_redeemed","כל בכור בניך תפדה","34.20","πᾶν πρωτότοκον τῶν υἱῶν σου λυτρώσῃ"),
 ("34.21","labor_six","ששת ימים תעבד","34.21","ἓξ ἡμέρας ἐργᾷ"),
 ("34.21","plow_harvest_cease","בחריש ובקציר תשבת","34.21","τῷ σπόρῳ καὶ τῷ ἀμήτῳ κατάπαυσις"),
 ("34.22","ingathering_turn","וחג האסיף תקופת השנה","34.22","συναγωγῆς μεσοῦντος τοῦ ἐνιαυτοῦ"),
 ("34.23","three_appearances","שלש פעמים בשנה יראה כל זכורך","34.23","τρεῖς καιροὺς τοῦ ἐνιαυτοῦ"),
 ("34.24","land_promise","ולא יחמד איש את ארצך","34.24","οὐκ ἐπιθυμήσει οὐδεὶς τῆς γῆς σου"),
 ("34.26","kid_milk_variant","לא תבשל גדי בחלב אמו","34.26","οὐ προσοίσεις ἄρνα"),
 ("34.27","moses_writing_command","כתב לך את הדברים האלה","34.27","Γράψον σεαυτῷ τὰ ῥήματα ταῦτα"),
 ("34.27","covenant_parties","כרתי אתך ברית ואת ישראל","34.27","διαθήκην καὶ τῷ Ἰσραήλ"),
 ("34.28","forty_days","ארבעים יום וארבעים לילה","34.28","τεσσεράκοντα ἡμέρας καὶ τεσσεράκοντα νύκτας"),
 ("34.28","ten_words","את דברי הברית עשרת הדברים","34.28","τοὺς δέκα λόγους"),
 ("34.29","moses_unaware","ומשה לא ידע כי קרן עור פניו","34.29","Μωσῆς οὐκ ᾔδει ὅτι δεδόξασται"),
 ("34.30","others_observed","וירא אהרן וכל בני ישראל את משה","34.30","ἴδεν Ἀαρὼν καὶ πάντες οἱ πρεσβύτεροι"),
 ("34.30","approach_fear","וייראו מגשת אליו","34.30","ἐφοβήθησαν ἐγγίσαι"),
 ("34.32","instructions_delivered","ויצום את כל אשר דבר יהוה אתו","34.32","ἐνετείλατο αὐτοῖς πάντα"),
 ("34.33","veil_after_speech","ויכל משה מדבר אתם ויתן על פניו מסוה","34.33","κατέπαυσεν λαλῶν πρὸς αὐτούς"),
 ("34.34","remove_veil","יסיר את המסוה עד צאתו","34.34","περιῃρεῖτο τὸ κάλυμμα"),
 ("34.34","speak_after_exit","ויצא ודבר אל בני ישראל","34.34","ἐξελθὼν ἐλάλει"),
 ("34.35","face_moses","וראו בני ישראל את פני משה","34.35","ἴδον οἱ υἱοὶ Ἰσραὴλ τὸ πρόσωπον Μωσῆ"),
 ("34.35","veil_replaced","והשיב משה את המסוה על פניו","34.35","περιέθηκεν Μωυσῆς κάλυμμα"),
 ("35.2","sabbath_guard","וביום השביעי יהיה לכם קדש שבת שבתון","35.2","τῇ δὲ ἡμέρᾳ τῇ ἑβδόμῃ κατάπαυσις"),
 ("35.3","fire_guard","לא תבערו אש בכל משבתיכם","35.3","οὐ καύσετε πῦρ"),
 ("35.5","willing_heart","כל נדיב לבו","35.5","πᾶς ὁ καταδεχόμενος τῇ καρδίᾳ"),
 ("35.8","absent_oil_spices","ושמן למאור ובשמים לשמן המשחה",None,None),
 ("35.10","skill_commission","וכל חכם לב בכם יבאו","35.10","πᾶς σοφὸς τῇ καρδίᾳ"),
 ("35.12","kapporet","ואת הכפרת ואת פרכת המסך","35.12","τὸ ἱλαστήριον αὐτῆς"),
 ("35.15","incense_oil_group","ואת שמן המשחה ואת קטרת הסמים","35.15","τὸ ἔλαιον τοῦ χρίσματος"),
 ("35.17","court_group","את קלעי החצר","35.17","τὰ ἱστία τῆς αὐλῆς"),
 ("35.18","absent_pegs","את יתדת המשכן ואת יתדת החצר",None,None),
 ("35.21","willing_spirit","וכל אשר נדבה רוחו אתו","35.21","ὅσοις ἔδοξεν τῇ ψυχῇ αὐτῶν"),
 ("35.22","men_women_variant","ויבאו האנשים על הנשים","35.22","οἱ ἄνδρες παρὰ τῶν γυναικῶν"),
 ("35.25","women_skilled","וכל אשה חכמת לב בידיה טוו","35.25","πᾶσα γυνὴ σοφὴ τῇ διανοίᾳ"),
 ("35.26","women_wise_willing","וכל הנשים אשר נשא לבן אתנה בחכמה","35.26","ἔδοξεν τῇ διανοίᾳ αὐτῶν ἐν σοφίᾳ"),
 ("35.29","freewill_both","כל איש ואשה אשר נדב לבם אתם","35.29","πᾶς ἀνὴρ καὶ γυνὴ"),
 ("35.30","named_bezalel","קרא יהוה בשם בצלאל","35.30","ἀνακέκληκεν ὁ θεὸς ἐξ ὀνόματος"),
 ("35.31","spirit_scope","רוח אלהים בחכמה בתבונה ובדעת","35.31","πνεῦμα σοφίας καὶ συνέσεως"),
 ("35.34","teach_both","ולהורת נתן בלבו הוא ואהליאב","35.34","προβιβάσαι γε ἔδωκεν"),
 ("35.35","both_heart_wisdom","מלא אתם חכמת לב","35.35","ἐνέπλησεν αὐτοὺς σοφίας"),
 ("36.1","work_command","לכל אשר צוה יהוה","36.1","κατὰ πάντα ὅσα συνέταξεν Κύριος"),
 ("36.2","wise_willing","כל אשר נשאו לבו לקרבה אל המלאכה","36.2","τοὺς ἑκουσίως βουλομένους"),
 ("36.3","morning_offering","נדבה בבקר בבקר","36.3","τὰ προσφερόμενα"),
 ("36.4","worker_report_origin","ויבאו כל החכמים העשים","36.4","παρεγίνοντο πάντες οἱ σοφοὶ"),
 ("36.5","excess_report","מרבים העם להביא מדי העבדה","36.5","Πλῆθος φέρει ὁ λαὸς"),
 ("36.6","halt_contribution","ויכלא העם מהביא","36.6","ἐκωλύθη ὁ λαὸς ἔτι προσφέρειν"),
 ("36.7","sufficiency_surplus","דים לכל המלאכה לעשות אתה והותר","36.7","ἱκανὰ εἰς τὴν κατασκευὴν"),
 ("36.8","ten_curtains","עשר יריעת","36.8","δέκα αὐλαίας"),
 ("36.8","workers_group","כל חכם לב בעשי המלאכה","36.7","πᾶς σοφὸς ἐν τοῖς ἐργαζομένοις"),
 ("36.9","curtain_length","שמנה ועשרים באמה","36.9","ὀκτὼ καὶ εἴκοσι πήχεων"),
 ("36.9","four_width","ורחב ארבע באמה","36.9","τεσσάρων πηχῶν τὸ εὖρος"),
 ("36.10","two_five_groups","ויחבר את חמש היריעת",None,None),
 ("36.12","fifty_loops","חמשים ללאת עשה",None,None),
 ("36.13","fifty_gold_clasps","ויעש חמשים קרסי זהב",None,None),
 ("36.14","eleven_goat_curtains","עשתי עשרה יריעת",None,None),
 ("36.15","goat_dimensions","שלשים באמה וארבע אמות רחב",None,None),
 ("36.16","five_six_groups","את חמש היריעת לבד ואת שש היריעת לבד",None,None),
 ("36.18","fifty_bronze_clasps","קרסי נחשת חמשים",None,None),
 ("36.23","south_twenty","עשרים קרשים לפאת נגב",None,None),
 ("36.24","south_forty","וארבעים אדני כסף",None,None),
 ("36.25","north_twenty","לפאת צפון עשה עשרים קרשים",None,None),
 ("36.26","north_forty","וארבעים אדניהם כסף",None,None),
 ("36.27","rear_six","ימה עשה ששה קרשים",None,None),
 ("36.28","corner_two","ושני קרשים עשה",None,None),
 ("36.30","rear_eight_sixteen","שמנה קרשים ואדניהם כסף ששה עשר אדנים",None,None),
 ("36.34","gold_bars_group","ויצף את הבריחם זהב","36.34,36b","ἐχρύσωσεν τοὺς μοχλοὺς χρυσίῳ"),
 ("36.35","veil_cherubim","מעשה חשב עשה אתה כרבים","36.35","ἔργον ὑφάντου χερουβείμ"),
 ("36.36","four_silver","ארבעה אדני כסף","36.36a","τέσσαρες ἀργυραῖ"),
 ("36.37","door_screen","ויעש מסך לפתח האהל","36.37","τὸ καταπέτασμα τῆς θύρας"),
 ("36.38","five_bronze","ואדניהם חמשה נחשת","36.38","αἱ βάσεις αἱ πέντε χαλκαῖ")]
FORMAL={'compassion_proclaimed': ['34.6'], 'graciousness_proclaimed': ['34.6'], 'slow_anger_proclaimed': ['34.6'], 'steadfast_love_proclaimed': ['34.6'], 'faithfulness_proclaimed': ['34.6'], 'bearing_and_non_clearance_named': ['34.7'], 'all_three_offense_terms_named': ['34.7'], 'visitation_distinct': ['34.7'], 'both_sets_stone': ['34.1', '34.4'], 'replacement_two': ['34.1', '34.4'], 'replacement_not_first': ['34.1', '34.4'], 'first_broken': ['34.1', '34.4'], 'writing_promise_distinct_from_command': ['34.1', '34.27', '34.28'], 'covenant_warning_named': ['34.12', '34.15'], 'worship_warning_named': ['34.14', '34.15'], 'sacrifice_warning_named': ['34.15'], 'marriage_warning_named': ['34.16'], 'enticement_warning_named': ['34.16'], 'plowing_not_seventh': ['34.21'], 'harvest_not_seventh': ['34.21'], 'sanctuary_not_seventh': ['35.2', '35.10'], 'named_work_same_day_guard': ['34.21', '35.2', '35.10'], 'three_appearances': ['34.23', '34.24'], 'veil_removed_before_yhwh': ['34.34'], 'speech_precedes_veil': ['34.33', '34.34', '34.35'], 'veil_after_speech': ['34.33', '34.34', '34.35'], 'visibility_then_cover': ['34.33', '34.34', '34.35'], 'shining_face_moses': ['34.29', '34.30', '34.35'], 'shining_face_not_yhwh': ['34.29', '34.30', '34.35'], 'radiance_before_self_awareness': ['34.29'], 'others_observed': ['34.30'], 'self_report_not_required_for_observation': ['34.29', '34.30'], 'willing_donor_without_skill_possible': ['35.5', '35.21', '35.29', '36.2'], 'artisan_guard_implies_willing': ['36.2'], 'artisan_guard_implies_skill': ['36.2'], 'bezalel_named_teacher': ['35.34'], 'oholiab_named_teacher': ['35.34'], 'both_named_teachers': ['35.34'], 'excess_implies_sufficiency': ['36.5', '36.7'], 'no_request_at_sufficiency': ['36.5', '36.6', '36.7'], 'request_when_short': ['36.5', '36.7'], 'surplus_possible': ['36.5', '36.7'], 'inner_curtains_ten': ['36.8', '36.10'], 'goat_curtains_eleven': ['36.14', '36.16'], 'outer_longer': ['36.9', '36.15'], 'width_four': ['36.9', '36.15'], 'both_clasp_counts_fifty': ['36.13', '36.18'], 'side_sockets_forty': ['36.23', '36.24', '36.25', '36.26'], 'rear_boards_eight': ['36.27', '36.28', '36.30'], 'rear_sockets_sixteen': ['36.27', '36.28', '36.30'], 'veil_four_supports': ['36.36'], 'entrance_five_supports': ['36.38'], 'partition_socket_materials_distinct': ['36.36', '36.38']}
# Explicit diagnostic phrase pairs; repeated language, not blanket equality of the chapters.
PLAN_PAIRS=[
 ("26.1","36.8","ten inner curtains","עשר יריעת","עשר יריעת"),
 ("26.2","36.9","28 cubits and width four","שמנה ועשרים באמה ורחב ארבע באמה","שמנה ועשרים באמה ורחב ארבע באמה"),
 ("26.3","36.10","two five-curtain sets","וחמש יריעת","וחמש יריעת"),
 ("26.4","36.11","blue loops","ללאת תכלת","ללאת תכלת"),
 ("26.5","36.12","fifty loops each","חמשים ללאת","חמשים ללאת"),
 ("26.6","36.13","fifty gold clasps","חמשים קרסי זהב","חמשים קרסי זהב"),
 ("26.7","36.14","eleven goat curtains","עשתי עשרה יריעת","עשתי עשרה יריעת"),
 ("26.8","36.15","outer length thirty","שלשים באמה","שלשים באמה"),
 ("26.9","36.16","five plus six sets; fold instruction not repeated","את חמש היריעת לבד ואת שש היריעת לבד","את חמש היריעת לבד ואת שש היריעת לבד"),
 ("26.10","36.17","fifty loops","חמשים ללאת","חמשים ללאת"),
 ("26.11","36.18","fifty bronze clasps","קרסי נחשת חמשים","קרסי נחשת חמשים"),
 ("26.14","36.19","two skin covers","ומכסה ערת תחשים מלמעלה","ומכסה ערת תחשים מלמעלה"),
 ("26.15","36.20","acacia boards","עצי שטים עמדים","עצי שטים עמדים"),
 ("26.16","36.21","one and a half width","ואמה וחצי האמה","ואמה וחצי האמה"),
 ("26.17","36.22","two tenons","שלבת","שלבת"),
 ("26.18","36.23","twenty south boards","עשרים קרש","עשרים קרשים"),
 ("26.19","36.24","forty silver sockets","וארבעים אדני כסף","וארבעים אדני כסף"),
 ("26.20","36.25","north side","לפאת צפון","לפאת צפון"),
 ("26.21","36.26","forty northern sockets","וארבעים אדניהם כסף","וארבעים אדניהם כסף"),
 ("26.22","36.27","six west boards","ששה קרשים","ששה קרשים"),
 ("26.23","36.28","two corner boards","ושני קרשים","ושני קרשים"),
 ("26.24","36.29","one ring","אל הטבעת האחת","אל הטבעת האחת"),
 ("26.25","36.30","eight boards sixteen sockets","שמנה קרשים ואדניהם כסף ששה עשר אדנים","שמנה קרשים ואדניהם כסף ששה עשר אדנים"),
 ("26.26","36.31","five bars","חמשה לקרשי","חמשה לקרשי"),
 ("26.27","36.32","five rear bars","וחמשה בריחם לקרשי צלע המשכן לירכתים ימה","וחמשה בריחם לקרשי המשכן לירכתים ימה"),
 ("26.28","36.33","end-to-end bar","מן הקצה אל הקצה","מן הקצה אל הקצה"),
 ("26.29","36.34","gold bar holders","בתים לבריחם","בתים לבריחם"),
 ("26.31","36.35","cherubim veil","כרבים","כרבים"),
 ("26.32","36.36","four pillars and silver sockets","ארבעה אדני כסף","ארבעה אדני כסף"),
 ("26.36","36.37","entrance screen","מסך לפתח האהל","מסך לפתח האהל"),
 ("26.37","36.38","five bronze sockets","חמשה אדני נחשת","אדניהם חמשה נחשת")]
PLAN_UNMATCHED=["26.12","26.13","26.30","26.33","26.34","26.35"]
EDGES=[
 ("34.33","2 Cor 3:14","later veil metaphor","Paul connects a veil with reading the old covenant and its removal in Christ. Exodus describes a physical sequence.","τὸ αὐτὸ κάλυμμα"),
 ("34.33","2 Cor 3:15","veil on heart","Paul locates the veil on the heart when Moses is read; distinct from Exodus's literal veil.","κάλυμμα ἐπὶ τὴν καρδίαν"),
 ("34.34","2 Cor 3:16","verbal reception","Removal of veil on turning toward Lord echoes Swete 34:34; preserve shift in subject and context.","περιαιρεῖται τὸ κάλυμμα"),
 ("34.34","2 Cor 3:17","spirit and freedom","Paul names Lord, spirit and freedom in this discourse; not an equation inserted into Exodus.","οὗ δὲ τὸ Πνεῦμα Κυρίου"),
 ("34.29","2 Cor 3:18","glory and transformation","Unveiled face, glory and transformation in Paul relate to Moses' shining appearance without asserting identical events.","ἀνακεκαλυμμένῳ προσώπῳ")]
def nt_witnesses():
 result=[]
 for line in (SOURCE/NAMES[2]).read_text(encoding="utf-8").splitlines():
  ref,body=line.split(" ",1)
  result.append({"reference":"2 Cor 3:"+str(int(ref[-2:])),"native_reference":ref,"text":body,"sha256":sha(line.encode()),"witness_kind":"exact retained verse line","source":NAMES[2]})
 if [x["native_reference"] for x in result]!=[f"08.03.{i:02d}" for i in range(14,19)]:raise ValueError("NT reference drift")
 return result
def plan_alignment(hb):
 raw=rows(NAMES[3]); refs=[r["chapter"]+"."+r["verse"] for r in raw]
 if refs!=[f"26.{i}" for i in range(1,38)]:raise ValueError("plan sequence drift")
 plan=dict(zip(refs,[r["text"] for r in raw]))
 result=[]
 for a,b,label,x,y in PLAN_PAIRS:
  if norm(x) not in norm(plan[a]) or norm(y) not in norm(hb[b]):raise ValueError("plan anchor "+a+" "+b+" | "+plan[a]+" | "+hb[b])
  result.append({"plan":ev(a,plan[a]),"execution":ev(b,hb[b]),"relation":label,"plan_anchor_unpointed":x,"execution_anchor_unpointed":y})
 if set(plan)!={a for a,_,_,_,_ in PLAN_PAIRS}|set(PLAN_UNMATCHED):raise ValueError("plan coverage drift")
 return {"pairs":result,"instruction_only_in_this_comparison":[ev(r,plan[r]) for r in PLAN_UNMATCHED],"note":"Instruction clauses not individually repeated here are retained; some assembly instructions await Exodus 40 comparison. No inference of failed execution from silence."}
def generate():
 for n,h in PINNED.items():
  if sha((SOURCE/n).read_bytes())!=h:raise ValueError("pinned projection drift "+n)
 hb,gr=edition(NAMES[0]),edition(NAMES[1])
 used={v for v in MAPPING.values() if v}
 supplemental={r for g in GROUPS for r in g["swete"]}-used
 if set(gr)!=used|supplemental or supplemental or len(used)!=82:raise ValueError("native row coverage drift")
 rs=rows(NAMES[4])
 if [r["reference"] for r in rs]!=EXPECTED:raise ValueError("decision sequence mismatch")
 ds=[]
 for r in rs:
  x=r["reference"];g=MAPPING[x]
  if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]:raise ValueError("bad decision "+x)
  links=next((z["swete"] for z in GROUPS if x in z["hebrew"]),[g] if g else [])
  ds.append({"reference":"Exod."+x,"status":r["status"],"candidate":r["candidate"],"basis_and_alternatives":r["basis_and_alternatives"],"hebrew":ev(x,hb[x]),"swete":ev(g,gr[g]) if g else {"status":"ABSENT","native_reference":None,"text":None},"swete_group_references":links,"candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
 controls=[]
 for x,label,h,g,s in CONTROLS:
  if norm(h) not in norm(hb[x]) or (g and s not in gr[g]) or (not g and MAPPING[x] is not None):raise ValueError("control anchor drift "+x+" "+label+" | "+hb[x]+" | "+str(gr.get(g)))
  controls.append({"reference":"Exod."+x,"claim":label,"hebrew_clause_unpointed":h,"swete_native_reference":g,"swete_phrase":s,"hebrew_witness_sha256":sha(hb[x].encode()),"swete_witness_sha256":sha(gr[g].encode()) if g else None})
 plan=plan_alignment(hb);nt=nt_witnesses();lookup={r["reference"]:r["text"] for r in nt}
 edges=[]
 for a,b,c,d,s in EDGES:
  if a not in hb or norm(s) not in norm(lookup[b]):raise ValueError("reception anchor "+b)
  edges.append({"source":"Exod."+a,"target":b,"relation":c,"scope":d,"nt_anchor":s})
 formal=(ROOT/"formal/CovenantRenewalMercyConstruction.lean").read_text()
 if re.findall(r"^theorem (\w+)",formal,re.M)!=list(FORMAL):raise ValueError("formal surface drift")
 mapped=[{"theorem":k,"source_references":["Exod."+r for r in v],"scope":"scoped named predicate, conditional, sequence, or count model, not proof of interpretive premises","witnesses":[{"reference":r,"hebrew_sha256":sha(hb[r].encode()),"swete_native_reference":MAPPING[r],"swete_sha256":sha(gr[MAPPING[r]].encode()) if MAPPING[r] else None} for r in v]} for k,v in FORMAL.items()]
 return {"schema_version":1,"checkpoint":"067","base_checkpoint":"066","book":"Exodus","source_registry":"sources/exodus-renewal/registry.json","source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},
 "alignment":{"hebrew_native_order":EXPECTED,"swete_native_order":GREEK_ORDER,"mapping":MAPPING,"groups":GROUPS,"supplemental_swete":[ev(r,gr[r]) for r in sorted(supplemental)],"note":"Swete 35:8,18 and 36:10–33 absent as native labels; native 35:17,13,14,16,19,15 order; split 36:36a and combined 36:34,36b retained last."},
 "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"paired_rows":len(used),"absent_primary":len(ABSENT),"reordered_groups":2,"group_alignments":len(GROUPS),"supplemental_rows":len(supplemental),"source_controls":len(controls),"nt_reception_verses":len(nt),"plan_execution_pairs":len(plan["pairs"]),"plan_instruction_only":len(plan["instruction_only_in_this_comparison"]),"formal_theorems":len(mapped)},
 "release":"BLOCKED","human_approved":0,"plan_execution":plan,"reception_gap":"2 Cor 3:7–13 not retained in the pinned local verse projection; exact witness needed in reconciliation.","source_controls":controls,"reception_edges":edges,"formal_mapping":mapped,"decisions":ds,"nt_reception_witnesses":nt}
def render(d):
 lines=["# Judean Christian Scriptures — Exodus 34–36","","**Checkpoint 067 — Hebrew-primary translation candidate.**","","‡ marks bounded-open decisions; Hebrew-native numbering. Swete native label gaps and reordered construction groups are explicit in the ledger.",""]
 last=None
 for row in d["decisions"]:
  _,c,v=row["reference"].split(".")
  if c!=last:lines.extend(["## Exodus "+c,""]);last=c
  lines.extend(["**"+v+("‡" if row["status"]=="O" else "")+"** "+row["candidate"],""])
 return "\n".join(lines)
def dump(x):return json.dumps(x,ensure_ascii=False,indent=2)+"\n"
def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args();d=generate()
 for path,content in {REGISTRY:dump(registry()),OUT:dump(d),DRAFT:render(d)}.items():
  if a.check:
   if path.read_text(encoding="utf-8")!=content:raise SystemExit("drift: "+str(path))
  else:path.write_text(content,encoding="utf-8")
 print(d["metrics"])
if __name__=="__main__":main()
