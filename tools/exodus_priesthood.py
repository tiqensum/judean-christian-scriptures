"""Checkpoint 065: Hebrew-native Exodus 28–30 with explicit Swete omissions and groups."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-priesthood"
OUT=ROOT/"evidence/exodus-priesthood.json"
DRAFT=ROOT/"translation/exodus-28-30-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-28-30.tsv","Swete-Exodus-28-30.tsv","Nestle1904-Heb7-tokens.tsv","Nestle1904-Heb9-10-tokens.tsv","Nestle1904-Rev5-8-tokens.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Corpus/ExodusFoundation/Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","Lean 0.82.0","native Exodus 28–30"),
 NAMES[1]:("Corpus/ExodusFoundation/Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek","Lean 0.82.0","native Exodus 28–30 all rows"),
 NAMES[2]:("sources/joseph-judah/nestle1904-joseph.tsv","789068c0e094d1c0a13e9cfefa72a55467caac3367cd5a71b9fc141bada14f45","Nestle 1904 Greek New Testament token witness","JCS 064","Heb 7:23–28"),
 NAMES[3]:("sources/abraham-offering/nestle1904-offering.tsv","89741b98c654c923fa2b78a52550573e6a06a96198a3db948a1112e09b6178b4","Nestle 1904 Greek New Testament token witness","JCS 064","Heb 9:6–14,22; 10:10–12,14"),
 NAMES[4]:("sources/genesis-closure/nestle1904-closure.tsv","89ac84ed781e3789e8a9cb2298a1781b819a6fa39a79e7e830c2f193bc7de346","Nestle 1904 Greek New Testament token witness","JCS 064","Rev 5:8")}
PINNED=dict(zip(NAMES[:5],["bd25d52befe04d5b9eebd7b97edca22d0dcef9114a2d645bf89eb66fa6e1972d","91028fb7b0e70059e1a7f42a999830df974eac9ba7d9a2dcd3695dfebd8a53e5","0f4ccee68fd027476593abdfac62f73019d737b285672e8e0325c146b9feb6a8","cc03e533b8678fea9cd63d9f2d8fad2c29db4ae84cfebb7f51e071ba9c996f60","cd42ed63291e5b414d14cb28ab344dd9b407cdfe4e71851dd50e82c431d089ee"]))
EXPECTED=[f"{c}.{v}" for c,n in [(28,43),(29,46),(30,38)] for v in range(1,n+1)]
ABSENT={"28.23","28.26","28.27","28.28"}
GREEK_ORDER=EXPECTED[:22]+["28.29","28.24","28.25"]+EXPECTED[29:]
MAPPING={r:(None if r in ABSENT else r) for r in EXPECTED}
GROUPS=[
 {"hebrew":["28.11","28.12"],"swete":["28.11","28.12"],"note":"Greek clause crosses native row boundary"},
 {"hebrew":[f"28.{i}" for i in range(22,30)],"swete":["28.22","28.29","28.24","28.25"],"note":"four omitted primary labels; 28:29 is before 28:24–25; no invented rows"},
 {"hebrew":["29.20","29.21"],"swete":["29.20","29.21"],"note":"Greek altar blood clause at end of 29:21 rather than 29:20"},
 {"hebrew":["30.26","30.27","30.28"],"swete":["30.26","30.27","30.28"],"note":"Swete tent/table order and basin stand difference"}]
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(n):
 with (SOURCE/n).open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def norm(s):return "".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c) and c.isalpha()).casefold()
def registry():
 return {"schema_version":1,"checkpoint":"065","sources":[{"path":"sources/exodus-priesthood/"+n,"edition":ed,"parent_path":p,"parent_sha256":h,"parent_checkpoint":b,"selection":s,"selection_sha256":PINNED[n],"role":"exact local corpus projection; retained NT references not new independent manuscripts"} for n,(p,h,ed,b,s) in PARENTS.items()],"attribution":"Hebrew: Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def edition(n):
 rs=rows(n);refs=[r["chapter"]+"."+r["verse"] for r in rs]
 if refs!=(GREEK_ORDER if n==NAMES[1] else EXPECTED):raise ValueError("reference sequence drift "+n)
 return dict(zip(refs,[r["text"] for r in rs]))
def ev(r,txt):return {"native_reference":r,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
# Each control declares an exact Hebrew clause and exact Greek locus; absent
# and group-specific clauses are checked independently of primary mapping.
CONTROLS=[
 ("28.1","named_priests","אהרן נדב ואביהוא אלעזר ואיתמר","28.1","Ἀαρών, καὶ Ναδὰβ καὶ Ἀβιοὺδ"),
 ("28.2","garments_holiness","בגדי קדש","28.2","στολὴν ἁγίαν"),
 ("28.3","spirit_wisdom","רוח חכמה","28.3","πνεύματος αἰσθήσεως"),
 ("28.3","consecration_service","לקדשו לכהנו לי","28.3","ἱερατεύσει μοι"),
 ("28.9","engraved_names","שמות בני ישראל","28.9","τὰ ὀνόματα τῶν υἱῶν Ἰσραήλ"),
 ("28.10","six_each","ששה משמתם על האבן האחת","28.10","ἓξ ὀνόματα"),
 ("28.10","birth_order","כתולדתם","28.10","κατὰ τὰς γενέσεις αὐτῶν"),
 ("28.12","shoulder_memorial","ונשא אהרן את שמותם לפני יהוה על שתי כתפיו לזכרן","28.12","ἐπὶ τῶν δύο ὤμων"),
 ("28.15","breastpiece_judgment","חשן משפט","28.15","λόγιον τῶν κρίσεων"),
 ("28.16","square_double","רבוע יהיה כפול","28.16","τετράγωνον ἔσται, διπλοῦν"),
 ("28.17","four_rows","ארבעה טורים אבן","28.17","τετράστιχον"),
 ("28.21","twelve_tribes","לשני עשר שבט","28.21","δέκα δύο φυλάς"), # exact anchor adjusted below
 ("28.23","absent_rings","שתי טבעות זהב",None,None),
 ("28.26","absent_inner_rings","שתי טבעות זהב",None,None),
 ("28.27","absent_shoulder_rings","שתי טבעות זהב",None,None),
 ("28.28","absent_tether","ולא יזח החשן מעל האפוד",None,None),
 ("28.29","heart_memorial","בחשן המשפט על לבו","28.29","ἐπὶ τοῦ στήθους"),
 ("28.30","urim_thummim","את האורים ואת התמים","28.30","τὴν δήλωσιν καὶ τὴν ἀλήθειαν"),
 ("28.30","bear_judgment","ונשא אהרן את משפט בני ישראל על לבו","28.30","οἴσει Ἀαρὼν τὰς κρίσεις"),
 ("28.35","sound_guard","ונשמע קולו","28.35","ἀκουστὴ ἡ φωνὴ αὐτοῦ"),
 ("28.35","death_guard","ולא ימות","28.35","ἵνα μὴ ἀποθάνῃ"),
 ("28.36","holiness_inscription","קדש ליהוה","28.36","ἁγίασμα Κυρίου"),
 ("28.38","gift_iniquity","ונשא אהרן את עון הקדשים","28.38","ἐξαρεῖ Ἀαρὼν τὰ ἁμαρτήματα"),
 ("28.38","acceptance","לרצון להם לפני יהוה","28.38","δεκτὸν αὐτοῖς"),
 ("28.41","fill_hands","ומלאת את ידם וקדשת אתם","28.41","ἐμπλήσεις αὐτῶν τὰς χεῖρας"),
 ("28.43","garment_service","בבאם אל אהל מועד או בגשתם אל המזבח","28.43","σκηνὴν τοῦ μαρτυρίου"),
 ("28.43","iniquity_death_guard","ולא ישאו עון ומתו","28.43","ἵνα μὴ ἀποθάνωσιν"),
 ("29.1","two_rams","פר אחד בן בקר ואילם שנים תמימם","29.1","κριοὺς δύο ἀμώμους"),
 ("29.4","washing","ורחצת אתם במים","29.4","λούσεις αὐτοὺς ἐν ὕδατι"),
 ("29.5","clothe_aaron","והלבשת את אהרן","29.5","ἐνδύσεις Ἀαρὼν"),
 ("29.7","anoint_aaron","ויצקת על ראשו ומשחת אתו","29.7","χρίσεις αὐτόν"),
 ("29.9","installation_completion","ומלאת יד אהרן ויד בניו","29.9","τελειώσεις Ἀαρὼν"),
 ("29.10","hands_bull","וסמך אהרן ובניו את ידיהם על ראש הפר","29.10","ἐπὶ τὴν κεφαλὴν τοῦ μόσχου"),
 ("29.12","horns_base","על קרנת המזבח באצבעך","29.12","ἐπὶ τῶν κεράτων"),
 ("29.12","blood_base","תשפך אל יסוד המזבח","29.12","παρὰ τὴν βάσιν"),
 ("29.14","purification_offering","מחוץ למחנה חטאת הוא","29.14","ἔξω τῆς παρεμβολῆς"),
 ("29.15","first_ram","ואת האיל האחד תקח","29.15","τὸν κριὸν λήμψῃ τὸν ἕνα"),
 ("29.16","first_ram_blood","וזרקת על המזבח סביב","29.16","πρὸς τὸ θυσιαστήριον κύκλῳ"),
 ("29.18","whole_burnt","את כל האיל המזבחה עלה הוא ליהוה","29.18","ὁλοκαύτωμα Κυρίῳ"),
 ("29.19","second_ram","ולקחת את האיל השני","29.19","τὸν κριὸν τὸν δεύτερον"),
 ("29.20","right_ear","תנוך אזן אהרן","29.20","τὸν λοβὸν τοῦ ὠτὸς"),
 ("29.20","right_thumb","בהן ידם הימנית","29.20","τὸ ἄκρον τῆς δεξιᾶς χειρὸς"),
 ("29.20","right_toe","בהן רגלם הימנית","29.20","τὸ ἄκρον τοῦ ποδὸς"),
 ("29.20","relocated_blood_clause","וזרקת את הדם על המזבח סביב","29.21","αἷμα τοῦ κριοῦ προσχεεῖς"),
 ("29.21","blood_oil_garments","מן הדם אשר על המזבח ומשמן המשחה","29.21","τοῦ ἐλαίου τῆς χρίσεως"),
 ("29.21","holiness_persons_garments","וקדש הוא ובגדיו ובניו","29.21","ἁγιασθήσεται αὐτὸς καὶ ἡ στολὴ"),
 ("29.22","installation_ram","כי איל מלאים הוא","29.22","τελείωσις αὕτη"),
 ("29.24","hands_presentation","על כפי אהרן ועל כפי בניו","29.24","τὰς χεῖρας Ἀαρὼν"),
 ("29.26","moses_portion","והיה לך למנה","29.26","ἔσται σοι ἐν μερίδι"),
 ("29.29","garments_succession","יהיו לבניו אחריו","29.29","τοῖς υἱοῖς αὐτοῦ μετ᾽ αὐτόν"),
 ("29.30","successor_seven_days","שבעת ימים ילבשם הכהן תחתיו","29.30","ἑπτὰ ἡμέρας"),
 ("29.32","meal_participants","ואכל אהרן ובניו","29.32","ἔδονται Ἀαρὼν καὶ οἱ υἱοὶ αὐτοῦ"),
 ("29.33","atonement_consecration_variant","אשר כפר בהם למלא את ידם","29.33","ἐν οἷς ἡγιάσθησαν"),
 ("29.33","unauthorized_eating","וזר לא יאכל","29.33","ἀλλογενὴς οὐκ ἔδεται"),
 ("29.34","overnight_leftover","עד הבקר ושרפת את הנותר","29.34","κατακαύσεις τὰ λοιπὰ"),
 ("29.35","seven_installation_days","שבעת ימים תמלא ידם","29.35","ἑπτὰ ἡμέρας τελειώσεις"),
 ("29.36","altar_purification","וחטאת על המזבח בכפרך עליו","29.36","καθαριεῖς τὸ θυσιαστήριον"),
 ("29.37","seven_altar_days","שבעת ימים תכפר על המזבח","29.37","ἑπτὰ ἡμέρας καθαριεῖς"),
 ("29.37","contact_holiness","כל הנגע במזבח יקדש","29.37","ἁγιασθήσεται"),
 ("29.38","two_daily_lambs","כבשים בני שנה שנים ליום תמיד","29.38","δύο τὴν ἡμέραν"),
 ("29.39","morning_evening","את הכבש האחד תעשה בבקר","29.39","τὸ πρωί"),
 ("29.39","second_evening","את הכבש השני תעשה בין הערבים","29.39","τὸ δειλινόν"),
 ("29.42","meeting_speech","אועד לכם שמה לדבר אליך שם","29.42","γνωσθήσομαί σοι"),
 ("29.43","glory_consecration","ונקדש בכבדי","29.43","ἁγιασθήσομαι ἐν δόξῃ μου"),
 ("29.44","divine_consecration","ואת אהרן ואת בניו אקדש לכהן לי","29.44","ἁγιάσω ἱερατεύειν μοι"),
 ("29.45","dwelling_predicate","ושכנתי בתוך בני ישראל","29.45","ἐπικληθήσομαι ἐν τοῖς υἱοῖς"),
 ("29.46","deliverance_purpose","אשר הוצאתי אתם מארץ מצרים לשכני בתוכם","29.46","ἐξαγαγὼν αὐτοὺς"),
 ("30.1","incense_altar","מזבח מקטר קטרת","30.1","θυσιαστήριον θυμιάματος"),
 ("30.6","kapporet_locus","לפני הכפרת אשר על העדת","30.6","ἀπέναντι τοῦ καταπετάσματος"),
 ("30.7","morning_incense","בבקר בבקר בהיטיבו את הנרת","30.7","τὸ πρωὶ πρωί"),
 ("30.8","evening_incense","בין הערבים יקטירנה קטרת תמיד","30.8","θυμίαμα ἐνδελεχισμοῦ"),
 ("30.9","exclusions","לא תעלו עליו קטרת זרה ועלה ומנחה ונסך לא תסכו עליו","30.9","θυμίαμα ἕτερον"),
 ("30.10","annual_blood_atonement","אחת בשנה מדם חטאת הכפרים","30.10","ἅπαξ τοῦ ἐνιαυτοῦ"),
 ("30.12","ransom_life","כפר נפשו ליהוה","30.12","λύτρα τῆς ψυχῆς"),
 ("30.12","plague_context","ולא יהיה בהם נגף בפקד אתם","30.12","οὐκ ἔσται ἐν αὐτοῖς πτῶσις"),
 ("30.13","half_shekel_gerah","מחצית השקל בשקל הקדש עשרים גרה השקל","30.13","εἴκοσι ὀβολοὶ"),
 ("30.14","census_age","מבן עשרים שנה ומעלה","30.14","ἀπὸ εἰκοσαετοῦς"),
 ("30.15","equal_ransom","העשיר לא ירבה והדל לא ימעיט","30.15","ὁ πλουτῶν οὐ προσθήσει"),
 ("30.15","atonement_lives","לכפר על נפשתיכם","30.15","ἐξιλάσασθαι περὶ τῶν ψυχῶν"),
 ("30.16","money_memorial","כסף הכפרים","30.16","τὸ ἀργύριον τῆς εἰσφορᾶς"),
 ("30.16","service_memorial","על עבדת אהל מועד והיה לבני ישראל לזכרון","30.16","μνημόσυνον"),
 ("30.18","basin_locus","בין אהל מועד ובין המזבח","30.18","ἀνὰ μέσον τῆς σκηνῆς"),
 ("30.19","hands_feet","את ידיהם ואת רגליהם","30.19","τὰς χεῖρας καὶ τοὺς πόδας"),
 ("30.20","washing_guard","ירחצו מים ולא ימתו","30.20","οὐ μὴ ἀποθάνωσιν"),
 ("30.21","wash_both","ורחצו ידיהם ורגליהם ולא ימתו","30.21","νίψονται τὰς χεῖρας"),
 ("30.25","holy_oil","שמן משחת קדש","30.25","ἔλαιον χρίσμα ἅγιον"),
 ("30.26","anoint_objects","ומשחת בו את אהל מועד ואת ארון העדת","30.26","τὴν κιβωτὸν τοῦ μαρτυρίου"),
 ("30.27","table_group_reordered","ואת השלחן ואת כל כליו","30.28","τὴν τράπεζαν"),
 ("30.30","anoint_priests","ואת אהרן ואת בניו תמשח","30.30","Ἀαρὼν καὶ τοὺς υἱοὺς"),
 ("30.32","oil_no_replica","ובמתכנתו לא תעשו כמהו","30.32","κατὰ τὴν σύνθεσιν"),
 ("30.33","oil_unauthorized","יתן ממנו על זר","30.33","ἀλλογενεῖ"),
 ("30.34","equal_incense","בד בבד יהיה","30.34","ἴσον ἴσῳ"),
 ("30.35","incense_holy","ממלח טהור קדש","30.35","καθαρὸν ἔργον ἅγιον"),
 ("30.36","incense_before_testimony","לפני העדת באהל מועד","30.36","ἀπέναντι τῶν μαρτυρίων"),
 ("30.37","incense_no_replica","במתכנתה לא תעשו לכם","30.37","οὐ ποιήσετε ὑμῖν αὐτοῖς"),
 ("30.38","fragrance_cutoff","כמוה להריח בה ונכרת מעמיו","30.38","ὥστε ὀσφραίνεσθαι")]
FORMAL={
 "aaron_named":["28.1"],"four_sons_named":["28.1"],"unnamed_not_certified":["28.1"],
 "names_on_shoulders":["28.12"],"names_on_heart":["28.29"],"judgment_on_heart":["28.30"],"gift_iniquity_forehead":["28.38"],"gift_burden_distinct_from_judgment":["28.30","28.38"],
 "shoulder_twelve_names":["28.10"],"breastpiece_twelve_stones":["28.17","28.18","28.19","28.20","28.21"],"equal_representation_counts":["28.10","28.21"],
 "no_garments_blocks":["28.43"],"no_hand_wash_blocks":["30.19","30.20","30.21"],"no_foot_wash_blocks":["30.19","30.20","30.21"],"named_guard_all_present":["28.43","30.19","30.20","30.21"],
 "bull_purification":["29.14"],"first_ram_whole":["29.18"],"second_ram_installation":["29.22"],"rams_distinct_roles":["29.18","29.22"],
 "bull_horns_and_base":["29.12"],"first_ram_around_altar":["29.16"],"second_ram_right_ear":["29.20"],"second_ram_right_thumb":["29.20"],"second_ram_right_toe":["29.20"],"second_ram_garments":["29.21"],"no_bull_garment_application":["29.12","29.21"],
 "wash_before_clothe":["29.4","29.5"],"clothe_before_anoint":["29.5","29.7"],"bull_before_first_ram":["29.10","29.15"],"first_before_second_ram":["29.15","29.19"],
 "priest_fresh_meal":["29.32","29.33"],"outsider_not_meal":["29.33"],"leftover_not_meal":["29.34"],
 "installation_seven_days":["29.35"],"altar_purification_seven_days":["29.37"],"daily_burnt_twice":["29.38","29.39"],"daily_incense_twice":["30.7","30.8"],"annual_atonement_distinct":["30.7","30.8","30.10"],
 "persons_installation_means":["29.31","29.32","29.33"],"altar_purification_means":["29.36","29.37"],"horns_annual_blood":["30.10"],"census_ransom_money":["30.12","30.15","30.16"],"census_not_horns_means":["30.10","30.12","30.15","30.16"],
 "census_age_twenty":["30.14"],"census_under_twenty":["30.14"],"census_not_enumerated":["30.14"],"rich_poor_equal":["30.15"],"half_shekel_ten_gerah":["30.13","30.15"],
 "prescribed_incense_allowed":["30.7","30.8"],"strange_incense_excluded":["30.9"],"burnt_excluded":["30.9"],"grain_excluded":["30.9"],"libation_excluded":["30.9"],
 "oil_replica_excluded":["30.32"],"incense_replica_excluded":["30.37","30.38"],"oil_named_use_allowed":["30.26","30.30"],"incense_named_use_allowed":["30.7","30.8","30.36"],"dwelling_predicates_distinct":["29.45","29.46"]}
EDGES=[
 ("29.29","Heb 7:23","mortality and priestly succession","Hebrews names many priests because death prevents continuity; Exodus names garments and succession.","θανάτῳ κωλύεσθαι"),
 ("29.29","Heb 7:24","enduring priesthood contrast","Hebrews contrasts the one remaining forever; no direct substitution of Aaron's title.","ἀπαράβατον ἔχει τὴν ἱερωσύνην"),
 ("28.38","Heb 7:25","intercession comparison","Hebrews names living intercession, not identical to gift-specific iniquity.","ἐντυγχάνειν ὑπὲρ αὐτῶν"),
 ("29.9","Heb 7:28","installation completion comparison","Greek teleioo of hands contrasted with Son perfected forever; relation, not same sense assumed.","Υἱόν εἰς τὸν αἰῶνα τετελειωμένον"),
 ("29.38","Heb 7:27","repeated offerings contrast","Hebrews contrasts repeated priestly sacrifices with once-for-all self-offering; do not identify every daily rite with high priest's offering.","ἐφάπαξ ἑαυτὸν ἀνενέγκας"),
 ("28.43","Heb 9:6","priestly service","Repeated first tent entry; not an exhaustive access law.","οἱ ἱερεῖς τὰς λατρείας"),
 ("30.10","Heb 9:7","annual ritual comparison","Hebrews names annual second-tent entry with blood; incensing altar horn ritual is distinct; reconcile Leviticus.","ἅπαξ τοῦ ἐνιαυτοῦ"),
 ("29.33","Heb 9:9","conscience perfection distinction","Gifts and sacrifices not able to perfect conscience; installation not identical to moral completion.","κατὰ συνείδησιν τελειῶσαι"),
 ("30.19","Heb 9:10","ritual washing comparison","Hebrews refers to various washings; no claim every washing identical.","διαφόροις βαπτισμοῖς"),
 ("29.21","Heb 9:13","bodily purification","Blood and sprinkling comparison; Hebrews specifies fleshly cleanness and different rites.","τῆς σαρκὸς καθαρότητα"),
 ("29.21","Heb 9:14","conscience purification","Christ's blood and eternal spirit offering to God, conscience cleansed for service; distinguish recipients and methods.","καθαριεῖ τὴν συνείδησιν"),
 ("30.15","Heb 9:22","scoped atonement and remission","Hebrews says almost everything purified in blood and speaks of remission; Exodus census ransom is monetary, not identical to remission.","σχεδὸν ἐν αἵματι"),
 ("29.44","Heb 10:10","consecration reception","Sanctified through offering of Jesus' body once; not an Exodus translation substitution.","ἡγιασμένοι ἐσμὲν"),
 ("29.38","Heb 10:11","daily priestly service","Repeated sacrifices contrasted with single sacrifice; scope distinction retained.","καθ’ ἡμέραν λειτουργῶν"),
 ("29.38","Heb 10:12","single sacrifice contrast","Jesus' one sacrifice for sins contrasted with repetition.","μίαν ὑπὲρ ἁμαρτιῶν"),
 ("29.33","Heb 10:14","perfection and sanctification","One offering perfected those being sanctified; no equivalence to fill hands by lexical overlap alone.","τετελείωκεν εἰς τὸ διηνεκὲς"),
 ("30.7","Rev 5:8","incense reception","Golden bowls of incense are identified with prayers of saints in Revelation; not original Exodus ritual identity.","αἱ προσευχαὶ τῶν ἁγίων")]

def nt_witnesses():
 expect=[[f"Heb 7:{i}" for i in range(23,29)],[f"Heb 9:{i}" for i in range(6,15)]+["Heb 9:22","Heb 10:10","Heb 10:11","Heb 10:12","Heb 10:14"],["Rev 5:8"]]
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
 if set(gr)!=used|supplemental or supplemental or len(used)!=123:raise ValueError("native row coverage drift")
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
 formal=(ROOT/"formal/PriesthoodConsecrationAtonement.lean").read_text()
 if re.findall(r"^theorem (\w+)",formal,re.M)!=list(FORMAL):raise ValueError("formal surface drift")
 mapped=[{"theorem":k,"source_references":["Exod."+r for r in v],"scope":"scoped named role, ritual, schedule or arithmetic model, not proof of interpretive premises","witnesses":[{"reference":r,"hebrew_sha256":sha(hb[r].encode()),"swete_native_reference":MAPPING[r],"swete_sha256":sha(gr[MAPPING[r]].encode()) if MAPPING[r] else None} for r in v]} for k,v in FORMAL.items()]
 return {"schema_version":1,"checkpoint":"065","base_checkpoint":"064","book":"Exodus","source_registry":"sources/exodus-priesthood/registry.json","source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},
 "alignment":{"hebrew_native_order":EXPECTED,"swete_native_order":GREEK_ORDER,"mapping":MAPPING,"groups":GROUPS,"supplemental_swete":[ev(r,gr[r]) for r in sorted(supplemental)],"note":"Swete native labels 28:23,26–28 absent; 28:29 precedes 28:24–25. Group clauses retained without fabricating missing Greek text."},
 "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"paired_rows":len(used),"absent_primary":len(ABSENT),"reordered_groups":1,"group_alignments":len(GROUPS),"supplemental_rows":len(supplemental),"source_controls":len(controls),"nt_reception_verses":len(nt),"nt_reception_tokens":sum(x["token_count"] for x in nt),"formal_theorems":len(mapped)},
 "release":"BLOCKED","human_approved":0,"source_controls":controls,"reception_edges":edges,"formal_mapping":mapped,"decisions":ds,"nt_reception_witnesses":nt}
def render(d):
 lines=["# Judean Christian Scriptures — Exodus 28–30","","**Checkpoint 065 — Hebrew-primary translation candidate.**","","‡ marks bounded-open decisions; Hebrew-native numbering. Swete omits four labels in Exodus 28 and reorders 28:29; groups as recorded in the ledger.",""]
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
