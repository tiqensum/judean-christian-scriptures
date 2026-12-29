#!/usr/bin/env python3
"""Exact candidate bindings plus paired source-tag and scoped countermodel obligations."""
import argparse,csv,collections,hashlib,json,re
from pathlib import Path
import jcs
R=jcs.ROOT
S=R/'sources/isaac-ishmael'
H={
'Gen.16.3':[7,20],'Gen.16.6':[11,13],'Gen.16.9':[4,7],'Gen.16.10':[4,5,7],
'Gen.16.11':[10,12,15],'Gen.17.7':[2,6,9,10,14],'Gen.17.11':[5,6],
'Gen.17.12':[8,10,14,16,17],'Gen.17.14':[8,9,13,14],
'Gen.17.19':[2,3,11,12,14,18],'Gen.17.20':[0,1,3,13,16],
'Gen.17.21':[1,2,4,8,9],'Gen.17.23':[3,4,8,11,18],
'Gen.21.10':[8,9,14,16],'Gen.21.13':[4,7],'Gen.25.5':[3,6],
'Gen.26.3':[5,8,14,16],'Gen.28.13':[6,11,18,19]}
G={'Rom 4:11':[1,3,6,8,12,20],'Rom 9:8':[4,6,13,15,16,18],
'Rom 9:11':[2,4,12,13],'Rom 11:20':[2,3,7,8],
'Rom 11:23':[2,4,6,7,12,14],'Gal 3:16':[8,14,24,28],
'Gal 3:29':[0,3,7,10,11],'Gal 4:24':[2,7,14,18],
'Gal 4:30':[12,14,15,24],'Eph 3:6':[2,3,5,7,9,11],
'Heb 11:9':[0,12,14,16,18],'Heb 11:13':[2,5,6,8]}
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus()
 m=json.loads((S/'source-manifest.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-election.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 assert len(nt)==258 and sum(map(len,nt.values()))==4057 and len(sw)==192
 d={r[0]:jcs.digest(r[1]) for ch in (16,17) for r in jcs.drafts_for(ch)}
 assert len(d)==43 and set(d)<=set(sw)
 packet={'id':'SCRIPTURE-ISAAC-ISHMAEL-ELECTION-018','scope':'Hebrew-first draft, edition-bound source controls and scoped model counterexamples, not doctrinal approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_current_chapter_rows':43,'swete_context_rows':len(sw),'nestle_context_verses':len(nt),'nestle_context_words':sum(map(len,nt.values())),'source_manifest':m,'anchors':[],'correspondence':[]}
 lean=['/-! Exact source-tag controls and scoped election models. Generated from bridge inputs. -/','namespace JCS.IsaacIshmaelElection']
 isa=['theory Isaac_Ishmael_Election','  imports Main','begin']
 for ref,pos in {**H,**G}.items():
  if ref in H:
   toks=c[ref]['tokens'];vs=['|'.join(t[k] for k in ('id','lemma','morph')) for t in toks]
  else:
   toks=nt[ref];vs=['|'.join(t[k] for k in ('ordinal','strongs','func_morph','form_morph')) for t in toks]
  n=name(ref);ob=n+'_tag_vector'
  lean +=[f'def {n} : List String := [{", ".join(map(jq,vs))}]',f'theorem {ob} : {n}.length = {len(vs)} ∧ '+' ∧ '.join(f'{n}[{i}]? = some {jq(vs[i])}' for i in pos)+' := by decide']
  isa +=[f'definition {n} :: "string list" where "{n} = [{", ".join(map(iq,vs))}]"',f'lemma {ob}: "length {n} = {len(vs)} \\<and> '+' \\<and> '.join(f'{n} ! {i} = {iq(vs[i])}' for i in pos)+f'" by (simp add: {n}_def)']
  packet['anchors'].append({'reference':ref,'ordered_tokens':toks,'positions':pos})
  packet['correspondence'].append({'id':ob,'lean':'JCS.IsaacIshmaelElection.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/IsaacIshmaelElection.model.lean.txt').read_text()
 im=(R/'formal/Isaac_Ishmael_Election.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.IsaacIshmaelElection.'+n,'isabelle':n,'scope':'scoped explicit model, proof not an independent linguistic inference'})
 lean.extend([lm,'end JCS.IsaacIshmaelElection'])
 isa.extend([im,'end'])
 return {'evidence/genesis-16-17-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/IsaacIshmaelElection.lean':'\n'.join(lean)+'\n','formal/Isaac_Ishmael_Election.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args()
 for f,v in generate().items():
  if args.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print('43 candidate bindings; 192 Swete rows; 258 Nestle verses/4057 words; 30 tag vectors; 22 paired model obligations')
