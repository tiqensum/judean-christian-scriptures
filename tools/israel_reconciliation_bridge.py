#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/israel-reconciliation'
H={r:None for r in (["Gen.%d.%d"%(c,i) for c,n in [(32,33),(33,20),(34,31)] for i in range(1,n+1)]+"""Gen.4.7 Gen.4.10 Gen.4.15 Gen.4.23 Gen.4.24 Gen.12.3 Gen.17.7 Gen.17.10 Gen.17.19 Gen.17.20 Gen.17.21 Gen.17.23 Gen.18.19 Gen.22.17 Gen.25.23 Gen.27.29 Gen.27.35 Gen.27.41 Gen.28.13 Gen.28.14 Gen.28.15 Gen.29.31 Gen.30.21 Gen.31.3 Gen.31.52 Gen.35.1 Gen.35.9 Gen.35.10 Gen.35.11 Gen.35.12 Gen.35.22 Gen.35.23 Gen.35.24 Gen.35.25 Gen.35.26 Gen.36.1 Gen.48.15 Gen.48.16 Gen.49.5 Gen.49.6 Gen.49.7 Lev.19.11 Lev.19.15 Lev.19.17 Lev.19.18 Lev.19.34 Deut.10.16 Deut.10.17 Deut.10.18 Deut.24.16 Hos.12.3 Hos.12.4 Hos.12.5 Hos.12.6 Hos.12.7 Ezek.18.20 Mic.6.8 Zech.8.16 Zech.8.17 Mal.1.2 Mal.1.3""".split())}
G={r:None for r in ["Rom 2:25","Rom 2:28","Rom 2:29","Rom 9:6","Rom 9:7","Rom 9:8","Rom 9:10","Rom 9:11","Rom 9:12","Rom 9:13","Rom 12:17","Rom 12:18","Rom 12:19","Rom 12:20","Rom 12:21","Rom 13:4","Gal 3:16","Gal 3:29","Gal 5:6","Gal 5:14","Gal 5:15","Jas 1:19","Jas 1:20","Jas 4:11","Jas 4:12","1Pet 2:23","1Pet 3:9","Heb 12:14","Heb 12:15","Heb 12:16","Heb 12:17","Eph 4:26","Eph 4:31","Eph 4:32","Col 3:13","2Cor 5:18","2Cor 5:19"]}
# Swete reference is explicit; MT ch 32:1 = Swete 31:55, all other ch32 verses -1.
PHRASES=[("Gen.31.55","Λαβὰν"),("Gen.32.1","οἱ ἄγγελοι τοῦ θεοῦ"),("Gen.32.3","ἀγγέλους"),("Gen.32.10","πάσης δικαιοσύνης"),("Gen.32.20","Ἐξιλάσομαι τὸ πρόσωπον αὐτοῦ"),("Gen.32.24","ἄνθρωπος"),("Gen.32.25","οὐ δύναται πρὸς αὐτόν"),("Gen.32.28","ἐνίσχυσας μετὰ θεοῦ"),("Gen.32.30","ἐσώθη μου ἡ ψυχή"),("Gen.33.4","ἐφίλησεν"),("Gen.33.10","ὡς ἄν τις ἴδοι πρόσωπον θεοῦ"),("Gen.33.11","τὰς εὐλογίας μου"),("Gen.33.18","εἰς Σαλὴμ"),("Gen.33.20","ἐπεκαλέσατο τὸν θεὸν Ἰσραήλ"),("Gen.34.2","ἐταπείνωσεν αὐτήν"),("Gen.34.7","ἄσχημον ἐποίησεν"),("Gen.34.13","μετὰ δόλου"),("Gen.35.10","Ἰσραὴλ ἔσται τὸ ὄνομά σου"),("Gen.49.5","ἀδικίαν"),("Gen.49.7","ἐπικατάρατος ὁ θυμὸς αὐτῶν"),("Acts 7:8","διαθήκην περιτομῆς"),("Matt 18:22","ἑβδομηκοντάκις ἑπτά")]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-israel.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-reception.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (32,33,34) for r in jcs.drafts_for(ch)}
 assert len(d)==84
 alignment={f"Gen.32.{i}": "Gen.31.55" if i==1 else f"Gen.32.{i-1}" for i in range(1,34)}
 alignment.update({r:r for r in d if not r.startswith("Gen.32.")})
 assert set(alignment)==set(d) and len(set(alignment.values()))==84 and set(alignment.values())<=set(sw)
 packet={'id':'SCRIPTURE-ISRAEL-RECONCILIATION-024','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_alignment':alignment,'swete_alignment_exceptions':{'Gen.32.1':'Swete 31:55; Hebrew next chapter, all other chapter 32 references one lower in Swete','Gen.32.2':'Swete 32:1 adds looking and seeing divine camp','Gen.32.11':'Swete 32:10 righteousness formulation versus MT hesed and comparative smallness','Gen.33.4':'MT extraordinary dots over kissed; Swete kiss retained','Gen.33.18':'Swete Salem as place-name; MT shalem safely/whole or place-name','Gen.33.20':'Swete invocation of God of Israel rather than Hebrew altar designation','Gen.34.2':'Swete ethnonym Χορραῖος versus MT Hivite','Gen.34.29':'Swete bodies and goods versus MT wealth and little ones'},'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped Israel identity, reconciliation and justice models. Generated from bridge inputs. -/','namespace JCS.IsraelReconciliation']
 isa=['theory Israel_Reconciliation','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.IsraelReconciliation.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/IsraelReconciliation.model.lean.txt').read_text();im=(R/'formal/Israel_Reconciliation.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.IsraelReconciliation.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.IsraelReconciliation']);isa.extend([im,'end'])
 return {'evidence/genesis-32-34-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/IsraelReconciliation.lean':'\n'.join(lean)+'\n','formal/Israel_Reconciliation.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'84 draft bindings; {len(H)+len(G)} tag vectors; 34 paired model obligations; 22 Greek phrase checks')
