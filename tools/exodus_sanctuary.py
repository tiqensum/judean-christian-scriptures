"""Checkpoint 064: Hebrew-native Exodus 25–27 with explicit Swete groups."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-sanctuary"
OUT=ROOT/"evidence/exodus-sanctuary.json"
DRAFT=ROOT/"translation/exodus-25-27-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-25-27.tsv","Swete-Exodus-25-27.tsv","Nestle1904-Heb9-10-tokens.tsv","Nestle1904-Rom3-25-tokens.tsv","Nestle1904-Rev21-3-tokens.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Corpus/ExodusFoundation/Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","Lean 0.81.0","native Exodus 25–27"),
 NAMES[1]:("Corpus/ExodusFoundation/Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek","Lean 0.81.0","native Exodus 25–27, all labels"),
 NAMES[2]:("sources/abraham-offering/nestle1904-offering.tsv","89741b98c654c923fa2b78a52550573e6a06a96198a3db948a1112e09b6178b4","Nestle 1904 Greek New Testament token witness","JCS 063","Heb 9:1–12,23–24; 10:1,19–20"),
 NAMES[3]:("sources/election-justice/nestle1904-justice.tsv","7ee453d5305e4c7a9c516945a81f916be31653e0ec5a96bb575c7968bd694197","Nestle 1904 Greek New Testament token witness","JCS 063","Rom 3:25"),
 NAMES[4]:("sources/covenant-identity/nestle1904-covenant.tsv","c95bb51f7016acea64fe066a720f3a3f3c992cf8178aa6dea1c32d730ef621ff","Nestle 1904 Greek New Testament token witness","JCS 063","Rev 21:3")}
PINNED=dict(zip(NAMES[:5],["6593704cb23bf015dfb35b0a50dcdc0b21616b0a25648d060c594bb44acfb655","8e2abd722f90c262430ebe13fa43d4730d50cafb9af14409ec9c1a59c7c3c3b0","dd7f05eb62e1732482227c3702188d2aa874a2af2699d6700f7d2133d3ce9577","c49084cabc0b093cb8a245a0cc6287f027e0c0bea125976a4c8d38f1e0080522","240089b5ef2a99e9d1eb3d192f61ffe2e9fb9ec104a1f8a10293bdeaba6bdf4d"]))
EXPECTED=[f"{c}.{v}" for c,n in [(25,40),(26,37),(27,21)] for v in range(1,n+1)]
GREEK_ORDER=EXPECTED[:5]+EXPECTED[6:33]+["25.34a","25.35","25.34b"]+EXPECTED[35:]
MAPPING={r:(None if r=="25.6" else "25.34a" if r=="25.34" else r) for r in EXPECTED}
GROUPS=[
 {"hebrew":["25.24","25.25"],"swete":["25.24","25.25"],"note":"molding/frame clauses redistributed; paired primary rows are locators, not isolated equivalence"},
 {"hebrew":["25.26","25.27"],"swete":["25.26","25.27"],"note":"ring placement and under-frame wording span group"},
 {"hebrew":["25.34","25.35"],"swete":["25.34a","25.35","25.34b"],"note":"Greek 25:34b repeats four cups after 25:35; retained as supplemental group witness; pair clauses differ"}]
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(n):
 with (SOURCE/n).open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def norm(s):return "".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c) and c.isalpha()).casefold()
def registry():
 return {"schema_version":1,"checkpoint":"064","sources":[{"path":"sources/exodus-sanctuary/"+n,"edition":ed,"parent_path":p,"parent_sha256":h,"parent_checkpoint":b,"selection":s,"selection_sha256":PINNED[n],"role":"exact local corpus projection; retained NT references not new independent manuscripts"} for n,(p,h,ed,b,s) in PARENTS.items()],"attribution":"Hebrew: Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def edition(n):
 rs=rows(n);refs=[r["chapter"]+"."+r["verse"] for r in rs]
 if refs!=(GREEK_ORDER if n==NAMES[1] else EXPECTED):raise ValueError("reference sequence drift "+n)
 return dict(zip(refs,[r["text"] for r in rs]))
def ev(r,txt):return {"native_reference":r,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
# Each control declares an exact Hebrew clause and exact Greek locus; absent
# and group-specific clauses are checked independently of primary mapping.
CONTROLS=[
 ("25.2","willing_heart","אשר ידבנו לבו","25.2","οἷς ἂν δόξῃ τῇ καρδίᾳ"),
 ("25.5","tachash","וערת תחשים","25.5","δέρματα ὑακίνθινα"),
 ("25.6","oil_spices_absent","שמן למאר בשמים לשמן המשחה",None,None),
 ("25.7","stones_shifted","אבני מלאים לאפד ולחשן","25.7","εἰς τὴν ἐπωμίδα καὶ τὸν ποδήρη"),
 ("25.8","dwelling_appearance","ושכנתי בתוכם","25.8","ὀφθήσομαι ἐν ὑμῖν"),
 ("25.9","shown_pattern","תבנית המשכן ואת תבנית כל כליו","25.9","τὸ παράδειγμα τῆς σκηνῆς"),
 ("25.10","ark_dimensions","אמתים וחצי ארכו ואמה וחצי רחבו ואמה וחצי קמתו","25.10","δύο πήχεων καὶ ἡμίσους"),
 ("25.11","inside_outside_gold","מבית ומחוץ תצפנו","25.11","ἔξωθεν καὶ ἔσωθεν"),
 ("25.12","four_rings","ארבע טבעת זהב","25.12","τέσσαρες δακτυλίους χρυσοῦς"),
 ("25.14","carry_ark","לשאת את הארן בהם","25.14","αἴρειν τὴν κιβωτὸν"),
 ("25.15","poles_remain","לא יסרו ממנו","25.15","ἀκίνητοι"),
 ("25.16","testimony_inside","את העדת אשר אתן אליך","25.16","τὰ μαρτύρια"),
 ("25.17","kapporet_dimensions","כפרת זהב טהור אמתים וחצי ארכה ואמה וחצי רחבה","25.17","ἱλαστήριον ἐπίθεμα"),
 ("25.18","two_cherubim","שנים כרבים זהב","25.18","δύο χερουβεὶμ"),
 ("25.19","cherub_at_each_end","כרוב אחד מקצה מזה וכרוב אחד מקצה מזה","25.19","χεροὺβ εἷς"),
 ("25.20","wing_shadow","סככים בכנפיהם על הכפרת","25.20","συσκιάζοντες"),
 ("25.20","faces_to_cover","אל הכפרת יהיו פני הכרבים","25.20","εἰς τὸ ἱλαστήριον"),
 ("25.21","cover_above_ark","הכפרת על הארן מלמעלה","25.21","ἐπὶ τὴν κιβωτὸν ἄνωθεν"),
 ("25.22","appointed_meeting_variant","ונועדתי לך שם","25.22","γνωσθήσομαί σοι ἐκεῖθεν"),
 ("25.22","speech_from_between","ודברתי אתך מעל הכפרת מבין שני הכרבים","25.22","λαλήσω σοι ἄνωθεν τοῦ ἱλαστηρίου"),
 ("25.22","commission_to_israel","כל אשר אצוה אותך אל בני ישראל","25.22","πρὸς τοὺς υἱοὺς Ἰσραήλ"),
 ("25.23","table_material_variant","שלחן עצי שטים","25.23","τράπεζαν χρυσῆν χρυσίου καθαροῦ"),
 ("25.25","handbreadth_frame","מסגרת טפח","25.24","στεφάνην παλαιστοῦ"),
 ("25.25","frame_molding","זר זהב למסגרתו","25.25","στρεπτὸν κυμάτιον"),
 ("25.26","four_table_rings","ארבע טבעת זהב","25.26","τέσσαρες δακτυλίους χρυσοῦς"),
 ("25.27","carrying_sockets","לבתים לבדים לשאת את השלחן","25.27","θήκας τοῖς ἀναφορεῦσιν"),
 ("25.30","bread_presence","לחם פנים לפני תמיד","25.30","ἄρτους ἐνωπίους ἐναντίον μου διὰ παντός"),
 ("25.31","single_work","מקשה תעשה המנורה","25.31","τορευτὴν ποιήσεις τὴν λυχνίαν"),
 ("25.32","branches_six","וששה קנים יצאים מצדיה","25.32","ἓξ δὲ καλαμίσκοι"),
 ("25.33","three_per_branch","שלשה גבעים משקדים","25.33","τρεῖς κρατῆρες"),
 ("25.34","four_cups","ארבעה גבעים משקדים","25.34a","τέσσαρες κρατῆρες"),
 ("25.34","supplemental_repeat","ארבעה גבעים משקדים","25.34b","τέσσαρες κρατῆρες"),
 ("25.35","knob_pairs_variant","וכפתר תחת שני הקנים ממנה וכפתר תחת שני הקנים ממנה","25.35","σφαιρωτὴρ ὑπὸ τοὺς τέσσαρες"),
 ("25.36","one_hammered_work","כלה מקשה אחת זהב טהור","25.36","ἐξ ἑνὸς χρυσίου καθαροῦ"),
 ("25.37","seven_lamps","נרתיה שבעה","25.37","λύχνους αὐτῆς ἑπτά"),
 ("25.40","mountain_pattern","בתבניתם אשר אתה מראה בהר","25.40","τὸν τύπον τὸν δεδειγμένον"),
 ("26.1","ten_fabric_curtains","עשר יריעת","26.1","δέκα αὐλαίας"),
 ("26.2","uniform_inner_dimensions","שמנה ועשרים באמה ורחב ארבע","26.2","ὀκτὼ καὶ εἴκοσι πήχεων"),
 ("26.3","five_five","חמש היריעת תהיין חברת","26.3","πέντε δὲ αὐλαῖαι"),
 ("26.5","fifty_loops","חמשים ללאת","26.5","πεντήκοντα ἀγκύλας"),
 ("26.6","gold_clasps_unity","חמשים קרסי זהב","26.6","κρίκους πεντήκοντα χρυσοῦς"),
 ("26.6","one_dwelling","והיה המשכן אחד","26.6","ἔσται ἡ σκηνὴ μία"),
 ("26.7","eleven_hair_curtains","עשתי עשרה יריעת","26.7","ἕνδεκα δέρρεις"),
 ("26.8","outer_length","שלשים באמה ורחב ארבע","26.8","τριάκοντα πήχεων"),
 ("26.9","five_six","ואת שש היריעת לבד","26.9","τὰς ἓξ δέρρεις"),
 ("26.10","outer_loops","חמשים ללאת","26.10","ἀγκύλας πεντήκοντα"),
 ("26.11","bronze_clasps","קרסי נחשת חמשים","26.11","κρίκους χαλκοῦς πεντήκοντα"),
 ("26.12","half_surplus_variant","חצי היריעה העדפת","26.12","τὸ πλεονάζον"),
 ("26.13","one_each_side","האמה מזה והאמה מזה","26.13","πῆχυν ἐκ τούτου καὶ πῆχυν ἐκ τούτου"),
 ("26.14","skin_layers","ומכסה ערת תחשים מלמעלה","26.14","δέρματα ὑακίνθινα ἐπάνωθεν"),
 ("26.16","board_dimensions","עשר אמות ארך הקרש ואמה וחצי","26.16","δέκα πήχεων"),
 ("26.17","two_tenons","שתי ידות לקרש האחד","26.17","δύο ἀγκωνίσκους"),
 ("26.18","first_side_variant","לפאת נגבה תימנה","26.18","πρὸς βορρᾶν"),
 ("26.19","forty_sockets","ארבעים אדני כסף","26.19","τεσσεράκοντα βάσεις ἀργυρᾶς"),
 ("26.20","second_side_variant","לפאת צפון עשרים קרש","26.20","πρὸς νότον"),
 ("26.21","second_side_sockets","ארבעים אדניהם כסף","26.21","τεσσεράκοντα βάσεις"),
 ("26.22","rear_six","ימה תעשה ששה קרשים","26.22","ἓξ στύλους"),
 ("26.23","two_corner_boards","שני קרשים תעשה למקצעת","26.23","δύο στύλους"),
 ("26.25","eight_sixteen","שמנה קרשים ואדניהם כסף ששה עשר אדנים","26.25","ὀκτὼ στύλοι"),
 ("26.26","five_bars","בריחם עצי שטים חמשה","26.26","μοχλοὺς"),
 ("26.27","three_bar_sets","וחמשה בריחם לקרשי צלע המשכן השנית וחמשה בריחם","26.27","πέντε μοχλοὺς"),
 ("26.30","prescribed_pattern","כמשפטו אשר הראית בהר","26.30","τὸ εἶδος τὸ δεδειγμένον"),
 ("26.31","inner_veil","ועשית פרכת","26.31","καταπέτασμα"),
 ("26.32","inner_four_silver","ארבעה עמודי שטים","26.32","τεσσάρων στύλων"),
 ("26.32","silver_sockets","ארבעה אדני כסף","26.32","τέσσαρες ἀργυραῖ"),
 ("26.33","ark_inside","מבית לפרכת את ארון העדות","26.33","ἐσώτερον τοῦ καταπετάσματος"),
 ("26.33","separation","והבדילה הפרכת לכם בין הקדש ובין קדש הקדשים","26.33","διοριεῖ τὸ καταπέτασμα"),
 ("26.34","cover_veil_variant","הכפרת על ארון העדת בקדש הקדשים","26.34","κατακαλύψεις τῷ καταπετάσματι"),
 ("26.35","table_outside","השלחן מחוץ לפרכת","26.35","τὴν τράπεζαν ἔξωθεν"),
 ("26.35","lamp_south_table_north","המנרה נכח השלחן על צלע המשכן תימנה","26.35","πρὸς νότον"),
 ("26.35","table_north","השלחן תתן על צלע צפון","26.35","πρὸς βορρᾶν"),
 ("26.36","entrance_screen","מסך לפתח האהל","26.36","ἐπίσπαστρον"),
 ("26.37","outer_five_bronze","חמשה עמודי שטים","26.37","πέντε στύλους"),
 ("26.37","bronze_sockets","חמשה אדני נחשת","26.37","πέντε βάσεις χαλκᾶς"),
 ("27.1","square_altar","חמש אמות ארך וחמש אמות רחב רבוע","27.1","τετράγωνον"),
 ("27.1","altar_height","ושלש אמות קמתו","27.1","τριῶν πήχεων"),
 ("27.4","four_rings","ארבע טבעת נחשת","27.4","τέσσαρες δακτυλίους χαλκοῦς"),
 ("27.5","half_height_grating","עד חצי המזבח","27.5","ἕως τοῦ ἡμίσους"),
 ("27.8","altar_pattern","כאשר הראה אתך בהר","27.8","τὸ παραδειχθέν σοι ἐν τῷ ὄρει"),
 ("27.9","south_variant","לפאת נגב תימנה","27.9","πρὸς λίβα"),
 ("27.10","twenty_pillars","עמדיו עשרים ואדניהם עשרים נחשת","27.10","στύλοι αὐτῶν εἴκοσι"),
 ("27.11","north_variant","לפאת צפון","27.11","πρὸς ἀπηλιώτην"),
 ("27.12","west_width","לפאת ים קלעים חמשים אמה","27.12","κατὰ θάλασσαν"),
 ("27.13","east_variant","לפאת קדמה מזרחה","27.13","πρὸς νότον"),
 ("27.14","fifteen_first_flank","חמש עשרה אמה קלעים לכתף","27.14","τὸ ὕψος τῶν ἱστίων"),
 ("27.15","fifteen_second_flank","חמש עשרה קלעים","27.15","τῶν ἱστίων τὸ ὕψος"),
 ("27.16","twenty_gate","לשער החצר מסך עשרים אמה","27.16","εἴκοσι πηχῶν τὸ ὕψος"),
 ("27.18","court_dimensions","מאה באמה ורחב חמשים בחמשים וקמה חמש אמות","27.18","ὕψος πέντε πηχῶν"),
 ("27.19","bronze_pegs","כל יתדת החצר נחשת","27.19","πάσσαλοι τῆς αὐλῆς χαλκοῖ"),
 ("27.20","oil_supply","ויקחו אליך שמן זית זך כתית למאור","27.20","ἔλαιον ἐξ ἐλαίων"),
 ("27.20","continual_lamp","להעלת נר תמיד","27.20","λύχνος διὰ παντὸς"),
 ("27.21","meeting_testimony_variant","באהל מועד מחוץ לפרכת","27.21","σκηνῇ τοῦ μαρτυρίου"),
 ("27.21","evening_morning_priests","יערך אתו אהרן ובניו מערב עד בקר","27.21","Ἀαρὼν καὶ οἱ υἱοὶ αὐτοῦ ἀφ᾽ ἑσπέρας ἕως πρωὶ")]
FORMAL={
 "willing_received":["25.2"],"unwilling_not_authorized":["25.2"],
 "dwelling_among_israel":["25.8"],"meeting_with_moses":["25.22"],"meeting_speaking_same_roles":["25.22"],"meeting_not_collective_dwelling":["25.8","25.22"],"commissioned_words_to_israel":["25.22"],
 "presence_wording_distinct":["25.8"],"dwelling_pattern_required":["25.9","26.30"],"furnishing_pattern_required":["25.9","25.40"],"altar_pattern_required":["27.8"],
 "ark_cover_matches":["25.10","25.17"],"ark_height_equals_width":["25.10"],"table_dims_differ_from_ark":["25.10","25.23"],"altar_square":["27.1"],"altar_height_distinct":["27.1"],
 "ark_ring_distribution":["25.12"],"lamp_branch_distribution":["25.32"],"lamp_count_exceeds_branch_count":["25.32","25.37"],"almond_cups_model_total":["25.33","25.34"],
 "fabric_count":["26.1","26.3"],"hair_count":["26.7","26.9"],"hair_length_overhang":["26.2","26.8","26.13"],"loops_matched":["26.5","26.6","26.10","26.11"],"clasp_metals_distinct":["26.6","26.11"],
 "rear_board_count":["26.22","26.23","26.25"],"side_socket_count":["26.18","26.19","26.20","26.21"],"rear_socket_count":["26.25"],"named_frame_boards":["26.18","26.20","26.25"],"named_frame_sockets":["26.19","26.21","26.25"],"bar_count":["26.26","26.27"],
 "frame_first_direction_differs":["26.18"],"frame_second_direction_differs":["26.20"],"first_hebrew_second_swete":["26.18","26.20"],
 "ark_inside":["26.33"],"cover_with_ark":["26.34"],"table_outside":["26.35"],"lamp_outside":["26.35"],"ark_table_separated":["26.33","26.35"],"lamp_table_same_zone":["26.35"],"table_lamp_opposite":["26.35"],"inner_outer_screen_posts":["26.32","26.37"],"screen_socket_metals":["26.32","26.37"],
 "court_gate_width_partition":["27.13","27.14","27.15","27.16"],"court_gate_pillar_partition":["27.14","27.15","27.16"],"named_court_pillars":["27.10","27.11","27.12","27.14","27.15","27.16"],"rectangle_nominal_area":["27.18"],
 "israel_supplies_oil":["27.20"],"priests_arrange_lamp":["27.21"],"lamp_duties_distinct":["27.20","27.21"]}
EDGES=[
 ("25.8","Rev 21:3","dwelling motif","Revelation uses skene and skenosei for divine dwelling with humanity; Exodus Hebrew shakan; Swete 25:8 appearance variant.","σκηνὴ τοῦ Θεοῦ"),
 ("25.17","Rom 3:25","hilasterion lexical reception","Same Greek lexeme as Swete 25:17; Romans applies it to Jesus in blood/faith/righteousness context. Function/translation not mechanically identical.","ἱλαστήριον"),
 ("25.20","Heb 9:5","cherubim and hilasterion","Explicit cherubim overshadow the hilasterion; Hebrews declines further detail here.","Χερουβεὶν δόξης κατασκιάζοντα τὸ ἱλαστήριον"),
 ("25.30","Heb 9:2","bread/table/lamp furnishing","Hebrews identifies lampstand, table and presentation of breads in first tent.","ἡ τράπεζα καὶ ἡ πρόθεσις τῶν ἄρτων"),
 ("26.33","Heb 9:3","veil and differentiated sacred spaces","Hebrews calls second tent holy of holies beyond second veil.","τὸ δεύτερον καταπέτασμα"),
 ("26.33","Heb 9:4","ark and later contents","Hebrews names manna, Aaron's rod and tablets; not all specified by Exodus 25–27, which says testimony.","τὴν κιβωτὸν τῆς διαθήκης"),
 ("26.33","Heb 9:6","priestly access reception","Priests repeatedly enter first tent; not stated exhaustively in Exodus 26.","εἰς μὲν τὴν πρώτην σκηνὴν"),
 ("26.33","Heb 9:7","high priest access reception","Once-yearly second-tent entry and blood specified here; requires Leviticus reconciliation before generalization.","ἅπαξ τοῦ ἐνιαυτοῦ"),
 ("26.33","Heb 9:8","way to holy things","Spirit indicates way not yet disclosed while first tent has standing.","τὴν τῶν ἁγίων ὁδὸν"),
 ("26.33","Heb 9:9","parable and conscience","Gifts and sacrifices unable to perfect worshiper according to conscience; no retrojection into building instructions.","κατὰ συνείδησιν τελειῶσαι"),
 ("26.33","Heb 9:11","greater tent","Christ high priest through greater, more perfect tent not handmade.","μείζονος καὶ τελειοτέρας σκηνῆς"),
 ("26.33","Heb 9:12","entry through own blood","Contrast once-for-all with animal blood; relation not a translation rule.","διὰ δὲ τοῦ ἰδίου αἵματος"),
 ("25.40","Heb 9:23","copies and heavenly things","Pattern/copy distinction received in Hebrews; not proof of geometry of heaven.","τὰ μὲν ὑποδείγματα"),
 ("25.40","Heb 9:24","handmade holy places and heaven","Christ enters heaven rather than handmade counterparts.","ἀντίτυπα τῶν ἀληθινῶν"),
 ("25.40","Heb 10:1","shadow and image distinction","Law has shadow of coming good things, not exact image; not direct Exodus quotation.","Σκιὰν γὰρ ἔχων"),
 ("26.33","Heb 10:19","entrance through Jesus' blood","Hebrews names confidence for entrance; not original sanctuary placement.","εἴσοδον τῶν ἁγίων"),
 ("26.33","Heb 10:20","veil/flesh reception","Hebrews explicitly connects veil with his flesh; no literal insertion into Exodus.","διὰ τοῦ καταπετάσματος")]
def nt_witnesses():
 expect=[[f"Heb 9:{i}" for i in range(1,13)]+["Heb 9:23","Heb 9:24","Heb 10:1","Heb 10:19","Heb 10:20"],["Rom 3:25"],["Rev 21:3"]]
 out=[]
 for n,want in zip(NAMES[2:5],expect):
  groups={}
  for r in rows(n):groups.setdefault(r["reference"],[]).append(r)
  if list(groups)!=want:raise ValueError("NT reference drift "+n)
  for r,ts in groups.items():
   if [int(t["ordinal"]) for t in ts]!=list(range(1,len(ts)+1)):raise ValueError("token ordinal drift "+r)
   out.append({"reference":r,"tokens":ts,"token_count":len(ts),"joined_text":" ".join(t["text"] for t in ts),"witness_kind":"exact retained tokens; joined display","source":n,"sha256":sha(json.dumps(ts,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode())})
 return out
def generate():
 for n,h in PINNED.items():
  if sha((SOURCE/n).read_bytes())!=h:raise ValueError("pinned projection drift "+n)
 hb,gr=edition(NAMES[0]),edition(NAMES[1])
 used={v for v in MAPPING.values() if v}
 supplemental={r for g in GROUPS for r in g["swete"]}-used
 if set(gr)!=used|supplemental or supplemental!={"25.34b"} or len(used)!=97:raise ValueError("native row coverage drift")
 rs=rows(NAMES[5])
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
 nt=nt_witnesses();lookup={r["reference"]:r["joined_text"] for r in nt}
 edges=[]
 for a,b,c,d,s in EDGES:
  if a not in hb or norm(s) not in norm(lookup[b]):raise ValueError("reception anchor "+b)
  edges.append({"source":"Exod."+a,"target":b,"relation":c,"scope":d,"nt_anchor":s})
 formal=(ROOT/"formal/SanctuaryDwellingPattern.lean").read_text()
 if re.findall(r"^theorem (\w+)",formal,re.M)!=list(FORMAL):raise ValueError("formal surface drift")
 mapped=[{"theorem":k,"source_references":["Exod."+r for r in v],"scope":"scoped role, placement or arithmetic model, not proof of interpretive premises","witnesses":[{"reference":r,"hebrew_sha256":sha(hb[r].encode()),"swete_native_reference":MAPPING[r],"swete_sha256":sha(gr[MAPPING[r]].encode()) if MAPPING[r] else None} for r in v]} for k,v in FORMAL.items()]
 return {"schema_version":1,"checkpoint":"064","base_checkpoint":"063","book":"Exodus","source_registry":"sources/exodus-sanctuary/registry.json","source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},
 "alignment":{"hebrew_native_order":EXPECTED,"swete_native_order":GREEK_ORDER,"mapping":MAPPING,"groups":GROUPS,"supplemental_swete":[ev(r,gr[r]) for r in sorted(supplemental)],"note":"Hebrew 25:6 lacks a corresponding Swete clause here; Swete omits native label 25:6 and preserves 25:34a, 25:35, 25:34b sequence; 25:34b supplemental repetition; groups retain redistributed clauses."},
 "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"paired_rows":len(used),"absent_primary":1,"shifted_labels":sum(g is not None and x!=g for x,g in MAPPING.items()),"group_alignments":len(GROUPS),"supplemental_rows":len(supplemental),"source_controls":len(controls),"nt_reception_verses":len(nt),"nt_reception_tokens":sum(x["token_count"] for x in nt),"formal_theorems":len(mapped)},
 "release":"BLOCKED","human_approved":0,"source_controls":controls,"reception_edges":edges,"formal_mapping":mapped,"decisions":ds,"nt_reception_witnesses":nt}
def render(d):
 lines=["# Judean Christian Scriptures — Exodus 25–27","","**Checkpoint 064 — Hebrew-primary translation candidate.**","","‡ marks bounded-open decisions; Hebrew-native numbering. Swete chapter 25 omits 25:6 and has split/reordered labels and groups as recorded in the ledger.",""]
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
