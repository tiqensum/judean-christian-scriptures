"""Checkpoint 066: Hebrew-native Exodus 31–33 with explicit Swete omissions and groups."""
import csv, hashlib, json, unicodedata, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"sources/exodus-intercession"
OUT=ROOT/"evidence/exodus-intercession.json"
DRAFT=ROOT/"translation/exodus-31-33-candidate.md"
REGISTRY=SOURCE/"registry.json"
NAMES=("OSHB-Exodus-31-33.tsv","Swete-Exodus-31-33.tsv","Nestle1904-Rom9-tokens.tsv","Nestle1904-Heb4-tokens.tsv","decisions.tsv")
PARENTS={
 NAMES[0]:("Corpus/ExodusFoundation/Exodus.oshb.tsv","cca3ef13466355e96dd684d0c71165d4d801318b7b5cd7bb1f829859d8130acd","Westminster Leningrad Codex via Open Scriptures Hebrew Bible","Lean 0.83.0","native Exodus 31–33"),
 NAMES[1]:("Corpus/ExodusFoundation/Swete-Exodus.tsv","6d76a78336a14cd7097173013f1445ca7aa900a4675b8a8d89e878ae6af7dbc9","H. B. Swete, The Old Testament in Greek","Lean 0.83.0","native Exodus 31–33 all rows"),
 NAMES[2]:("sources/inheritance-succession/nestle1904-succession.tsv","8ef5eec0eac22420c2dd41262e138aa6f259c4aa00448b88311c4acf2e274b79","Nestle 1904 Greek New Testament token witness","JCS 065","Rom 9:1–3,14–18"),
 NAMES[3]:("sources/joseph-judah/nestle1904-joseph.tsv","789068c0e094d1c0a13e9cfefa72a55467caac3367cd5a71b9fc141bada14f45","Nestle 1904 Greek New Testament token witness","JCS 065","Heb 4:1–11")}
PINNED=dict(zip(NAMES[:4],["4770b009778db1b836e8709c8f618392499fe2102264263c8b19bcdf3165933b","8a6c2cd3645ee2253bf501a7988bbce1d893a5d391a0595d4f51dd7a01b4563e","dd314398039a16f34175c14c8f821c30cca52b762da81c912cd33f04de89ed76","06855096f2f76585b673b688aa47f92ca42eebbc41bbc5b969604d27d62e415e"]))
EXPECTED=[f"{c}.{v}" for c,n in [(31,18),(32,35),(33,23)] for v in range(1,n+1)]
ABSENT={"32.9"}
GREEK_ORDER=[r for r in EXPECTED if r not in ABSENT]
MAPPING={r:(None if r in ABSENT else r) for r in EXPECTED}
GROUPS=[{"hebrew":["31.8","31.9"],"swete":["31.8","31.9"],"note":"Swete both altars collectively in 31:8; Hebrew incense altar in 31:8 and burnt altar in 31:9; retain group."}]
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(n):
 with (SOURCE/n).open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def norm(s):return "".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c) and c.isalpha()).casefold()
def registry():
 return {"schema_version":1,"checkpoint":"066","sources":[{"path":"sources/exodus-intercession/"+n,"edition":ed,"parent_path":p,"parent_sha256":h,"parent_checkpoint":b,"selection":s,"selection_sha256":PINNED[n],"role":"exact local corpus projection; retained NT references not new independent manuscripts"} for n,(p,h,ed,b,s) in PARENTS.items()],"attribution":"Hebrew: Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb; Hebrew transcription public domain; annotations CC BY 4.0, see ../oshb/LICENSE.md. Swete and Nestle 1904 editions public domain."}
def edition(n):
 rs=rows(n);refs=[r["chapter"]+"."+r["verse"] for r in rs]
 if refs!=(GREEK_ORDER if n==NAMES[1] else EXPECTED):raise ValueError("reference sequence drift "+n)
 return dict(zip(refs,[r["text"] for r in rs]))
