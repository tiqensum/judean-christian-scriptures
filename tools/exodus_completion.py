"""Checkpoint 068. Preserve native witness order, combined labels, and edition variance."""
import csv,hashlib,json,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-completion"
OUT=ROOT/"evidence/exodus-completion.json"
DRAFT=ROOT/"translation/exodus-37-40-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-37-40.tsv","Swete-Exodus-37-40.tsv","OSHB-Exodus-25-27.tsv","OSHB-Exodus-28-30.tsv","OSHB-Exodus-34-36.tsv","Nestle1904-Heb9-10-tokens.tsv","Nestle1904-Rev21-3-tokens.tsv","decisions.tsv")
PINNED=dict(zip(NAMES,["ffbb1afc6086b82bcc31bced7950ef32771478b0aa8866645545c4291a9dbee7","b7bdbd4e6a4dac752379f7d906ebf76fdcfec86e4ba2e108361d4155c88082ef","6593704cb23bf015dfb35b0a50dcdc0b21616b0a25648d060c594bb44acfb655","bd25d52befe04d5b9eebd7b97edca22d0dcef9114a2d645bf89eb66fa6e1972d","3ac415bef79e27bd8668f757c3daa192cc0e39562e16dd1fa55971715622e9b4","dd7f05eb62e1732482227c3702188d2aa874a2af2699d6700f7d2133d3ce9577","240089b5ef2a99e9d1eb3d192f61ffe2e9fb9ec104a1f8a10293bdeaba6bdf4d"]))
PARENTS={
 NAMES[0]:("Corpus/ExodusFoundation/Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","OSHB, Westminster Leningrad Codex"),
 NAMES[1]:("Corpus/ExodusFoundation/Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","Swete Old Testament in Greek"),
 **{n:(p+"/"+n,PINNED[n],ed) for n,p,ed in [(NAMES[2],"sources/exodus-sanctuary","OSHB plan"),(NAMES[3],"sources/exodus-priesthood","OSHB plan"),(NAMES[4],"sources/exodus-renewal","OSHB prior frame account"),(NAMES[5],"sources/exodus-sanctuary","Nestle 1904 tokens"),(NAMES[6],"sources/exodus-sanctuary","Nestle 1904 tokens")]}}
EXPECTED=[f"{c}.{v}" for c,n in [(37,29),(38,31),(39,43),(40,38)] for v in range(1,n+1)]
ABSENT=set("37.11 37.12 37.25 37.26 37.27 37.28 39.39 40.7 40.11 40.28".split())
GROUPED=set("37.5 37.15 37.20 37.21 37.22 37.24 38.2 38.6 40.31".split())
GREEK_ORDER=["39.1a"]+[f"39.{i}" for i in range(2,32)]+[f"38.{i}" for i in range(9,20)]+["38.20a","38.21","38.22","38.23"]+"37.1 37.2 37.3 37.4-5 37.6 37.7 37.8 37.9 37.10 37.13 37.14-15 37.16 37.17 37.18 37.19-22 37.23-24 38.20b 38.1-2 38.3 38.4 38.5-6 38.7 37.29 38.8 40.30-31 40.32".split()+[f"38.{i}" for i in range(24,32)]+"39.32 39.1b 39.33 39.35 39.38 39.37 39.36 39.41 39.40a 39.34 39.40b 39.42 39.43".split()+[f"40.{i}" for i in [1,2,3,4,5,6,8,9,10,*range(12,28),29,*range(33,39)]]
SPECIAL=dict(zip("37.4 37.14 37.19 37.23 38.1 38.5 38.20 39.1 39.40 40.30".split(),"37.4-5 37.14-15 37.19-22 37.23-24 38.1-2 38.5-6 38.20a 39.1a 39.40a 40.30-31".split()))
MAPPING={r:None if r in ABSENT|GROUPED else SPECIAL.get(r,r) for r in EXPECTED}
GROUPS=[
 ("37.4 37.5 37.14 37.15","37.4-5 37.13 37.14-15","Combined labels and shared ark/table pole manufacture."),
 ("37.19 37.20 37.21 37.22","37.19-22","Condensed lamp motifs; not full clause equivalence."),
 ("37.23 37.24","37.23-24","Lamp and implements count; talent absent."),
 ("38.1 38.2","38.1-2","Different material narrative; Korah firepans in Swete."),
 ("38.5 38.6","38.5-6 38.7","Combined bronze ring and carrying function."),
 ("38.20","38.20a 38.20b","Split and displaced duplicate courtyard peg notice."),
 ("39.1","39.1a 39.1b","Split garment introduction and remaining materials after 39:32."),
 ("39.40","39.40a 39.40b","Split by 39:34."),
 ("40.30 40.31","40.30-31","Basin/washing displaced after 38:8; grouped.")
]
GROUPS=[{"hebrew":h.split(),"swete":g.split(),"note":n} for h,g,n in GROUPS]
SUPPLEMENTAL={"38.20b","39.1b","39.40b"}
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(n):
 with (SOURCE/n).open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def norm(s):return "".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c) and c.isalpha()).casefold()
