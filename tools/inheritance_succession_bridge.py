#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/inheritance-succession'
H={r:None for r in """Gen.12.7 Gen.13.15 Gen.15.7 Gen.15.18 Gen.17.8 Gen.17.20 Gen.22.17 Gen.23.2 Gen.23.4 Gen.23.6 Gen.23.9 Gen.23.16 Gen.23.18 Gen.23.20 Gen.24.2 Gen.24.5 Gen.24.7 Gen.24.8 Gen.24.14 Gen.24.16 Gen.24.19 Gen.24.21 Gen.24.23 Gen.24.27 Gen.24.41 Gen.24.43 Gen.24.49 Gen.24.50 Gen.24.57 Gen.24.58 Gen.24.60 Gen.24.63 Gen.24.67 Gen.25.5 Gen.25.6 Gen.25.8 Gen.25.9 Gen.25.11 Gen.25.16 Gen.25.17 Gen.25.21 Gen.25.23 Gen.25.25 Gen.25.26 Gen.25.27 Gen.25.28 Gen.25.31 Gen.25.33 Gen.25.34 Gen.26.3 Gen.27.36 Gen.28.13 Gen.33.4 Gen.33.19 Gen.36.8 Gen.49.33 Gen.50.13 Deut.2.4 Deut.2.5 Deut.7.7 Deut.7.8 Deut.21.15 Deut.21.16 Deut.21.17 Lev.25.23 Mal.1.2 Mal.1.3 Mal.1.4 Hos.12.3 Hos.12.4 Hos.12.7 Ezek.18.20 Obad.1.10 Obad.1.15 Josh.21.43 Josh.21.45 Josh.23.4 Josh.24.32 1Chr.1.32""".split()}
G={r:None for r in ["Rom 4:13","Rom 4:17","Rom 9:6","Rom 9:7","Rom 9:10","Rom 9:11","Rom 9:12","Rom 9:13","Rom 9:14","Rom 9:30","Rom 9:32","Rom 10:9","Rom 10:12","Rom 10:13","Rom 11:17","Rom 11:20","Rom 11:22","Rom 11:23","Gal 3:16","Gal 3:18","Gal 3:29","Heb 11:8","Heb 11:9","Heb 11:13","Heb 11:16","Heb 11:39","Heb 11:40","Heb 12:16","Heb 12:17","1Cor 15:22","1Pet 1:4"]}
PHRASES=[("Gen.23.4","Πάροικος καὶ παρεπίδημος"),("Gen.23.20","εἰς κτῆσιν τάφου"),("Gen.24.8","ἐὰν δὲ μὴ θέλῃ ἡ γυνὴ"),("Gen.24.21","τοῦ γνῶναι"),("Gen.24.58","καὶ εἶπεν Πορεύσομαι"),("Gen.25.8","καὶ προσετέθη πρὸς τὸν λαὸν αὐτοῦ"),("Gen.25.17","καὶ προσετέθη πρὸς τὸ γένος αὐτοῦ"),("Gen.25.16","δώδεκα ἄρχοντες"),("Gen.25.23","Δύο ἔθνη"),("Gen.25.23","ὁ μείζων δουλεύσει τῷ ἐλάσσονι"),("Gen.25.34","ἐφαύλισεν Ἠσαὺ τὰ πρωτοτοκεῖα"),("Gen.33.4","ἔκλαυσαν ἀμφότεροι"),("Gen.50.13","παρὰ Ἐφρὼν τοῦ Χετταίου"),("Acts 7:5","οὐδὲ βῆμα ποδός"),("Acts 7:16","ᾧ ὠνήσατο Ἀβραὰμ")]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-succession.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-acts7.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (23,24,25) for r in jcs.drafts_for(ch)}
 assert len(d)==121 and set(d)<=set(sw)
 packet={'id':'SCRIPTURE-INHERITANCE-SUCCESSION-021','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_current_chapter_rows':121,'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped inheritance/succession models. Generated from bridge inputs. -/','namespace JCS.InheritanceSuccession']
 isa=['theory Inheritance_Succession','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.InheritanceSuccession.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/InheritanceSuccession.model.lean.txt').read_text();im=(R/'formal/Inheritance_Succession.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.InheritanceSuccession.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.InheritanceSuccession']);isa.extend([im,'end'])
 return {'evidence/genesis-23-25-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/InheritanceSuccession.lean':'\n'.join(lean)+'\n','formal/Inheritance_Succession.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'121 draft bindings; {len(H)+len(G)} tag vectors; 32 paired model obligations; 15 Greek phrase checks')
