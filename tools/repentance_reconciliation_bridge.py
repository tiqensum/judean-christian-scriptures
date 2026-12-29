#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/repentance-reconciliation'
H={r:None for r in ([f"Gen.{c}.{i}" for c,n in [(43,34),(44,34),(45,28)] for i in range(1,n+1)]+['Gen.12.3', 'Gen.15.13', 'Gen.15.14', 'Gen.22.13', 'Gen.30.27', 'Gen.37.3', 'Gen.37.9', 'Gen.37.21', 'Gen.37.26', 'Gen.37.27', 'Gen.37.28', 'Gen.37.32', 'Gen.37.33', 'Gen.37.35', 'Gen.38.26', 'Gen.39.9', 'Gen.39.12', 'Gen.39.21', 'Gen.41.40', 'Gen.41.54', 'Gen.42.21', 'Gen.42.22', 'Gen.42.25', 'Gen.42.37', 'Gen.42.38', 'Gen.46.3', 'Gen.46.4', 'Gen.48.5', 'Gen.49.8', 'Gen.49.10', 'Gen.50.15', 'Gen.50.17', 'Gen.50.19', 'Gen.50.20', 'Gen.50.21', 'Exod.32.31', 'Exod.32.32', 'Exod.32.33', 'Lev.19.11', 'Lev.19.15', 'Lev.19.18', 'Lev.19.26', 'Deut.18.10', 'Deut.18.11', 'Deut.18.12', 'Deut.24.16', 'Ezek.18.4', 'Ezek.18.19', 'Ezek.18.20', 'Ezek.18.21', 'Ezek.18.22', 'Ezek.18.23', 'Ezek.18.24', 'Ezek.18.30', 'Ezek.18.31', 'Ezek.18.32', 'Isa.53.4', 'Isa.53.5', 'Isa.53.6', 'Isa.53.10', 'Isa.53.11', 'Isa.53.12', 'Prov.6.1', 'Prov.6.2', 'Prov.11.15', 'Prov.20.16', 'Ps.105.16', 'Ps.105.17', 'Ps.105.18', 'Ps.105.19', 'Ps.105.20', 'Ps.105.21', 'Ps.105.22', 'Ps.146.4', 'Eccl.9.5', 'Eccl.9.10', 'Jer.31.29', 'Jer.31.30', 'Jer.31.31', 'Jer.31.34'])}
G={r:None for r in ['Rom 5:6', 'Rom 5:8', 'Rom 5:9', 'Rom 5:10', 'Rom 5:11', 'Rom 5:12', 'Rom 5:18', 'Rom 5:19', 'Rom 8:28', 'Rom 8:32', 'Rom 12:17', 'Rom 12:18', 'Rom 12:19', 'Rom 12:20', 'Rom 12:21', '2Cor 5:14', '2Cor 5:15', '2Cor 5:18', '2Cor 5:19', '2Cor 5:20', '2Cor 5:21', '2Cor 7:9', '2Cor 7:10', '2Cor 7:11', 'Gal 6:1', 'Gal 6:2', 'Gal 6:5', 'Gal 6:7', 'Gal 6:8', 'Eph 4:31', 'Eph 4:32', 'Col 3:12', 'Col 3:13', 'Col 3:14', 'Heb 7:22', 'Heb 7:25', 'Heb 7:26', 'Heb 7:27', 'Heb 9:14', 'Heb 9:22', 'Heb 9:24', 'Heb 9:26', 'Heb 9:28', 'Heb 10:10', 'Heb 10:12', 'Heb 10:14', '1Pet 2:21', '1Pet 2:22', '1Pet 2:23', '1Pet 2:24', '1John 1:8', '1John 1:9', '1John 3:16', '1John 3:17', '1John 3:18']}
PHRASES=[('Gen.43.9', 'ἐκ χειρός μου ζήτησον'), ('Gen.43.12', 'μή ποτε ἀγνόημά ἐστιν'), ('Gen.43.14', 'ὁ δὲ θεός μου'), ('Gen.43.18', 'τοῦ συκοφαντῆσαι ἡμᾶς'), ('Gen.43.23', 'ἔδωκεν ὑμῖν θησαυροὺς'), ('Gen.43.26', 'προσεκύνησαν αὐτῷ'), ('Gen.43.30', 'τὰ ἔντερα αὐτοῦ'), ('Gen.43.32', 'βδέλυγμα'), ('Gen.43.34', 'ἐμεθύσθησαν'), ('Gen.44.5', 'οἰωνισμῷ οἰωνίζεται'), ('Gen.44.10', 'ὑμεῖς δὲ ἔσεσθε καθαροί'), ('Gen.44.12', 'εὗρεν τὸ κόνδυ'), ('Gen.44.13', 'ἐπέστρεψαν εἰς τὴν πόλιν'), ('Gen.44.15', 'οἰωνισμῷ οἰωνιεῖται'), ('Gen.44.16', 'τί δικαιωθῶμεν'), ('Gen.44.17', 'μετὰ σωτηρίας'), ('Gen.44.18', 'σὺ εἶ μετὰ Φαραώ'), ('Gen.44.30', 'ἡ δὲ ψυχὴ αὐτοῦ ἐκκρέμαται'), ('Gen.44.32', 'ἐκδέδεκται τὸ παιδίον'), ('Gen.44.33', 'ἀντὶ τοῦ παιδίου'), ('Gen.45.4', 'ὃν ἀπέδοσθε εἰς Αἴγυπτον'), ('Gen.45.5', 'εἰς γὰρ ζωὴν ἀπέστειλέν με ὁ θεὸς'), ('Gen.45.7', 'κατάλειμμα'), ('Gen.45.8', 'οὐχ ὑμεῖς με ἀπεστάλκατε'), ('Gen.45.15', 'ἐλάλησαν οἱ ἀδελφοὶ'), ('Gen.45.24', 'Μὴ ὀργίζεσθε'), ('Gen.45.26', 'οὐ γὰρ ἐπίστευσεν αὐτοῖς'), ('Gen.45.27', 'ἀνεζωπύρησεν τὸ πνεῦμα'), ('Acts 7:9', 'ζηλώσαντες τὸν Ἰωσὴφ')]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-reconciliation.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-reception.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (43,44,45) for r in jcs.drafts_for(ch)}
 assert len(d)==96
 alignment={r:r for r in d}
 assert set(alignment)==set(d) and len(set(alignment.values()))==96 and set(alignment.values())<=set(sw)
 packet={'id':'SCRIPTURE-REPENTANCE-RECONCILIATION-028','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_alignment':alignment,'swete_alignment_exceptions':{'Gen.43.14': 'MT El Shaddai and compassion, Swete my God and favor', 'Gen.43.23': 'MT peace and father singular, Swete favorable and fathers plural', 'Gen.43.30': 'MT inward compassions, Swete entrails stirred', 'Gen.44.18': 'MT like Pharaoh, Swete with Pharaoh', 'Gen.45.7': 'MT remnant and great deliverance, Swete two remnant terms', 'Gen.45.8': 'MT father to Pharaoh, Swete as father', 'Gen.45.26': 'MT heart numb, Swete mind astonished', 'Gen.45.27': 'MT revived ruach, Swete rekindled pneuma'},'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped repentance, surety, provenance, reconciliation and preservation models. Generated from bridge inputs. -/','namespace JCS.RepentanceReconciliation']
 isa=['theory Repentance_Reconciliation','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.RepentanceReconciliation.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/RepentanceReconciliation.model.lean.txt').read_text();im=(R/'formal/Repentance_Reconciliation.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.RepentanceReconciliation.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.RepentanceReconciliation']);isa.extend([im,'end'])
 return {'evidence/genesis-43-45-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/RepentanceReconciliation.lean':'\n'.join(lean)+'\n','formal/Repentance_Reconciliation.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'96 draft bindings; {len(H)+len(G)} tag vectors; {len(generate()["evidence/genesis-43-45-bridge.json"])} certificate characters; {len(PHRASES)} phrase checks')