def edition(n,expected=None):
 rs=rows(n);refs=[r["chapter"]+"."+r["verse"] for r in rs]
 if len(set(refs))!=len(refs) or (expected is not None and refs!=expected):raise ValueError("reference sequence drift "+n)
 return dict(zip(refs,[r["text"] for r in rs]))
def ev(r,t):return {"native_reference":r,"text":t,"sha256":sha(t.encode()),"status":"PRESENT"}
def registry():
 return {"schema_version":1,"checkpoint":"068","sources":[{"path":"sources/exodus-completion/"+n,"edition":ed,"parent_path":p,"parent_sha256":h,"selection_sha256":PINNED[n],"role":"exact retained local witness; prior context is not a new independent manuscript"} for n,(p,h,ed) in PARENTS.items()],"attribution":"Hebrew OSHB https://github.com/openscriptures/morphhb; transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 public domain editions."}
# Independently specified source anchors: Hebrew | Greek native label | Greek anchor.
CONTROL_DATA="""37.1|ark_dimensions|אמתים וחצי ארכו ואמה וחצי רחבו ואמה וחצי קמתו|37.1|κιβωτόν
37.2|inside_outside|מבית ומחוץ|37.2|ἔσωθεν καὶ ἔξωθεν
37.3|four_rings|ארבע טבעת זהב|37.3|τέσσαρες δακτυλίους χρυσοῦς
37.5|ark_carry|לשאת את הארן|37.4-5|αἴρειν αὐτὴν
37.6|cover_footprint|אמתים וחצי ארכה ואמה וחצי רחבה|37.6|ἱλαστήριον
37.7|two_cherubim|שני כרבים זהב|37.7|δύο χερουβεὶμ χρυσοῦς
37.9|wings_cover|סככים בכנפיהם על הכפרת|37.9|σκιάζοντα ταῖς πτέρυξιν
37.10|table_dimensions|אמתים ארכו ואמה רחבו ואמה וחצי קמתו|37.10|τράπεζαν
37.12|frame|מסגרת טפח||
37.15|table_poles|הבדים עצי שטים|37.14-15|διωστῆρας τῆς κιβωτοῦ καὶ τῆς τραπέζης
37.17|one_piece|מקשה עשה את המנרה|37.17|στερεὰν τὸν καυλόν
37.18|six_branches|וששה קנים יצאים מצדיה|37.18|τρεῖς ἐκ τούτου καὶ τρεῖς ἐκ τούτου
37.20|four_cups|ארבעה גבעים משקדים|37.19-22|ἐνθέμια
37.22|solid_gold|כלה מקשה אחת זהב טהור|37.19-22|στερεὸν ὅλον χρυσοῦν
37.23|seven_lamps|נרתיה שבעה|37.23-24|ἑπτὰ λύχνους
37.24|talent|ככר זהב טהור|37.23-24|χρυσοῦς
37.25|incense_dimensions|אמה ארכו ואמה רחבו רבוע ואמתים קמתו||
37.26|incense_gold|ויצף אתו זהב טהור||
37.29|oil_incense|שמן המשחה קדש ואת קטרת הסמים טהור|37.29|ἔλαιον τῆς χρίσεως τὸ ἅγιον
38.1|altar_dimensions_variant|חמש אמות ארכו וחמש אמות רחבו רבוע ושלש אמות קמתו|38.1-2|πυρείων τῶν χαλκῶν
38.2|altar_bronze|ויצף אתו נחשת|38.1-2|Κόρε συναγωγῆς
38.5|grating_rings|ארבע טבעת|38.5-6|τέσσαρες δακτυλίους
38.7|hollow_boards|נבוב לחת עשה אתו|38.7|αἴρειν
38.8|women_service_fasting|במראת הצבאת אשר צבאו|38.8|κατόπτρων τῶν νηστευσασῶν
38.9|court_south|מאה באמה|38.9|ἑκατὸν ἐφ᾽ ἑκατόν
38.10|twenty_pillars|עמודיהם עשרים ואדניהם עשרים|38.10|στύλοι αὐτῶν εἴκοσι
38.12|west_fifty|חמשים באמה|38.12|πεντήκοντα πήχεων
38.14|fifteen_shoulder|חמש עשרה אמה|38.14|στύλοι αὐτῶν τρεῖς
38.15|fifteen_vs_150|חמש עשרה אמה|38.15|ἑκατὸν πεντήκοντα πήχεων
38.18|gate_twenty_five|ועשרים אמה ארך וקומה ברחב חמש אמות|38.18|εἴκοσι πήχεων
38.20|pegs_bronze|כל היתדת למשכן ולחצר סביב נחשת|38.20a|πάσσαλοι τῆς αὐλῆς κύκλῳ χαλκοῖ
38.21|accountability|עבדת הלוים ביד איתמר|38.21|τῶν Λευειτῶν διὰ Ἰθαμὰρ
38.24|gold_variant|תשע ועשרים ככר ושבע מאות ושלשים שקל|38.24|ἑπτακόσιοι εἴκοσι σίκλοι
38.25|silver_total|מאת ככר ואלף ושבע מאות וחמשה ושבעים|38.25|χίλιοι ἑπτακόσιοι ἑβδομήκοντα πέντε
38.26|half_shekel|בקע לגלגלת מחצית השקל|38.26|τὸ ἥμισυ τοῦ σίκλου
38.26|headcount|לשש מאות אלף ושלשת אלפים וחמש מאות וחמשים|38.26|ἑξήκοντα μυριάδας
38.26|age|מבן עשרים שנה ומעלה|38.26|εἰκοσαετοῦς καὶ ἐπάνω
38.27|socket_account|מאת אדנים למאת הככר ככר לאדן|38.27|τάλαντον τῇ κεφαλίδι
38.28|silver_residual|האלף ושבע המאות וחמשה ושבעים|38.28|χιλίους ἑπτακοσίους ἑβδομήκοντα πέντε
38.29|bronze_variant|שבעים ככר ואלפים וארבע מאות שקל|38.29|χίλιοι πεντακόσιοι
39.1|garment_split|בגדי הקדש אשר לאהרן|39.1a|στολὰς τῶν ἁγίων
39.3|gold_threads|פחי הזהב וקצץ פתילם|39.3|πέταλα τοῦ χρυσίου τρίχες
39.6|stone_identity|אבני השהם|39.6|λίθους τῆς σμαράγδου
39.7|remembrance|אבני זכרון לבני ישראל|39.7|λίθους μνημοσύνου
39.9|span_square|רבוע היה כפול|39.9|τετράγωνον διπλοῦν
39.10|four_rows|ארבעה טורי אבן|39.10|τετράστιχον
39.14|twelve_tribes|לשנים עשר שבט|39.14|δώδεκα φυλάς
39.21|breastpiece_retention|ולא יזח החשן מעל האפד|39.21|ἵνα μὴ χαλᾶται τὸ λόγιον
39.23|not_tear|לא יקרע|39.23|ἀδιάλυτον
39.26|alternation|פעמן ורמן פעמן ורמן|39.26|κώδων χρυσοῦς καὶ ῥοίσκος
39.30|holiness_inscription|קדש ליהוה|39.30|Ἁγίασμα Κυρίῳ
39.32|completed|ותכל כל עבדת משכן אהל מועד|39.32|οὕτως ἐποίησαν
39.33|delivered|ויביאו את המשכן אל משה|39.33|ἤνεγκαν
39.39|bronze_inventory_absent|מזבח הנחשת||
39.42|conformity|ככל אשר צוה יהוה את משה|39.42|συνέταξεν Κύριος
39.43|inspection|וירא משה את כל המלאכה|39.43|ἴδεν Μωσῆς πάντα τὰ ἔργα
39.43|blessing|ויברך אתם משה|39.43|εὐλόγησεν αὐτοὺς Μωυσῆς
40.2|first_month|ביום החדש הראשון באחד לחדש|40.2|μηνὶ
40.3|veil_screen|וסכת על הארן את הפרכת|40.3|καταπέτασμα
40.7|basin_command|בין אהל מועד ובין המזבח||
40.9|anointing|ומשחת את המשכן|40.9|χρίσεις
40.10|most_holy|קדש קדשים|40.10|ἅγιον τῶν ἁγίων
40.11|basin_consecration|ומשחת את הכיר ואת כנו||
40.12|washing_priests|ורחצת אתם במים|40.12|λούσεις αὐτοὺς ὕδατι
40.15|generational_priesthood|לכהנת עולם לדרתם|40.15|εἰς τὸν αἰῶνα
40.16|moses_conforms|ויעש משה ככל אשר צוה יהוה|40.16|ἐποίησεν Μωσῆς πάντα
40.17|second_year|בשנה השנית באחד לחדש|40.17|δευτέρῳ ἔτει
40.20|testimony_in_ark|את העדת אל הארן|40.20|μαρτύρια ἐνέβαλεν
40.21|ark_screened|ויסך על ארון העדות|40.21|ἐσκέπασεν τὴν κιβωτὸν
40.22|table_north|צפנה מחוץ לפרכת|40.22|βορρᾶν ἔξωθεν τοῦ καταπετάσματος
40.24|lamp_south_opposite|נכח השלחן על ירך המשכן נגבה|40.24|πρὸς νότον
40.26|incense_before_veil|מזבח הזהב באהל מועד לפני הפרכת|40.26|ἀπέναντι τοῦ καταπετάσματος
40.28|screen|מסך הפתח למשכן||
40.29|burnt_entrance|מזבח העלה שם פתח משכן אהל מועד|40.29|παρὰ τὰς θύρας
40.30|basin_between|בין אהל מועד ובין המזבח|40.30-31|λουτῆρα
40.31|hands_feet|את ידיהם ואת רגליהם|40.30-31|χεῖρας αὐτῶν καὶ τοὺς πόδας
40.32|wash_entry_altar|בבאם אל אהל מועד ובקרבתם אל המזבח ירחצו|40.32|ἐνίπτοντο ἐξ αὐτοῦ
40.33|moses_finishes|ויכל משה את המלאכה|40.33|συνετέλεσεν Μωυσῆς
40.34|cloud_cover|ויכס הענן את אהל מועד|40.34|ἐκάλυψεν ἡ νεφέλη
40.34|glory_fills|וכבוד יהוה מלא את המשכן|40.34|δόξης Κυρίου ἐπλήσθη
40.35|moses_cannot_enter|ולא יכל משה לבוא|40.35|οὐκ ἠδυνάσθη Μωσῆς εἰσελθεῖν
40.36|departure_lift|ובהעלות הענן מעל המשכן יסעו בני ישראל|40.36|ἀνέβη ἀπὸ τῆς σκηνῆς
40.37|wait|ואם לא יעלה הענן ולא יסעו|40.37|οὐκ ἀνεζεύγνυσαν
40.38|day_night|יומם ואש תהיה לילה|40.38|πῦρ ἦν ἐπ᾽ αὐτῆς νυκτός
40.38|public_witness|לעיני כל בית ישראל|40.38|ἐναντίον παντὸς Ἰσραήλ"""
PLAN_DATA="""25.10|37.1|אמתים וחצי ארכו
25.17|37.6|אמתים וחצי ארכה
25.18|37.7|משני קצות הכפרת
25.23|37.10|אמתים ארכו ואמה רחבו
25.32|37.18|וששה קנים יצאים מצדיה
25.37|37.23|נרתיה שבעה
25.39|37.24|ככר זהב טהור
26.33|40.21|ארון העדות
26.34|40.20|על ארון העדת
26.35|40.24|נכח השלחן
27.1|38.1|חמש אמות
27.2|38.2|על ארבע פנתיו
27.9|38.9|שש משזר מאה באמה
27.12|38.12|חמשים
27.13|38.13|קדמה מזרחה חמשים אמה
27.14|38.14|חמש עשרה אמה
27.15|38.15|חמש עשרה
27.16|38.18|שש משזר
27.19|38.20|יתדת החצר
28.6|39.2|זהב תכלת וארגמן ותולעת שני ושש משזר
28.8|39.5|חשב אפדתו אשר עליו
28.11|39.6|משבצת זהב
28.16|39.9|זרת ארכו וזרת רחבו
28.17|39.10|טור אדם פטדה וברקת
28.21|39.14|על שמתם
28.28|39.21|בפתיל תכלת
28.31|39.22|כליל תכלת
28.36|39.30|קדש ליהוה
29.4|40.12|ורחצת אתם במים
30.2|37.25|אמה ארכו ואמה רחבו
30.3|37.26|זהב טהור
30.18|40.30|בין אהל מועד ובין המזבח
30.19|40.31|את ידיהם ואת רגליהם"""
# Distinct wording in two plan pairs; no fabricated identical anchor.
PLAN_ALTS={("28.6","39.2"):("זהב תכלת וארגמן תולעת שני ושש משזר","זהב תכלת וארגמן ותולעת שני ושש משזר"),("27.19","38.20"):("יתדת החצר","היתדת למשכן ולחצר"),("26.34","40.20"):("על ארון העדת","על הארן"),("28.11","39.6"):("משבצות זהב","משבצת זהב"),("26.33","40.21"):("ארון העדות","ארון העדות")}
FORMAL_DATA="""ark_dimensions|37.1
cover_matches_ark_footprint|37.1 37.6
table_dimensions|37.10
incense_altar_square|37.25
burnt_altar_square|38.1
altars_different_footprints|37.25 38.1
altar_heights_distinct|37.25 38.1
six_side_branches|37.18
seven_lamps|37.23
side_branches_plus_central_lamp_count|37.18 37.23
two_cherubim|37.7
incense_gold|37.26
burnt_bronze|38.2
basin_bronze|38.8
altar_finishes_distinct|37.26 38.2
census_even|38.26
census_half_total|38.26
silver_total|38.25 38.26
census_silver_reconciles|38.25 38.26
one_talent_each_socket|38.27
residual_silver|38.25 38.27 38.28
socket_count_consistent_with_frame|36.24 36.26 36.30 36.36 38.27
gold_remainder_difference|38.24
bronze_remainder_difference|38.29
gold_witnesses_unequal|38.24
bronze_witnesses_unequal|38.29
completion_before_delivery|39.32 39.33
delivery_before_inspection|39.33 39.43
inspection_before_blessing|39.43
blessing_before_raising|39.43 40.17
assembly_before_cloud|40.33 40.34
cloud_before_access_restriction|40.34 40.35
claimed_completion_not_sufficient|39.32 39.43
inspection_required|39.43
conformity_required|39.42 39.43
reported_review_pass|39.43
ark_within_veil|40.20 40.21
table_north|40.22
lamp_south|40.24
incense_before_veil|40.26
burnt_at_entrance|40.29
basin_between|40.30
lamp_table_opposite|40.22 40.24
entry_hands_feet|40.31 40.32
altar_hands_feet|40.31 40.32
lift_permits_departure|40.36
unlifted_wait|40.37
departure_requires_lift|40.36 40.37
cloud_over_tent|40.34
glory_fills_tent|40.34
moses_entry_blocked|40.35
visible_presence_not_entry_permission|40.34 40.35
day_cloud|40.38
night_fire|40.38
signs_distinguished|40.38"""
EDGES=[
 ("40.22","Heb 9:2","lamp and table arrangement","ἡ τράπεζα"),
 ("40.21","Heb 9:3","second veil and compartment; precise scope","δεύτερον καταπέτασμα"),
 ("40.26","Heb 9:4","golden thymiaterion; whether altar or censer and sense of association remain open; Exodus places altar before veil","χρυσοῦν ἔχουσα θυμιατήριον"),
 ("40.20","Heb 9:4","later inventory includes manna, Aaron's rod and tablets; Exodus states testimony only, not exhaustive denial","αἱ πλάκες τῆς διαθήκης"),
 ("37.9","Heb 9:5","cherubim shading hilasterion","κατασκιάζοντα τὸ ἱλαστήριον"),
 ("40.32","Heb 9:6","ordinary priest service; later differentiated access","οἱ ἱερεῖς"),
 ("40.35","Heb 9:7","distinct later once-yearly high priest access condition; not identity with Moses episode","μόνος ὁ ἀρχιερεύς"),
 ("40.21","Heb 9:8","later interpretation of access; not interpolated into Exodus","τὴν τῶν ἁγίων ὁδὸν"),
 ("40.12","Heb 9:10","washings; later limitations and correction period","διαφόροις βαπτισμοῖς"),
 ("40.33","Heb 9:11","greater tent not handmade; later comparison","οὐ χειροποιήτου"),
 ("40.33","Heb 9:24","handmade sanctuary distinguished from heavenly entry","εἰς αὐτὸν τὸν οὐρανόν"),
 ("40.21","Heb 10:20","veil later figuratively identified with flesh","διὰ τοῦ καταπετάσματος"),
 ("40.34","Rev 21:3","dwelling with humans in later vision","ἡ σκηνὴ τοῦ Θεοῦ μετὰ τῶν ἀνθρώπων")]
