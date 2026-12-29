#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/covenant-identity'
H={r:None for r in ([f"Gen.{c}.{i}" for c,n in [(35,29),(36,43)] for i in range(1,n+1)]+['Gen.1.28', 'Gen.2.7', 'Gen.7.22', 'Gen.9.5', 'Gen.12.1', 'Gen.12.3', 'Gen.13.6', 'Gen.17.1', 'Gen.17.5', 'Gen.17.6', 'Gen.17.7', 'Gen.17.8', 'Gen.17.19', 'Gen.17.20', 'Gen.17.21', 'Gen.17.22', 'Gen.18.19', 'Gen.21.12', 'Gen.22.17', 'Gen.25.26', 'Gen.25.29', 'Gen.25.34', 'Gen.26.34', 'Gen.26.35', 'Gen.27.29', 'Gen.27.39', 'Gen.27.40', 'Gen.28.3', 'Gen.28.4', 'Gen.28.9', 'Gen.28.13', 'Gen.28.14', 'Gen.28.15', 'Gen.28.18', 'Gen.28.19', 'Gen.30.21', 'Gen.30.22', 'Gen.30.24', 'Gen.31.19', 'Gen.31.32', 'Gen.32.29', 'Gen.32.31', 'Gen.33.9', 'Gen.34.30', 'Gen.37.2', 'Gen.41.46', 'Gen.45.6', 'Gen.46.27', 'Gen.47.9', 'Gen.48.5', 'Gen.48.7', 'Gen.49.3', 'Gen.49.4', 'Gen.49.5', 'Gen.49.7', 'Gen.49.10', 'Gen.50.26', 'Deut.2.4', 'Deut.2.5', 'Deut.2.12', 'Deut.23.8', 'Deut.23.9', 'Exod.19.10', 'Exod.19.14', 'Lev.19.2', 'Josh.24.2', 'Josh.24.4', 'Josh.24.14', 'Josh.24.23', '1Chr.1.35', '1Chr.1.36', '1Chr.1.37', '1Chr.1.38', '1Chr.1.39', '1Chr.1.40', '1Chr.1.41', '1Chr.1.42', '1Chr.1.43', '1Chr.1.50', '1Chr.1.51', '1Chr.5.1', '1Chr.5.2', 'Obad.1.10', 'Obad.1.11', 'Obad.1.12', 'Obad.1.15', 'Obad.1.18', 'Mal.1.2', 'Mal.1.3', 'Mal.1.4', 'Jer.31.15', 'Jer.31.16', 'Jer.31.17', 'Jer.49.7', 'Jer.49.10', 'Jer.49.17', '1Kgs.17.17', '1Kgs.17.21', '1Kgs.17.22', 'Eccl.9.5', 'Eccl.9.10', 'Eccl.12.7', 'Ps.146.4', 'Isa.26.19'])}
G={r:None for r in ['Rom 9:6', 'Rom 9:7', 'Rom 9:8', 'Rom 9:9', 'Rom 9:10', 'Rom 9:11', 'Rom 9:12', 'Rom 9:13', 'Rom 11:1', 'Rom 11:2', 'Rom 11:17', 'Rom 11:18', 'Rom 11:20', 'Rom 11:22', 'Rom 11:23', 'Rom 11:25', 'Rom 11:26', 'Rom 11:28', 'Rom 11:29', 'Heb 11:13', 'Heb 11:16', 'Heb 11:17', 'Heb 11:19', 'Heb 11:20', 'Heb 11:21', 'Heb 11:22', 'Heb 11:39', 'Heb 11:40', 'Heb 12:14', 'Heb 12:16', 'Heb 12:17', '1Cor 15:20', '1Cor 15:22', '1Cor 15:23', '1Cor 15:26', '1Cor 15:42', '1Cor 15:43', '1Cor 15:44', '1Cor 15:45', '1Cor 15:49', '1Cor 15:50', '1Cor 15:52', '1Cor 15:53', '1Cor 15:54', '1Thess 4:13', '1Thess 4:14', '1Thess 4:16', '1Thess 4:17', 'Gal 3:16', 'Gal 3:29', 'Eph 4:22', 'Eph 4:23', 'Eph 4:24', 'Col 3:9', 'Col 3:10', '1Pet 1:15', '1Pet 1:16', '1Pet 1:18', '1Pet 1:19', 'Rev 7:4', 'Rev 7:5', 'Rev 7:6', 'Rev 7:7', 'Rev 7:8', 'Rev 21:12', 'Rev 21:14']}
PHRASES=[('Gen.35.2', 'τοὺς θεοὺς τοὺς ἀλλοτρίους'), ('Gen.35.2', 'καθαρίσασθε'), ('Gen.35.4', 'ἀπώλεσεν αὐτὰ'), ('Gen.35.5', 'φόβος θεοῦ'), ('Gen.35.7', 'ἐπεφάνη αὐτῷ ὁ θεὸς'), ('Gen.35.10', 'Ἰσραὴλ ἔσται τὸ ὄνομά σου'), ('Gen.35.11', 'συναγωγαὶ ἐθνῶν'), ('Gen.35.12', 'σοὶ δέδωκα αὐτήν'), ('Gen.35.18', 'ἀφιέναι αὐτὴν τὴν ψυχήν'), ('Gen.35.18', 'ἀπέθνησκεν γάρ'), ('Gen.35.22', 'πονηρὸν ἐφάνη ἐναντίον αὐτοῦ'), ('Gen.35.26', 'Μεσοποταμίᾳ τῆς Συρίας'), ('Gen.35.29', 'προσετέθη πρὸς τὸ γένος αὐτοῦ'), ('Gen.36.2', 'τοῦ υἱοῦ Σεβεγὼν'), ('Gen.36.6', 'πάντα τὰ σώματα τοῦ οἴκου αὐτοῦ'), ('Gen.36.16', 'ἡγεμὼν Κόρε'), ('Gen.36.24', 'τὸν Ἰαμεὶν'), ('Gen.36.31', 'ἐν Ἰερουσαλήμ'), ('Gen.36.39', 'Ἁρὰθ υἱὸς Βαράθ'), ('Gen.36.43', 'ἐν τῇ γῇ τῆς κτήσεως αὐτῶν'), ('Matt 2:18', 'Ῥαχὴλ κλαίουσα τὰ τέκνα αὐτῆς'), ('Acts 7:8', 'τοὺς δώδεκα πατριάρχας'), ('Acts 7:14', 'ἐν ψυχαῖς ἑβδομήκοντα πέντε')]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-covenant.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-reception.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (35,36) for r in jcs.drafts_for(ch)}
 assert len(d)==72
 alignment={r:r for r in d}
 assert list(sw).index("Gen.35.21")<list(sw).index("Gen.35.16")
 assert set(alignment)==set(d) and len(set(alignment.values()))==72 and set(alignment.values())<=set(sw)
 packet={'id':'SCRIPTURE-COVENANT-IDENTITY-025','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_alignment':alignment,'swete_alignment_exceptions':{'Gen.35.4': 'Swete adds destruction after concealment', 'Gen.35.7': 'MT plural verbal form, Greek singular divine manifestation', 'Gen.35.21': 'Swete places verse before 35:16; reference identity maintained, order not normalized', 'Gen.35.22': 'Swete adds that the deed appeared evil before him', 'Gen.36.2': 'Swete son of Zibeon, MT daughter of Zibeon', 'Gen.36.6': 'Swete bodies vs Hebrew nephesh of household', 'Gen.36.24': 'Swete proper-name Iamein; MT yemim meaning disputed', 'Gen.36.26': 'MT Dishan vs Swete Dishon', 'Gen.36.31': 'Swete kings in Jerusalem, MT king over sons of Israel', 'Gen.36.39': 'MT Hadar vs other names in Greek and Chronicles'},'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped covenant identity, genealogy, purity and life models. Generated from bridge inputs. -/','namespace JCS.CovenantIdentity']
 isa=['theory Covenant_Identity','  imports Main','begin']
 for ref,pos in {**H,**G}.items():
  if ref in H:
   toks=c[ref]['tokens'] if ref.startswith('Gen.') else hebrew[ref]
   vs=['|'.join(t[k] for k in ('id','lemma','morph')) for t in toks]
  else:
   toks=nt[ref];vs=['|'.join(t[k] for k in ('ordinal','strongs','func_morph','form_morph')) for t in toks]
  pos=list(range(len(vs)));n=name(ref);ob=n+'_tag_vector'
  lean +=[f'def {n} : List String := [{", ".join(map(jq,vs))}]',f'theorem {ob} : {n}.length = {len(vs)} ∧ '+' ∧ '.join(f'{n}[{i}]? = some {jq(vs[i])}' for i in pos)+' := by decide']
  isa +=[f'definition {n} :: "string list" where "{n} = [{", ".join(map(iq,vs))}]"',f'lemma {ob}: "length {n} = {len(vs)} \\<and> '+' \\<and> '.join(f'{n} ! {i} = {iq(vs[i])}' for i in pos)+f'" by (simp add: {n}_def)']
  packet['anchors'].append({'reference':ref,'ordered_tokens':toks,'positions':pos})
  packet['correspondence'].append({'id':ob,'lean':'JCS.CovenantIdentity.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/CovenantIdentity.model.lean.txt').read_text();im=(R/'formal/Covenant_Identity.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.CovenantIdentity.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.CovenantIdentity']);isa.extend([im,'end'])
 return {'evidence/genesis-35-36-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/CovenantIdentity.lean':'\n'.join(lean)+'\n','formal/Covenant_Identity.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'72 draft bindings; {len(H)+len(G)} tag vectors; {len(generate()["evidence/genesis-35-36-bridge.json"])} certificate characters; {len(PHRASES)} phrase checks')
