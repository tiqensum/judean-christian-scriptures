#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/foreknowledge-governance'
H={r:None for r in ([f"Gen.{c}.{i}" for c,n in [(40,23),(41,57),(42,38)] for i in range(1,n+1)]+['Gen.4.10', 'Gen.9.5', 'Gen.12.3', 'Gen.37.2', 'Gen.37.7', 'Gen.37.9', 'Gen.37.22', 'Gen.37.35', 'Gen.39.2', 'Gen.39.9', 'Gen.39.21', 'Gen.43.9', 'Gen.43.23', 'Gen.44.16', 'Gen.44.32', 'Gen.44.33', 'Gen.45.4', 'Gen.45.5', 'Gen.45.6', 'Gen.45.7', 'Gen.45.8', 'Gen.48.5', 'Gen.48.19', 'Gen.50.20', 'Dan.2.1', 'Dan.2.3', 'Dan.2.19', 'Dan.2.20', 'Dan.2.21', 'Dan.2.22', 'Dan.2.23', 'Dan.2.27', 'Dan.2.28', 'Dan.2.29', 'Dan.2.30', 'Dan.2.47', 'Dan.2.48', 'Dan.4.5', 'Dan.4.6', 'Dan.4.15', 'Num.11.17', 'Num.11.25', 'Num.11.29', 'Num.27.18', 'Deut.34.9', 'Exod.31.3', 'Exod.35.31', 'Deut.18.20', 'Deut.18.21', 'Deut.18.22', 'Deut.13.2', 'Deut.13.3', 'Deut.13.4', 'Prov.6.6', 'Prov.6.7', 'Prov.6.8', 'Prov.21.20', 'Prov.22.3', 'Prov.27.12', 'Ps.105.16', 'Ps.105.17', 'Ps.105.18', 'Ps.105.19', 'Ps.105.20', 'Ps.105.21', 'Ps.105.22', 'Ps.146.4', 'Eccl.9.5', 'Eccl.9.10', 'Isa.46.9', 'Isa.46.10', 'Jer.18.7', 'Jer.18.8', 'Jer.18.9', 'Jer.18.10', '1Chr.5.1', '1Chr.5.2'])}
G={r:None for r in ['1Cor 2:10', '1Cor 2:11', '1Cor 2:12', '1Cor 2:13', '1Cor 12:4', '1Cor 12:7', '1Cor 12:8', '1Cor 12:10', '1Cor 12:11', '1Cor 14:26', '1Cor 14:29', '1Cor 14:32', '1Cor 14:33', 'Jas 1:5', 'Jas 1:13', 'Jas 1:14', 'Jas 1:15', 'Jas 4:13', 'Jas 4:14', 'Jas 4:15', 'Jas 4:16', 'Rom 8:28', 'Rom 8:35', 'Rom 8:36', 'Rom 8:37', 'Rom 12:17', 'Rom 12:19', 'Rom 12:20', 'Rom 12:21', 'Rom 13:1', 'Rom 13:4', 'Heb 4:12', 'Heb 4:13', 'Heb 11:22', '2Cor 7:9', '2Cor 7:10', '2Cor 7:11', '1John 1:8', '1John 1:9', '1Pet 2:19', '1Pet 2:20', '1Pet 2:21', '1Thess 5:19', '1Thess 5:20', '1Thess 5:21', '1Thess 5:22']}
PHRASES=[('Gen.40.8', 'διὰ τοῦ θεοῦ ἡ διασάφησις'), ('Gen.40.13', 'ἀποκαταστήσει σε'), ('Gen.40.19', 'ἀφελεῖ Φαραὼ τὴν κεφαλήν σου'), ('Gen.40.23', 'ἐπελάθετο αὐτοῦ'), ('Gen.41.8', 'ἐταράχθη ἡ ψυχὴ αὐτοῦ'), ('Gen.41.16', 'Ἄνευ τοῦ θεοῦ'), ('Gen.41.25', 'Τὸ ἐνύπνιον Φαραὼ ἕν ἐστιν'), ('Gen.41.32', 'ταχυνεῖ ὁ θεὸς'), ('Gen.41.34', 'ἀποπεμπτωσάτωσαν'), ('Gen.41.36', 'οὐκ ἐκτριβήσεται ἡ γῆ'), ('Gen.41.38', 'πνεῦμα θεοῦ ἐν αὐτῷ'), ('Gen.41.39', 'ἔδειξεν ὁ θεός σοι'), ('Gen.41.40', 'πλὴν τὸν θρόνον'), ('Gen.41.43', 'ἐκήρυξεν ἔμπροσθεν αὐτοῦ κήρυξ'), ('Gen.41.51', 'ἐπιλαθέσθαι με'), ('Gen.41.52', 'ὕψωσέν με ὁ θεὸς'), ('Gen.41.54', 'οὐκ ἦσαν ἄρτοι'), ('Gen.42.6', 'προσεκύνησαν αὐτῷ'), ('Gen.42.9', 'ἐμνήσθη Ἰωσὴφ'), ('Gen.42.18', 'τὸν θεὸν γὰρ ἐγὼ φοβοῦμαι'), ('Gen.42.20', 'εἰ δὲ μή, ἀποθανεῖσθε'), ('Gen.42.21', 'τὴν θλίψιν τῆς ψυχῆς αὐτοῦ'), ('Gen.42.22', 'τὸ αἷμα αὐτοῦ ἐκζητεῖται'), ('Gen.42.23', 'ὁ γὰρ ἑρμηνευτὴς'), ('Gen.42.25', 'ἀποδοῦναι τὸ ἀργύριον'), ('Gen.42.28', 'Τί τοῦτο ἐποίησεν ὁ θεὸς ἡμῖν'), ('Gen.42.38', 'μετὰ λύπης εἰς ᾅδου'), ('Acts 7:9', 'ζηλώσαντες τὸν Ἰωσὴφ')]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-governance.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-reception.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (40,41,42) for r in jcs.drafts_for(ch)}
 assert len(d)==118
 alignment={r:r for r in d}
 assert set(alignment)==set(d) and len(set(alignment.values()))==118 and set(alignment.values())<=set(sw)
 packet={'id':'SCRIPTURE-FOREKNOWLEDGE-GOVERNANCE-027','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_alignment':alignment,'swete_alignment_exceptions':{'Gen.40.13': 'MT lift head, Greek remember office', 'Gen.41.8': 'MT ruach, Swete psyche', 'Gen.41.16': 'MT apart from me, God answers shalom; Swete without God saving answer not given', 'Gen.41.43': 'MT Abrek uncertain, Swete herald proclaimed', 'Gen.41.52': 'MT fruitful, Swete raised up', 'Gen.41.54': 'MT bread in Egypt; Swete no loaves in Egypt; opposing readings retained', 'Gen.42.20': 'Swete explicit alternative if not you will die'},'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped foreknowledge, preparation, delegation, confession and evidence models. Generated from bridge inputs. -/','namespace JCS.ForeknowledgeGovernance']
 isa=['theory Foreknowledge_Governance','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.ForeknowledgeGovernance.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/ForeknowledgeGovernance.model.lean.txt').read_text();im=(R/'formal/Foreknowledge_Governance.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.ForeknowledgeGovernance.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.ForeknowledgeGovernance']);isa.extend([im,'end'])
 return {'evidence/genesis-40-42-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/ForeknowledgeGovernance.lean':'\n'.join(lean)+'\n','formal/Foreknowledge_Governance.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'118 draft bindings; {len(H)+len(G)} tag vectors; {len(generate()["evidence/genesis-40-42-bridge.json"])} certificate characters; {len(PHRASES)} phrase checks')
