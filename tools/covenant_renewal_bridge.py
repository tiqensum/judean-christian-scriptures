#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/covenant-renewal'
H={r:None for r in """Gen.12.3 Gen.15.6 Gen.17.7 Gen.18.19 Gen.20.6 Gen.20.12 Gen.21.31 Gen.22.18 Gen.24.8 Gen.25.23 Gen.25.33 Gen.25.34 Gen.26.2 Gen.26.3 Gen.26.4 Gen.26.5 Gen.26.7 Gen.26.8 Gen.26.9 Gen.26.10 Gen.26.11 Gen.26.12 Gen.26.16 Gen.26.18 Gen.26.19 Gen.26.20 Gen.26.21 Gen.26.22 Gen.26.24 Gen.26.27 Gen.26.28 Gen.26.29 Gen.26.31 Gen.26.33 Gen.26.35 Gen.27.4 Gen.27.7 Gen.27.8 Gen.27.12 Gen.27.13 Gen.27.18 Gen.27.19 Gen.27.20 Gen.27.21 Gen.27.22 Gen.27.23 Gen.27.24 Gen.27.25 Gen.27.27 Gen.27.28 Gen.27.29 Gen.27.32 Gen.27.33 Gen.27.34 Gen.27.35 Gen.27.36 Gen.27.38 Gen.27.39 Gen.27.40 Gen.27.41 Gen.27.45 Gen.28.1 Gen.28.3 Gen.28.4 Gen.28.6 Gen.28.7 Gen.28.9 Gen.28.12 Gen.28.13 Gen.28.14 Gen.28.15 Gen.28.16 Gen.28.17 Gen.28.18 Gen.28.19 Gen.28.20 Gen.28.21 Gen.28.22 Gen.31.13 Gen.32.10 Gen.33.4 Gen.35.1 Gen.35.3 Gen.35.7 Gen.35.9 Gen.35.11 Gen.35.12 Gen.36.8 Deut.2.5 Lev.19.11 Hos.12.3 Hos.12.4 Hos.12.7 Mal.1.2 Mal.1.3 Ezek.18.20 Obad.1.10""".split()}
G={r:None for r in ["Rom 3:8","Rom 4:4","Rom 4:5","Rom 9:11","Rom 9:12","Rom 9:13","Rom 9:14","Rom 9:32","Rom 10:12","Rom 11:20","Rom 11:22","Rom 11:23","Rom 12:18","Gal 3:8","Gal 3:14","Gal 3:16","Gal 3:18","Gal 3:29","Heb 11:20","Heb 12:16","Heb 12:17","Heb 13:5","Eph 4:25","1Pet 2:22"]}
PHRASES=[("Gen.26.3","καὶ στήσω τὸν ὅρκον μου"),("Gen.26.4","ἐνευλογηθήσονται ἐν τῷ σπέρματί σου"),("Gen.26.5","ὑπήκουσεν Ἀβραὰμ"),("Gen.26.19","φρέαρ ὕδατος ζῶντος"),("Gen.26.28","διαθησόμεθα μετὰ σοῦ διαθήκην"),("Gen.27.35","μετὰ δόλου"),("Gen.27.36","πρωτοτοκεῖά μου"),("Gen.28.12","οἱ ἄγγελοι τοῦ θεοῦ ἀνέβαινον καὶ κατέβαινον"),("Gen.28.14","πᾶσαι αἱ φυλαὶ τῆς γῆς"),("Gen.28.17","οἶκος θεοῦ"),("Gen.28.20","Ἐὰν ᾖ Κύριος"),("John 1:51","ἀναβαίνοντας καὶ καταβαίνοντας ἐπὶ τὸν Υἱὸν τοῦ ἀνθρώπου"),("Acts 3:26","ἐν τῷ ἀποστρέφειν ἕκαστον")]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-renewal.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-reception.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (26,27,28) for r in jcs.drafts_for(ch)}
 assert len(d)==103 and set(d)<=set(sw)
 packet={'id':'SCRIPTURE-COVENANT-RENEWAL-022','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_current_chapter_rows':103,'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped covenant renewal and Bethel models. Generated from bridge inputs. -/','namespace JCS.CovenantRenewal']
 isa=['theory Covenant_Renewal','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.CovenantRenewal.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/CovenantRenewal.model.lean.txt').read_text();im=(R/'formal/Covenant_Renewal.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.CovenantRenewal.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.CovenantRenewal']);isa.extend([im,'end'])
 return {'evidence/genesis-26-28-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/CovenantRenewal.lean':'\n'.join(lean)+'\n','formal/Covenant_Renewal.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'103 draft bindings; {len(H)+len(G)} tag vectors; 31 paired model obligations; 13 Greek phrase checks')
