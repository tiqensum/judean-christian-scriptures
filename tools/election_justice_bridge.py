#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/election-justice'
H={
'Gen.18.17':[2,4,7],'Gen.18.18':[1,2,6,9],'Gen.18.19':[1,2,4,6,8,10,11,13,14,15,16,17,23],
'Gen.18.20':[2,6,7,9],'Gen.18.21':[0,2,3,6,9,10],'Gen.18.23':[4,5,7],
'Gen.18.24':[2,3,7,9,10,11],'Gen.18.25':[5,6,8,10,11,14,19],
'Gen.18.26':[2,3,5,6,9,12],'Gen.18.32':[9,11,14,15,16],
'Gen.19.5':[11,13,14],'Gen.19.8':[4,6,7,13,18,21,25],
'Gen.19.9':[6,7,8,10,13,18],'Gen.19.13':[1,8,12,14],
'Gen.19.15':[14,15,16,17],'Gen.19.16':[0,1,9,10,12,13],
'Gen.19.17':[5,7,9,16,18],'Gen.19.19':[4,7,11,13,22],
'Gen.19.21':[3,4,8,9,11],'Gen.19.22':[2,5,8,9],'Gen.19.24':[0,1,6,7,9],
'Gen.19.26':[0,1,3,4,5],'Gen.19.29':[1,2,6,9,10,12,14],
'Isa.5.7':[4,11,13,14,16],'Jer.9.23':[6,11,12,13,14,18],
'Jer.22.3':[3,4,5,6,10,11,12,16,18,20],'Jer.22.16':[0,2,3,8,9],
'Ezek.16.49':[3,4,6,7,9,15,16,17,18],'Ezek.16.50':[0,2,4,7],
'Ezek.16.53':[0,2,4,5,6,8,9,12],'Ezek.18.20':[0,1,3,5,6,7,9,10,14,18],
'Ezek.18.21':[0,2,7,11,12,13,14,16,17],'Ezek.18.24':[0,1,2,3,4,13,16,17,25],
'Ezek.33.11':[8,9,10,13,15,16,17,18,22],'Amos.3.2':[0,2,4,7,8,12],
'Amos.5.24':[0,2,3,5],'Mic.6.8':[7,11,12,13,14,15],
'Deut.24.16':[1,4,6,8,10,11,12],'Lev.19.15':[2,3,5,9,12,13]}
G={'Rom 2:6':[1,2,5],'Rom 2:11':[0,3,6],'Rom 3:23':[0,2,4],'Rom 3:24':[0,1,4,7,10],
'Rom 4:3':[5,7,11,14],'Jas 2:17':[3,5,7,8],'Jas 2:22':[3,4,6,11,13,14],
'Heb 13:2':[1,3,7,9,10],'2Pet 2:6':[2,5,7,8,10],'2Pet 2:7':[1,2,3,9,11],
'2Pet 2:9':[0,2,4,5,6,9,10,11,12],'Jude 1:7':[1,13,17,18,20,21,22,23,24],
'Matt 25:40':[3,11,12,15,18,20]}
PHRASES=[('Gen.18.19','ᾔδειν γὰρ ὅτι συντάξει'),('Gen.18.19','ποιεῖν δικαιοσύνην καὶ κρίσιν'),
('Gen.18.25','ὁ κρίνων πᾶσαν τὴν γῆν'),('Gen.19.16','ἐν τῷ φείσασθαι Κύριον αὐτοῦ'),
('Gen.19.19','ἐμεγάλυνας τὴν δικαιοσύνην σου'),('Gen.19.29','ἐμνήσθη ὁ θεὸς τοῦ Ἀβραὰμ'),
('Matt 10:15','ἐν ἡμέρᾳ κρίσεως'),('Luke 17:32','μνημονεύετε τῆς γυναικὸς Λώτ')]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 gospel={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-gospel-reception.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-justice.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())),'nt_gospel_verse_rows':len(gospel)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (18,19) for r in jcs.drafts_for(ch)}
 assert len(d)==71 and set(d)<=set(sw)
 packet={'id':'SCRIPTURE-ELECTION-JUSTICE-019','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_current_chapter_rows':71,'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith('Gen.') else gospel)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped election/justice models. Generated from bridge inputs. -/','namespace JCS.ElectionJustice']
 isa=['theory Election_Justice','  imports Main','begin']
 for ref,pos in {**H,**G}.items():
  if ref in H:
   toks=c[ref]['tokens'] if ref.startswith('Gen.') else hebrew[ref]
   vs=['|'.join(t[k] for k in ('id','lemma','morph')) for t in toks]
  else:
   toks=nt[ref];vs=['|'.join(t[k] for k in ('ordinal','strongs','func_morph','form_morph')) for t in toks]
  n=name(ref);ob=n+'_tag_vector'
  lean +=[f'def {n} : List String := [{", ".join(map(jq,vs))}]',f'theorem {ob} : {n}.length = {len(vs)} ∧ '+' ∧ '.join(f'{n}[{i}]? = some {jq(vs[i])}' for i in pos)+' := by decide']
  isa +=[f'definition {n} :: "string list" where "{n} = [{", ".join(map(iq,vs))}]"',f'lemma {ob}: "length {n} = {len(vs)} \\<and> '+' \\<and> '.join(f'{n} ! {i} = {iq(vs[i])}' for i in pos)+f'" by (simp add: {n}_def)']
  packet['anchors'].append({'reference':ref,'ordered_tokens':toks,'positions':pos})
  packet['correspondence'].append({'id':ob,'lean':'JCS.ElectionJustice.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/ElectionJustice.model.lean.txt').read_text();im=(R/'formal/Election_Justice.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.ElectionJustice.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.ElectionJustice']);isa.extend([im,'end'])
 return {'evidence/genesis-18-19-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/ElectionJustice.lean':'\n'.join(lean)+'\n','formal/Election_Justice.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'71 draft bindings; {len(H)+len(G)} tag vectors; 29 paired model obligations; 8 Greek phrase checks')
