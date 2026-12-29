#!/usr/bin/env python3
"""Rebuild/check Genesis 13–15 witness bridge. No third-party dependencies."""
import argparse, hashlib, json, pathlib, sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import jcs
ROOT=jcs.ROOT
REFS=['Gen.13.11','Gen.13.15','Gen.13.16','Gen.13.17','Gen.14.18','Gen.14.19','Gen.14.20','Gen.14.21','Gen.14.22','Gen.15.4','Gen.15.6','Gen.15.13','Gen.15.15','Gen.15.16','Gen.15.18']
OUTPUT='evidence/genesis-13-15-bridge.json'
LEAN='formal/GenesisPromiseBridge.lean'
ISA='formal/Genesis_Promise_Bridge.thy'
# Each selected 0-based position identifies a consequential lexical/morphology anchor.
# Positions checked independently against pinned XML by the generator.
POSITIONS={
'Gen.13.11':[0,1,2],
'Gen.13.15':[7,8,9,10,11],
'Gen.13.16':[2,3,9,14,15],
'Gen.13.17':[6,7],
'Gen.14.18':[2,8,9,10],
'Gen.14.19':[4,5,6,7,8],
'Gen.14.20':[7,8,9,10],
'Gen.14.21':[7,8],
'Gen.14.22':[8,9,10,11],
'Gen.15.4':[5,6,7,11,12,13,14],
'Gen.15.6':[0,1,2,3,4],
'Gen.15.13':[5,7,11,12,13,14,15,16],
'Gen.15.15':[1,3,5],
'Gen.15.16':[0,1,2],
'Gen.15.18':[2,3,6,8,9],
}
MODELS=[
('grant_does_not_entail_present_receipt','A grant with no receipt and a grant with receipt are both permitted by the bare grant predicate.'),
('collective_and_representative_compatible','A representative can be a member of a non-singleton offspring group; the two predicates are not exclusive.'),
('pronominal_roles_underconstrained','A two-role pronoun-only abstraction admits distinct assignments; reception can add a direction without pretending the names are overt in Hebrew.'),
('duration_does_not_determine_endpoints','The 400 and 430 descriptions permit a shared end with distinct starts or distinct ends; arithmetic alone cannot identify the textual endpoints.'),
('burial_does_not_set_later_receipt','The predicate that Abram was buried does not by itself settle whether a later personal receipt occurs.'),
]
def name(ref): return ref.lower().replace('.','_')
def h(b):return hashlib.sha256(b).hexdigest()
def quoted(xs):return ', '.join(json.dumps(s,ensure_ascii=True) for s in xs)
def isa_quoted(xs):return ', '.join("''"+s+"''" for s in xs)
def generate():
  c=jcs.corpus()
  packet={'schema_version':1,'scope':'Genesis 13–15 candidate binding and local formal controls; no approval or global theological entailment','source_blob_sha1':jcs.verify_source()['git_blob_sha1'],'source_sha256':jcs.verify_source()['sha256'],'draft_sha256':{r[0]:jcs.digest(r[1]) for ch in (13,14,15) for r in jcs.drafts_for(ch)},'anchors':[],'correspondence':[],'reception_files':{},'limitations':['Same source rows are reused, not independent manuscript witnesses.','The kernels establish only stated data and model obligations; morphology annotations are evidence, not incontrovertible conclusions.','No word-to-English alignment, exhaustive variant collation or external review.']}
  assert set(packet['draft_sha256'])=={r for r in c if int(r.split('.')[1]) in (13,14,15)}
  for file in ('sources/abram-bridge/swete-genesis-13-15.tsv','sources/abram-bridge/nestle1904-abram-promises.tsv','sources/abram-bridge/swete-abram-crossrefs.tsv'):
    packet['reception_files'][file]=h((ROOT/file).read_bytes())
  source_hashes={'sources/abram-bridge/swete-genesis-13-15.tsv':'d4c3e55b615cc767533a2820acaabab0a5c8c413aee289c747e8715c2b52f0ea','sources/abram-bridge/nestle1904-abram-promises.tsv':'b25c1785c17190d286c1b408ecc9ac569fd29d896736d1d5ec0030ba0d2c1a86','sources/abram-bridge/swete-abram-crossrefs.tsv':'49711dfa4d6c5cd4c6c320372bf800b5d033a50e8aa6f13b48575d62153e433b'}
  for f,d in source_hashes.items():assert packet['reception_files'][f]==d
  swete=(ROOT/'sources/abram-bridge/swete-genesis-13-15.tsv').read_text().splitlines()
  assert len(swete)==64 and swete[0]=='chapter\tverse\ttext'
  sw={f'Gen.{a}.{b}':v for a,b,v in (line.split('\t',2) for line in swete[1:])}
  assert sw.keys()==packet['draft_sha256'].keys()
  nt={f'{a}.{b}.{v}':t for a,b,v,t in (line.split('\t',3) for line in (ROOT/'sources/abram-bridge/nestle1904-abram-promises.tsv').read_text().splitlines()[1:])}
  # Positive phrase presence controls of edition-attested wording; not a translation equivalence test.
  probes=[('Gen.13.15','σοὶ δώσω αὐτὴν καὶ τῷ σπέρματί σου'),('Gen.13.17','καὶ τῷ σπέρματί σου εἰς τὸν αἰῶνα'),('Gen.14.20','καὶ ἔδωκεν αὐτῷ δεκάτην'),('Gen.15.6','καὶ ἐλογίσθη αὐτῷ εἰς δικαιοσύνην'),('Gen.15.18','Τῷ σπέρματί σου δώσω'),('Acts.7.5','οὐκ ἔδωκεν αὐτῷ κληρονομίαν'),('Heb.7.4','ᾧ δεκάτην Ἀβραὰμ ἔδωκεν'),('Rom.4.3','ἐλογίσθη αὐτῷ εἰς δικαιοσύνην'),('Gal.3.6','ἐλογίσθη αὐτῷ εἰς δικαιοσύνην'),('Jas.2.23','ἐλογίσθη αὐτῷ εἰς δικαιοσύνην'),('Gal.3.17','μετὰ τετρακόσια καὶ τριάκοντα ἔτη'),('Acts.7.6','ἔτη τετρακόσια')]
  for ref,needle in probes:assert needle in (sw if ref.startswith('Gen.') else nt)[ref],ref
  packet['reception_phrase_checks']=[{'reference':ref,'exact_phrase':needle} for ref,needle in probes]
  lean=['/-! Generated candidate-facing source tag controls. No claim of independent textual witness or linguistic proof. -/','namespace JCS.GenesisPromiseBridge']
  isa=['theory Genesis_Promise_Bridge','  imports Main','begin','text \\<open>Candidate-facing source tag controls. These prove only the stated finite data and model obligations.\\<close>']
  for ref in REFS:
    toks=c[ref]['tokens']; keys=['id','lemma','morph']
    vals=['|'.join(t[k] for k in keys) for t in toks]
    selected=[(i,vals[i]) for i in POSITIONS[ref]]
    a={'reference':ref,'ordered_tokens':toks,'selected_positions':POSITIONS[ref],'source_notes':c[ref]['source_notes_xml']}
    packet['anchors'].append(a)
    n=name(ref); obligation=n+'_tag_vector'
    lean.append(f'def {n} : List String := [{quoted(vals)}]')
    lean.append(f'theorem {obligation} : {n}.length = {len(vals)} ∧ '+ ' ∧ '.join(f'{n}[{i}]? = some {json.dumps(v)}' for i,v in selected)+' := by decide')
    isa.append(f'definition {n} :: "string list" where "{n} = [{isa_quoted(vals)}]"')
    isa.append(f'lemma {obligation}: "length {n} = {len(vals)} \\<and> '+ ' \\<and> '.join(f'{n} ! {i} = \'\'{v}\'\'' for i,v in selected)+f'" by (simp add: {n}_def)')
    packet['correspondence'].append({'id':obligation,'lean':'JCS.GenesisPromiseBridge.'+obligation,'isabelle':obligation,'scope':'ordered source tag vector length and cited position checks; Python compares all fields'})
  lean.extend([
    'theorem grant_does_not_entail_present_receipt : (∃ g r : Bool, g = true ∧ r = false) ∧ (∃ g r : Bool, g = true ∧ r = true) := by exact ⟨⟨true, false, rfl, rfl⟩, ⟨true, true, rfl, rfl⟩⟩',
    'theorem collective_and_representative_compatible : ∃ (group : List Nat) (representative : Nat), group.Nodup ∧ group.length > 1 ∧ representative ∈ group := by exact ⟨[0, 1], 0, by decide, by decide, by decide⟩',
    'theorem pronominal_roles_underconstrained : ∃ (giver1 recipient1 giver2 recipient2 : Nat), giver1 ≠ recipient1 ∧ giver2 ≠ recipient2 ∧ giver1 = recipient2 ∧ giver2 = recipient1 ∧ giver1 ≠ giver2 := by exact ⟨0, 1, 1, 0, by decide, by decide, rfl, rfl, by decide⟩',
    'theorem duration_does_not_determine_endpoints : (∃ a b e : Nat, e = a + 400 ∧ e = b + 430 ∧ a ≠ b) ∧ (∃ s e f : Nat, e = s + 400 ∧ f = s + 430 ∧ e ≠ f) := by exact ⟨⟨30, 0, 430, rfl, rfl, by decide⟩, ⟨0, 400, 430, rfl, rfl, by decide⟩⟩',
    'theorem burial_does_not_set_later_receipt : (∃ buried laterReceipt : Bool, buried = true ∧ laterReceipt = true) ∧ (∃ buried laterReceipt : Bool, buried = true ∧ laterReceipt = false) := by exact ⟨⟨true, true, rfl, rfl⟩, ⟨true, false, rfl, rfl⟩⟩',
    'end JCS.GenesisPromiseBridge'])
  isa.extend([
    'lemma grant_does_not_entail_present_receipt: "(\\<exists>g r :: bool. g = True \\<and> r = False) \\<and> (\\<exists>g r :: bool. g = True \\<and> r = True)" by blast',
    'lemma collective_and_representative_compatible: "\\<exists>(group :: nat list) (representative :: nat). distinct group \\<and> length group > 1 \\<and> representative \\<in> set group" by (rule exI[where x="[0,1]"], rule exI[where x=0], simp)',
    'lemma pronominal_roles_underconstrained: "\\<exists>g1 r1 g2 r2 :: nat. g1 \\<noteq> r1 \\<and> g2 \\<noteq> r2 \\<and> g1 = r2 \\<and> g2 = r1 \\<and> g1 \\<noteq> g2" by (rule exI[where x=0], rule exI[where x=1], rule exI[where x=1], rule exI[where x=0], simp)',
    'lemma duration_does_not_determine_endpoints: "(\\<exists>a b e :: nat. e = a + 400 \\<and> e = b + 430 \\<and> a \\<noteq> b) \\<and> (\\<exists>s e f :: nat. e = s + 400 \\<and> f = s + 430 \\<and> e \\<noteq> f)"',
    '  by (intro conjI; (rule exI[where x=30] exI[where x=0], rule exI[where x=0] exI[where x=400], rule exI[where x=430], simp))',
    'lemma burial_does_not_set_later_receipt: "(\\<exists>b r :: bool. b = True \\<and> r = True) \\<and> (\\<exists>b r :: bool. b = True \\<and> r = False)" by blast',
    'end'])
  # Explicit witnesses for the two duration conjunctions; avoid ambiguous tactic alternatives.
  pos=next(i for i,l in enumerate(isa) if l.startswith('  by (intro conjI'))
  isa[pos:pos+1]=['proof','  show "\\<exists>a b e :: nat. e = a + 400 \\<and> e = b + 430 \\<and> a \\<noteq> b"','    by (rule exI[where x=30], rule exI[where x=0], rule exI[where x=430], simp)','  show "\\<exists>s e f :: nat. e = s + 400 \\<and> f = s + 430 \\<and> e \\<noteq> f"','    by (rule exI[where x=0], rule exI[where x=400], rule exI[where x=430], simp)','qed']
  for n,scope in MODELS:packet['correspondence'].append({'id':n,'lean':'JCS.GenesisPromiseBridge.'+n,'isabelle':n,'scope':scope})
  return {OUTPUT:json.dumps(packet,ensure_ascii=False,indent=2)+'\n',LEAN:'\n'.join(lean)+'\n',ISA:'\n'.join(isa)+'\n'}
if __name__=='__main__':
  p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
  for filename,value in generate().items():
    path=ROOT/filename
    if a.write:path.write_text(value,encoding='utf-8')
    else:assert path.read_text(encoding='utf-8')==value,filename+' differs from exact generated candidate/source binding'
  print('Genesis 13–15 bridge: 63 draft hashes, 15 paired token vectors, 12 Greek phrase checks, 5 paired finite-model obligations')