def ev(r,txt):return {"native_reference":r,"text":txt,"sha256":sha(txt.encode()),"status":"PRESENT"}
# Each control declares an exact Hebrew clause and exact Greek locus; absent
# and group-specific clauses are checked independently of primary mapping.
CONTROLS=[
 ("31.2","named_bezalel","קראתי בשם בצלאל","31.2","ἀνακέκλημαι ἐξ ὀνόματος"),
 ("31.3","spirit_endowment","רוח אלהים","31.3","πνεῦμα θεῖον"),
 ("31.3","wisdom_scope","בחכמה ובתבונה ובדעת ובכל מלאכה","31.3","σοφίας καὶ συνέσεως καὶ ἐπιστήμης ἐν παντὶ ἔργῳ"),
 ("31.4","material_scope","בזהב ובכסף ובנחשת","31.4","τὸ χρυσίον καὶ τὸ ἀργύριον καὶ τὸν χαλκόν"),
 ("31.6","named_helper","נתתי אתו את אהליאב","31.6","τὸν Ἐλιὰβ"),
 ("31.6","wise_heart","ובלב כל חכם לב נתתי חכמה","31.6","παντὶ συνετῷ καρδίᾳ δέδωκα σύνεσιν"),
 ("31.6","commission_scope","ועשו את כל אשר צויתך","31.6","ποιήσουσιν πάντα ὅσα σοι συνέταξα"),
 ("31.8","incense_altar_group","מזבח הקטרת","31.8","τὰ θυσιαστήρια"),
 ("31.9","burnt_altar_group","מזבח העלה","31.8","τὰ θυσιαστήρια"),
 ("31.9","basin","ואת הכיור ואת כנו","31.9","τὸν λουτῆρα καὶ τὴν βάσιν"),
 ("31.13","sign_parties","אות הוא ביני וביניכם","31.13","σημεῖόν ἐστιν παρ᾽ ἐμοὶ καὶ ἐν ὑμῖν"),
 ("31.13","sanctifier","אני יהוה מקדשכם","31.13","Κύριος ὁ ἁγιάζων ὑμᾶς"),
 ("31.14","person_cut_off","ונכרתה הנפש ההוא","31.14","ἐξολεθρευθήσεται ἡ ψυχὴ ἐκείνη"),
 ("31.15","six_days","ששת ימים יעשה מלאכה","31.15","ἓξ ἡμέρας ποιήσεις ἔργα"),
 ("31.15","seventh_rest","וביום השביעי שבת שבתון","31.15","τῇ δὲ ἡμέρᾳ τῇ ἑβδόμῃ σάββατα"),
 ("31.16","named_covenant","ושמרו בני ישראל את השבת","31.16","φυλάξουσιν οἱ υἱοὶ Ἰσραὴλ"),
 ("31.16","enduring_covenant","ברית עולם","31.16","διαθήκη αἰώνιος"),
 ("31.17","ceased_refreshed","שבת וינפש","31.17","κατέπαυσεν καὶ ἐπαύσατο"),
 ("31.18","tablets_written","כתבים באצבע אלהים","31.18","τῷ δακτύλῳ τοῦ θεοῦ"),
 ("32.1","people_request","עשה לנו אלהים אשר ילכו לפנינו","32.1","ποίησον ἡμῖν θεοὺς οἳ προπορεύσονται"),
 ("32.1","uncertainty","לא ידענו מה היה לו","32.1","οὐκ οἴδαμεν τί γέγονεν αὐτῷ"),
 ("32.4","aaron_fabrication","ויצר אתו בחרט ויעשהו עגל מסכה","32.4","ἔπλασεν αὐτὰ ἐν τῇ γραφίδι"),
 ("32.4","speaker_variant","ויאמרו אלה אלהיך","32.4","καὶ εἶπεν Οὗτοι οἱ θεοί σου"),
 ("32.5","aaron_proclamation","חג ליהוה מחר","32.5","Ἑορτὴ τοῦ κυρίου αὔριον"),
 ("32.7","your_people_moses","עמך אשר העלית","32.7","ὁ λαός σου ὃν ἐξήγαγες"),
 ("32.8","people_worship","וישתחוו לו","32.8","προσκεκυνήκασιν αὐτῷ"),
 ("32.9","absent_stiff_necked","עם קשה ערף",None,None),
 ("32.10","announced_destruction","ויחר אפי בהם ואכלם","32.10","ἐκτρίψω αὐτούς"),
 ("32.10","nation_moses","ואעשה אותך לגוי גדול","32.10","ποιήσω σε εἰς ἔθνος μέγα"),
 ("32.11","deliverance_appeal","בעמך אשר הוצאת","32.11","τὸν λαόν σου, οὓς ἐξήγαγες"),
 ("32.12","egyptian_appeal","למה יאמרו מצרים","32.12","εἴπωσιν οἱ Αἰγύπτιοι"),
 ("32.12","relenting_requested","והנחם על הרעה לעמך","32.12","ἵλεως γενοῦ"),
 ("32.13","oath_appeal","אשר נשבעת להם בך","32.13","οἷς ὤμοσας κατὰ σεαυτοῦ"),
 ("32.14","relenting_recorded","וינחם יהוה על הרעה","32.14","ἱλάσθη Κύριος περιποιῆσαι"),
 ("32.16","divine_writing","מכתב אלהים","32.16","γραφὴ θεοῦ"),
 ("32.17","joshua_interpretation","קול מלחמה במחנה","32.17","Φωνὴ πολέμου"),
 ("32.19","calf_dancing","את העגל ומחלת","32.19","τὸν μόσχον καὶ τοὺς χορούς"),
 ("32.21","aaron_accountability","הבאת עליו חטאה גדלה","32.21","ἐπήγαγες ἐπ᾽ αὐτοὺς ἁμαρτίαν μεγάλην"),
 ("32.24","aaron_report","ואשלכהו באש ויצא העגל הזה","32.24","ἔρριψα εἰς τὸ πῦρ, καὶ ἐξῆλθεν"),
 ("32.25","aaron_unrestrained","כי פרעה אהרן","32.25","διεσκέδασεν γὰρ αὐτοὺς Ἀαρών"),
 ("32.26","levi_response","ויאספו אליו כל בני לוי","32.26","συνῆλθον οὖν πάντες οἱ υἱοὶ Λευεί"),
 ("32.29","fill_hands","מלאו ידכם היום ליהוה","32.29","Ἐπληρώσατε τὰς χεῖρας"),
 ("32.30","perhaps_atonement","אולי אכפרה בעד חטאתכם","32.30","ἵνα ἐξιλάσωμαι"),
 ("32.31","confession","חטא העם הזה חטאה גדלה","32.31","ἡμάρτηκεν ὁ λαὸς οὗτος ἁμαρτίαν μεγάλην"),
 ("32.32","conditional_erasure","אם תשא חטאתם ואם אין מחני נא מספרך","32.32","εἰ δὲ μή, ἐξάλειψόν με"),
 ("32.33","reply_sinner","מי אשר חטא לי אמחנו מספרי","32.33","Εἴ τις ἡμάρτηκεν"),
 ("32.34","messenger","מלאכי ילך לפניך","32.34","ὁ ἄγγελός μου προπορεύεται"),
 ("32.34","visitation","ופקדתי עליהם חטאתם","32.34","ἐπάξω ἐπ᾽ αὐτοὺς τὴν ἁμαρτίαν"),
 ("32.35","judgment_retained","ויגף יהוה את העם","32.35","ἐπάταξεν Κύριος τὸν λαὸν"),
 ("33.1","oath_retained","אשר נשבעתי לאברהם ליצחק וליעקב","33.1","ἣν ὤμοσα τῷ Ἀβραὰμ"),
 ("33.2","messenger_promised","ושלחתי לפניך מלאך","33.2","συναποστελῶ τὸν ἄγγελόν μου"),
 ("33.2","drive_out_subject","וגרשתי את הכנעני","33.2","ἐκβαλεῖς τὸν Ἀμορραῖον"),
 ("33.3","presence_withheld","לא אעלה בקרבך","33.3","οὐ γὰρ μὴ συναναβῶ μετὰ σοῦ"),
 ("33.5","conditional_destruction","רגע אחד אעלה בקרבך וכליתיך","33.5","μὴ πληγὴν ἄλλην ἐπάξω"),
 ("33.7","tent_outside","מחוץ למחנה הרחק מן המחנה","33.7","ἔξω τῆς παρεμβολῆς, μακρὰν"),
 ("33.7","seekers","כל מבקש יהוה","33.7","πᾶς ὁ ζητῶν Κύριον"),
 ("33.9","cloud_and_speech","עמוד הענן ועמד פתח האהל ודבר עם משה","33.9","καὶ ἐλάλει Μωσῇ"),
 ("33.10","people_saw_cloud","וראה כל העם את עמוד הענן","33.10","ἑώρα πᾶς ὁ λαὸς τὸν στύλον τῆς νεφέλης"),
 ("33.11","face_to_face_speech","ודבר יהוה אל משה פנים אל פנים","33.11","ἐλάλησεν Κύριος πρὸς Μωυσῆν ἐνώπιος ἐνωπίῳ"),
 ("33.11","friend_speech","כאשר ידבר איש אל רעהו","33.11","λαλήσει πρὸς τὸν ἑαυτοῦ φίλον"),
 ("33.12","name_variant","ידעתיך בשם","33.12","Οἶδά σε παρὰ πάντας"),
 ("33.13","way_self_variant","הודעני נא את דרכך","33.13","ἐμφάνισόν μοι σεαυτόν"),
 ("33.14","face_presence","פני ילכו והנחתי לך","33.14","Αὐτὸς προπορεύσομαί σου"),
 ("33.15","presence_required","אם אין פניך הלכים אל תעלנו","33.15","Εἰ μὴ αὐτὸς σὺ πορεύῃ"),
 ("33.16","presence_evidence","הלוא בלכתך עמנו","33.16","συμπορευομένου σου μεθ᾽ ἡμῶν"),
 ("33.16","distinguished_people","ונפלינו אני ועמך","33.16","ἐνδοξασθήσομαι ἐγώ τε καὶ ὁ λαός σου"),
 ("33.17","favor_response","גם את הדבר הזה אשר דברת אעשה","33.17","τοῦτόν σοι τὸν λόγον ὃν εἴρηκας ποιήσω"),
 ("33.18","glory_self_variant","הראני נא את כבדך","33.18","Ἐμφάνισόν μοι σεαυτόν"),
 ("33.19","goodness_glory_variant","אעביר כל טובי על פניך","33.19","παρελεύσομαι πρότερός σου τῇ δόξῃ μου"),
 ("33.19","mercy_compassion","וחנתי את אשר אחן ורחמתי את אשר ארחם","33.19","ἐλεήσω ὃν ἂν ἐλεῶ, καὶ οἰκτειρήσω ὃν ἂν οἰκτείρω"),
 ("33.20","face_limit","לא תוכל לראת את פני","33.20","Οὐ δυνήσῃ ἰδεῖν μου τὸ πρόσωπον"),
 ("33.20","human_life","לא יראני האדם וחי","33.20","ἴδῃ ἄνθρωπος τὸ πρόσωπόν μου καὶ ζήσεται"),
 ("33.22","shielded","ושכתי כפי עליך עד עברי","33.22","σκεπάσω τῇ χειρί μου"),
 ("33.23","back_face_distinction","וראית את אחרי ופני לא יראו","33.23","ὄψῃ τὰ ὀπίσω μου, τὸ δὲ πρόσωπόν μου οὐκ ὀφθήσεταί σοι")]
