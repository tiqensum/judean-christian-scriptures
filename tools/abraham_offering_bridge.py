#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/abraham-offering'
H={r:None for r in """Gen.15.6 Gen.17.19 Gen.17.20 Gen.17.25 Gen.20.2 Gen.20.5 Gen.20.6 Gen.20.7 Gen.20.9 Gen.20.11 Gen.20.12 Gen.20.17 Gen.21.1 Gen.21.4 Gen.21.9 Gen.21.10 Gen.21.12 Gen.21.13 Gen.21.17 Gen.21.18 Gen.21.20 Gen.21.23 Gen.21.27 Gen.21.30 Gen.22.1 Gen.22.2 Gen.22.5 Gen.22.8 Gen.22.12 Gen.22.13 Gen.22.14 Gen.22.16 Gen.22.17 Gen.22.18 Gen.24.67 Exod.16.4 Exod.20.20 Deut.8.2 Deut.8.16 Deut.12.31 Deut.18.10 Lev.18.21 Lev.20.2 Jer.7.31 Jer.19.5 Jer.32.35 Isa.53.5 Isa.53.10 Mic.6.7 Mic.6.8""".split()}
G={r:None for r in ["Rom 4:3","Rom 4:4","Rom 4:17","Rom 4:19","Rom 4:21","Rom 8:32","Rom 9:7","Gal 3:8","Gal 3:16","Gal 3:18","Gal 4:24","Gal 4:29","Heb 6:13","Heb 6:17","Heb 9:26","Heb 10:4","Heb 11:17","Heb 11:18","Heb 11:19","Jas 1:13","Jas 2:21","Jas 2:22","Jas 2:23","1Pet 1:19","1Pet 3:18","1Cor 15:3","1Cor 15:4"]}
PHRASES=[("Gen.20.6","ἐν καθαρᾷ καρδίᾳ"),("Gen.21.9","παίζοντα μετὰ Ἰσαὰκ"),("Gen.21.12","ἐν Ἰσαὰκ κληθήσεταί σοι σπέρμα"),("Gen.21.13","ὅτι σπέρμα σόν ἐστιν"),("Gen.21.20","ὁ θεὸς μετὰ τοῦ παιδίου"),("Gen.22.1","ἐπείραζεν τὸν Ἀβραάμ"),("Gen.22.2","τὸν ἀγαπητὸν"),("Gen.22.8","ὄψεται ἑαυτῷ πρόβατον"),("Gen.22.12","μηδὲ ποιήσῃς αὐτῷ μηδέν"),("Gen.22.13","ἀντὶ Ἰσαὰκ"),("Gen.22.18","ἀνθ᾽ ὧν ὑπήκουσας")]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-offering.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values()))}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (20,21,22) for r in jcs.drafts_for(ch)}
 assert len(d)==76 and set(d)<=set(sw)
 packet={'id':'SCRIPTURE-ABRAHAM-OFFERING-020','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_current_chapter_rows':76,'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in sw[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped faith/obedience/offering models. Generated from bridge inputs. -/','namespace JCS.AbrahamOffering']
 isa=['theory Abraham_Offering','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.AbrahamOffering.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/AbrahamOffering.model.lean.txt').read_text();im=(R/'formal/Abraham_Offering.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.AbrahamOffering.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.AbrahamOffering']);isa.extend([im,'end'])
 return {'evidence/genesis-20-22-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/AbrahamOffering.lean':'\n'.join(lean)+'\n','formal/Abraham_Offering.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'76 draft bindings; {len(H)+len(G)} tag vectors; 31 paired model obligations; 11 Greek phrase checks')