def nt_witnesses():
 result=[]
 for n,want in [(NAMES[5],[f"Heb 9:{i}" for i in range(1,13)]+["Heb 9:23","Heb 9:24","Heb 10:1","Heb 10:19","Heb 10:20"]),(NAMES[6],["Rev 21:3"])]:
  groups={}
  for r in rows(n):groups.setdefault(r["reference"],[]).append(r)
  if list(groups)!=want:raise ValueError("NT sequence")
  for r,ts in groups.items():
   if [int(t["ordinal"]) for t in ts]!=list(range(1,len(ts)+1)):raise ValueError("token order")
   result.append({"reference":r,"tokens":ts,"joined_text":" ".join(t["text"] for t in ts),"source":n,"sha256":sha(json.dumps(ts,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode())})
 return result
def generate():
 for n,h in PINNED.items():
  if sha((SOURCE/n).read_bytes())!=h:raise ValueError("source hash drift "+n)
 hb=edition(NAMES[0],EXPECTED);gr=edition(NAMES[1],GREEK_ORDER)
 actual=[v for v in MAPPING.values() if v];used=set(actual)
 if len(used)!=len(actual) or len(used)!=122 or set(gr)!=used|SUPPLEMENTAL or used&SUPPLEMENTAL:raise ValueError("coverage")
 rs=rows(NAMES[-1])
 if [r["reference"] for r in rs]!=EXPECTED:raise ValueError("decision sequence")
 ds=[]
 for r in rs:
  x=r["reference"];g=MAPPING[x]
  if r["status"] not in ("P","O") or not r["candidate"] or not r["basis_and_alternatives"]:raise ValueError("invalid decision "+x)
  links=list(dict.fromkeys(v for group in GROUPS if x in group["hebrew"] for v in group["swete"]))
  if g and g not in links:links.insert(0,g)
  ds.append({"reference":"Exod."+x,"status":r["status"],"candidate":r["candidate"],"basis_and_alternatives":r["basis_and_alternatives"],"hebrew":ev(x,hb[x]),"swete":ev(g,gr[g]) if g else {"status":"GROUPED" if x in GROUPED else "ABSENT","native_reference":None,"text":None},"swete_group_references":links,"candidate_sha256":sha(r["candidate"].encode()),"release":"BLOCKED"})
 controls=[]
 for line in CONTROL_DATA.splitlines():
  x,label,h,g,s=line.split("|")
  if norm(h) not in norm(hb[x]) or (g and norm(s) not in norm(gr[g])) or (not g and x not in ABSENT):raise ValueError("control anchor drift "+line)
  controls.append({"reference":"Exod."+x,"claim":label,"hebrew_clause_unpointed":h,"swete_native_reference":g or None,"swete_phrase":s or None,"hebrew_witness_sha256":sha(hb[x].encode()),"swete_witness_sha256":sha(gr[g].encode()) if g else None})
 plan=edition(NAMES[2])|edition(NAMES[3]);prior=edition(NAMES[4]);pairs=[]
 for line in PLAN_DATA.splitlines():
  a,b,t=line.split("|");x,y=PLAN_ALTS.get((a,b),(t,t))
  if norm(x) not in norm(plan[a]) or norm(y) not in norm(hb[b]):raise ValueError("plan anchor drift "+line)
  pairs.append({"plan":ev(a,plan[a]),"execution":ev(b,hb[b]),"plan_anchor":x,"execution_anchor":y})
 nt=nt_witnesses();lookup={r["reference"]:r["joined_text"] for r in nt};edges=[]
 for a,b,scope,t in EDGES:
  if a not in hb or norm(t) not in norm(lookup[b]):raise ValueError("NT anchor drift "+b)
  edges.append({"source":"Exod."+a,"target":b,"scope":scope,"nt_anchor":t})
 names=re.findall(r"^theorem (\w+)",(ROOT/"formal/SanctuaryCompletionInspectionPresence.lean").read_text(),re.M)
 formal=dict((k,v.split()) for k,v in (x.split("|") for x in FORMAL_DATA.splitlines()))
 if names!=list(formal):raise ValueError("formal mapping drift")
 mapped=[{"theorem":k,"source_references":["Exod."+r for r in refs],"scope":"named source premise, arithmetic, scoped predicate or model counterexample","witnesses":[{"reference":r,"hebrew_sha256":sha((hb if r in hb else prior)[r].encode()),"swete_native_reference":MAPPING.get(r),"swete_sha256":sha(gr[MAPPING[r]].encode()) if MAPPING.get(r) else None} for r in refs]} for k,refs in formal.items()]
 return {"schema_version":1,"checkpoint":"068","base_checkpoint":"067","book":"Exodus","source_registry":"sources/exodus-completion/registry.json","source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},"alignment":{"hebrew_native_order":EXPECTED,"swete_native_order":GREEK_ORDER,"mapping":MAPPING,"groups":GROUPS,"supplemental_swete":[ev(r,gr[r]) for r in sorted(SUPPLEMENTAL)],"grouped_continuations":sorted(GROUPED),"unmapped_native_labels":sorted(ABSENT)},"metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(r["status"]=="O" for r in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"paired_rows":len(used),"absent_primary":len(ABSENT|GROUPED),"grouped_continuations":len(GROUPED),"unmapped_native_labels":len(ABSENT),"supplemental_rows":len(SUPPLEMENTAL),"group_alignments":len(GROUPS),"source_controls":len(controls),"nt_reception_verses":len(nt),"plan_execution_pairs":len(pairs),"formal_theorems":len(mapped)},"release":"BLOCKED","human_approved":0,"plan_execution":{"pairs":pairs,"note":"Selected matched clauses only; silence is not proof of execution failure."},"source_controls":controls,"reception_edges":edges,"formal_mapping":mapped,"decisions":ds,"nt_reception_witnesses":nt}
def render(d):
 lines=["# Judean Christian Scriptures — Exodus 37–40","","**Checkpoint 068 — Hebrew-primary translation candidate.**","","‡ marks bounded-open decisions. Greek native order, grouped labels and differences are preserved in the ledger.",""]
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