FORMAL={'bezalel_spirit': ['31.3'], 'wise_heart_wisdom': ['31.6'], 'wisdom_named': ['31.3'], 'understanding_named': ['31.3'], 'knowledge_named': ['31.3'], 'workmanship_named': ['31.3'], 'six_work_days': ['31.15'], 'seventh_not_work': ['31.15'], 'commission_does_not_override_seventh': ['31.6', '31.15'], 'sign_between_named_parties': ['31.13', '31.16', '31.17'], 'request_people': ['32.1'], 'fabrication_aaron': ['32.4'], 'worship_people': ['32.8'], 'aaron_report_not_narration': ['32.4', '32.24'], 'request_not_aaron_fabrication': ['32.1', '32.4'], 'deliverance_appeal': ['32.11'], 'reputational_appeal': ['32.12'], 'oath_appeal': ['32.13'], 'announced_destruction': ['32.10'], 'relenting_recorded': ['32.14'], 'later_accountability_recorded': ['32.34', '32.35'], 'relenting_coexists_with_accountability': ['32.10', '32.14', '32.34', '32.35'], 'sparing_does_not_entail_no_accountability': ['32.10', '32.14', '32.34', '32.35'], 'announcement_before_appeal': ['32.10', '32.11'], 'appeal_before_relenting': ['32.11', '32.14'], 'second_appeal_after_relenting': ['32.14', '32.30'], 'second_appeal_before_answer': ['32.30', '32.33'], 'answer_before_visitation': ['32.33', '32.34'], 'requested_erasure_if_not_forgiven': ['32.32'], 'no_erasure_requested_if_forgiven': ['32.32'], 'reply_targets_sinning': ['32.33'], 'no_sin_not_named_in_reply': ['32.33'], 'request_reply_distinct_conditions': ['32.32', '32.33'], 'messenger_promised': ['33.2'], 'midst_withheld': ['33.3'], 'face_promised': ['33.14'], 'messenger_and_presence_distinct_claims': ['33.2', '33.14'], 'face_to_face_speech': ['33.11'], 'glory_requested': ['33.18'], 'face_visual_limit': ['33.20'], 'back_permitted': ['33.23'], 'speech_distinct_from_sight': ['33.11', '33.20'], 'back_distinct_from_face': ['33.20', '33.23'], 'visual_limit_excludes_face_and_life': ['33.20'], 'speech_and_visual_limit_consistent': ['33.11', '33.20'], 'way_self_variant': ['33.13'], 'glory_self_variant': ['33.18'], 'greek_requests_same_object': ['33.13', '33.18']}
EDGES=[
 ("32.32","Rom 9:3","intercessory self-offer comparison","Paul expresses willingness to be accursed for his kin; no acceptance inferred for either request.","ἀνάθεμα εἶναι"),
 ("33.19","Rom 9:14","justice context","Paul poses and rejects injustice with God before citing Moses.","μὴ ἀδικία παρὰ τῷ θεῷ"),
 ("33.19","Rom 9:15","explicit quotation","Paul names Moses and quotes mercy and compassion in Greek near-verbatim.","Ἐλεήσω ὃν ἂν ἐλεῶ"),
 ("33.19","Rom 9:16","mercy reception","Paul's inferential conclusion assigns mercy to God; not inserted in Exodus translation.","τοῦ ἐλεῶντος Θεοῦ"),
 ("33.19","Rom 9:18","mercy and hardening","Paul's broader argument contrasts mercy and hardening; not a universal account imported into Exodus.","ὃν θέλει ἐλεεῖ"),
 ("31.17","Heb 4:4","creation rest reception","Hebrews explicitly cites seventh-day creation rest, also Gen 2:2; no claim direct citation of Exodus.","κατέπαυσεν ὁ Θεὸς"),
 ("31.16","Heb 4:9","Sabbath rest reception","Remaining sabbatismos for God's people; distinguish latter argument from named Sinai covenant parties.","σαββατισμὸς τῷ λαῷ τοῦ Θεοῦ"),
 ("31.17","Heb 4:10","rest from works","Later rest analogy draws upon God's rest; no mechanical equivalence to weekly compliance.","κατέπαυσεν ἀπὸ τῶν ἔργων"),
 ("32.8","Heb 4:11","disobedience comparison","Hebrews warns against disobedience in entering rest; does not explicitly identify calf episode.","ὑποδείγματι πέσῃ τῆς ἀπειθείας")]
