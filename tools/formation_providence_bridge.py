#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/formation-providence'
H={r:None for r in """Gen.16.2 Gen.16.7 Gen.16.10 Gen.16.13 Gen.17.20 Gen.18.19 Gen.21.17 Gen.22.11 Gen.22.16 Gen.24.4 Gen.24.8 Gen.24.19 Gen.24.58 Gen.25.23 Gen.26.5 Gen.26.24 Gen.27.19 Gen.27.22 Gen.27.35 Gen.28.13 Gen.28.15 Gen.28.20 Gen.28.21 Gen.28.22 Gen.29.9 Gen.29.10 Gen.29.14 Gen.29.15 Gen.29.17 Gen.29.18 Gen.29.20 Gen.29.23 Gen.29.25 Gen.29.26 Gen.29.27 Gen.29.28 Gen.29.30 Gen.29.31 Gen.29.32 Gen.29.33 Gen.29.34 Gen.29.35 Gen.30.1 Gen.30.2 Gen.30.3 Gen.30.4 Gen.30.5 Gen.30.6 Gen.30.8 Gen.30.9 Gen.30.10 Gen.30.12 Gen.30.14 Gen.30.15 Gen.30.16 Gen.30.17 Gen.30.18 Gen.30.20 Gen.30.21 Gen.30.22 Gen.30.23 Gen.30.24 Gen.30.25 Gen.30.27 Gen.30.30 Gen.30.31 Gen.30.32 Gen.30.33 Gen.30.34 Gen.30.35 Gen.30.36 Gen.30.37 Gen.30.38 Gen.30.39 Gen.30.40 Gen.30.41 Gen.30.42 Gen.30.43 Gen.31.1 Gen.31.3 Gen.31.5 Gen.31.6 Gen.31.7 Gen.31.8 Gen.31.9 Gen.31.10 Gen.31.11 Gen.31.12 Gen.31.13 Gen.31.14 Gen.31.15 Gen.31.16 Gen.31.18 Gen.31.19 Gen.31.20 Gen.31.24 Gen.31.26 Gen.31.29 Gen.31.30 Gen.31.31 Gen.31.32 Gen.31.34 Gen.31.35 Gen.31.36 Gen.31.37 Gen.31.38 Gen.31.39 Gen.31.40 Gen.31.41 Gen.31.42 Gen.31.43 Gen.31.44 Gen.31.45 Gen.31.47 Gen.31.48 Gen.31.49 Gen.31.50 Gen.31.52 Gen.31.53 Gen.31.54 Gen.32.1 Gen.35.2 Gen.35.4 Gen.35.16 Gen.35.18 Gen.35.19 Gen.35.23 Gen.35.24 Gen.35.25 Gen.35.26 Gen.48.15 Gen.48.16 Gen.49.10 Lev.19.11 Lev.19.13 Deut.18.10 Deut.18.11 Deut.21.15 Deut.24.14 Deut.24.15 Hos.12.3 Hos.12.4 Hos.12.7 Hos.12.12 Hos.12.13 Mal.3.5 Ezek.18.20""".split()}
G={r:None for r in ["Rom 5:3","Rom 5:4","Rom 5:5","Rom 8:28","Rom 8:29","Rom 12:17","Rom 12:18","Rom 12:19","Jas 1:2","Jas 1:3","Jas 1:4","Jas 1:13","Jas 5:4","Gal 6:7","Gal 6:9","Heb 11:21","Heb 12:7","Heb 12:11","1Pet 2:19","1Pet 2:20","1Pet 2:21","1Pet 2:22","1Pet 3:9","Eph 6:9","Col 3:25","1Tim 5:18","1Cor 10:13"]}
PHRASES=[("Gen.29.25","ἵνα τί παρελογίσω με"),("Gen.29.27","ἔτι ἑπτὰ ἔτη ἕτερα"),("Gen.29.30","μᾶλλον ἢ Λείαν"),("Gen.29.31","ὅτι μισεῖται Λεία"),("Gen.29.35","ἐξομολογήσομαι Κυρίῳ"),("Gen.30.17","ἐπήκουσεν αὐτῆς ὁ θεός"),("Gen.30.18","Δέδωκέν μοι ὁ θεὸς τὸν μισθόν μου"),("Gen.30.22","ἐμνήσθη δὲ ὁ θεὸς Ῥαχήλ"),("Gen.30.33","ἡ δικαιοσύνη μου"),("Gen.31.3","καὶ ἔσομαι μετὰ σοῦ"),("Gen.31.13","ἐγώ εἰμι ὁ θεὸς ὁ ὀφθείς σοι"),("Gen.31.19","ἔκλεψεν δὲ Ῥαχὴλ"),("Gen.31.32","οὐκ ᾔδει δὲ Ἰακὼβ"),("Gen.31.42","τὸν κόπον τῶν χειρῶν μου"),("Gen.31.53","κατὰ τοῦ φόβου"),("Acts 7:8","τοὺς δώδεκα πατριάρχας"),("Matt 1:2","Ἰακὼβ δὲ ἐγέννησεν τὸν Ἰούδαν")]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-formation.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-reception.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (29,30,31) for r in jcs.drafts_for(ch)}
 assert len(d)==132 and set(d)-set(sw)=={'Gen.31.48','Gen.31.50','Gen.31.52'}
 assert all(r in sw for r in ('Gen.31.48b','Gen.31.50a','Gen.31.52a','Gen.31.52b','Gen.31.55'))
 packet={'id':'SCRIPTURE-FORMATION-PROVIDENCE-023','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_current_chapter_rows':sum(r.startswith(('Gen.29.','Gen.30.','Gen.31.')) for r in sw),'swete_alignment_exceptions':{'Gen.31.48':'48b naming; 52a shared witness wording moved; no forced one-to-one match','Gen.31.50':'50a condition; final witness clause absent from this edition row','Gen.31.52':'52a and 52b split and reordered in edition','Gen.32.1':'Swete 31:55; Hebrew next chapter'},'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped formation and providence models. Generated from bridge inputs. -/','namespace JCS.FormationProvidence']
 isa=['theory Formation_Providence','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.FormationProvidence.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/FormationProvidence.model.lean.txt').read_text();im=(R/'formal/Formation_Providence.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.FormationProvidence.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.FormationProvidence']);isa.extend([im,'end'])
 return {'evidence/genesis-29-31-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/FormationProvidence.lean':'\n'.join(lean)+'\n','formal/Formation_Providence.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'132 draft bindings; {len(H)+len(G)} tag vectors; 34 paired model obligations; 17 Greek phrase checks')