def nt_witnesses():
 expect=[[f"Rom 9:{i}" for i in [1,2,3,14,15,16,17,18]],[f"Heb 4:{i}" for i in range(1,12)]]
 out=[]
 for n,want in zip(NAMES[2:4],expect):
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
 if set(gr)!=used|supplemental or supplemental or len(used)!=75:raise ValueError("native row coverage drift")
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
 nt=nt_witnesses();lookup={r["reference"]:r["joined_text"] for r in nt}
 edges=[]
 for a,b,c,d,s in EDGES:
  if a not in hb or norm(s) not in norm(lookup[b]):raise ValueError("reception anchor "+b)
  edges.append({"source":"Exod."+a,"target":b,"relation":c,"scope":d,"nt_anchor":s})
 formal=(ROOT/"formal/CovenantBreachIntercessionPresence.lean").read_text()
 if re.findall(r"^theorem (\w+)",formal,re.M)!=list(FORMAL):raise ValueError("formal surface drift")
 mapped=[{"theorem":k,"source_references":["Exod."+r for r in v],"scope":"scoped named role, conditional, sequence, or encounter model, not proof of interpretive premises","witnesses":[{"reference":r,"hebrew_sha256":sha(hb[r].encode()),"swete_native_reference":MAPPING[r],"swete_sha256":sha(gr[MAPPING[r]].encode()) if MAPPING[r] else None} for r in v]} for k,v in FORMAL.items()]
 return {"schema_version":1,"checkpoint":"066","base_checkpoint":"065","book":"Exodus","source_registry":"sources/exodus-intercession/registry.json","source_sha256":{n:sha((SOURCE/n).read_bytes()) for n in NAMES},
 "alignment":{"hebrew_native_order":EXPECTED,"swete_native_order":GREEK_ORDER,"mapping":MAPPING,"groups":GROUPS,"supplemental_swete":[ev(r,gr[r]) for r in sorted(supplemental)],"note":"Swete native label 32:9 absent; 31:8–9 jointly aligned without fabricating missing Greek text."},
 "metrics":{"draft_verses":len(ds),"reviewed":len(ds),"bounded_open":sum(d["status"]=="O" for d in ds),"hebrew_rows":len(hb),"greek_rows":len(gr),"paired_rows":len(used),"absent_primary":len(ABSENT),"reordered_groups":0,"group_alignments":len(GROUPS),"supplemental_rows":len(supplemental),"source_controls":len(controls),"nt_reception_verses":len(nt),"nt_reception_tokens":sum(x["token_count"] for x in nt),"formal_theorems":len(mapped)},
 "release":"BLOCKED","human_approved":0,"source_controls":controls,"reception_edges":edges,"formal_mapping":mapped,"decisions":ds,"nt_reception_witnesses":nt}
def render(d):
 lines=["# Judean Christian Scriptures — Exodus 31–33","","**Checkpoint 066 — Hebrew-primary translation candidate.**","","‡ marks bounded-open decisions; Hebrew-native numbering. Swete omits 32:9; altar clauses in 31:8–9 are jointly aligned in the ledger.",""]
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
