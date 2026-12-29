#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/genesis-closure'
H={r:None for r in ([f"Gen.{c}.{i}" for c,n in [(46,34),(47,31),(48,22),(49,33),(50,26)] for i in range(1,n+1)]+['Gen.12.3', 'Gen.12.7', 'Gen.15.13', 'Gen.15.14', 'Gen.15.18', 'Gen.17.7', 'Gen.17.8', 'Gen.23.17', 'Gen.23.20', 'Gen.25.8', 'Gen.25.9', 'Gen.28.13', 'Gen.28.14', 'Gen.33.19', 'Gen.35.11', 'Gen.35.12', 'Gen.35.19', 'Gen.35.22', 'Gen.35.29', 'Gen.37.26', 'Gen.41.52', 'Gen.45.5', 'Gen.45.8', 'Exod.1.5', 'Exod.1.7', 'Exod.1.8', 'Exod.13.19', 'Josh.24.32', '1Chr.5.1', '1Chr.5.2', '2Sam.7.12', '2Sam.7.13', '2Sam.7.14', '2Sam.7.16'])}
G={r:None for r in ['Heb 11:8', 'Heb 11:9', 'Heb 11:10', 'Heb 11:13', 'Heb 11:16', 'Heb 11:17', 'Heb 11:19', 'Heb 11:20', 'Heb 11:21', 'Heb 11:22', 'Heb 11:39', 'Heb 11:40', 'Rev 5:5', 'Rev 5:6', 'Rev 5:9', 'Rev 5:10', 'Rom 12:17', 'Rom 12:18', 'Rom 12:19', 'Rom 12:20', 'Rom 12:21', 'Gal 3:8', 'Gal 3:16', 'Gal 3:17', 'Gal 3:18', 'Gal 3:26', 'Gal 3:29']}
PHRASES=[('Gen.46.3', 'εἰς γὰρ ἔθνος μέγα ποιήσω σε ἐκεῖ'), ('Gen.46.4', 'ἀναβιβάσω σε εἰς τέλος'), ('Gen.46.20', 'ἐγένοντο δὲ υἱοὶ Μαννασσή'), ('Gen.46.22', 'δέκα ὀκτώ'), ('Gen.46.26', 'ἑξήκοντα ἕξ'), ('Gen.46.27', 'ψυχαὶ ἐννέα'), ('Gen.46.27', 'ἑβδομήκοντα πέντε'), ('Gen.47.21', 'κατεδουλώσατο αὐτῷ εἰς παῖδας'), ('Gen.47.31', 'ἐπὶ τὸ ἄκρον τῆς ῥάβδου αὐτοῦ'), ('Gen.48.4', 'κατάσχεσιν αἰώνιον'), ('Gen.48.5', 'ὡς Ῥουβὴν καὶ Συμεὼν'), ('Gen.48.14', 'ἐναλλὰξ τὰς χεῖρας'), ('Gen.48.16', 'ὁ ἄγγελος ὁ ῥυόμενός με'), ('Gen.48.19', 'πλῆθος ἐθνῶν'), ('Gen.48.22', 'σίκιμα ἐξαίρετον'), ('Gen.49.9', 'σκύμνος λέοντος'), ('Gen.49.10', 'τὰ ἀποκείμενα αὐτῷ'), ('Gen.49.10', 'προσδοκία ἐθνῶν'), ('Gen.49.21', 'στέλεχος ἀνειμένον'), ('Gen.49.22', 'Υἱὸς ηὐξημένος'), ('Gen.49.24', 'τὰ τόξα αὐτῶν'), ('Gen.49.29', 'προστίθεμαι πρὸς τὸν ἐμὸν λαόν'), ('Gen.49.33', 'προσετέθη πρὸς τὸν λαὸν αὐτοῦ'), ('Gen.50.14', 'ἀπέστρεψεν Ἰωσὴφ εἰς Αἴγυπτον'), ('Gen.50.19', 'τοῦ γὰρ θεοῦ ἐγὼ εἰμί'), ('Gen.50.20', 'ὁ δὲ θεὸς ἐβουλεύσατο περὶ ἐμοῦ εἰς ἀγαθά'), ('Gen.50.24', 'ἐπισκοπῇ δὲ ἐπισκέψεται'), ('Gen.50.25', 'τὰ ὀστᾶ μου'), ('Gen.50.26', 'ἔθαψαν αὐτὸν'), ('Acts 7:14', 'ψυχαῖς ἑβδομήκοντα πέντε'), ('Acts 7:16', 'ὠνήσατο Ἀβραὰμ'), ('Heb 11:21', 'ἐπὶ τὸ ἄκρον τῆς ῥάβδου αὐτοῦ'), ('Heb 11:22', 'περὶ τῶν ὀστέων αὐτοῦ'), ('Rev 5:5', 'ὁ Λέων ὁ ἐκ τῆς φυλῆς Ἰούδα'), ('Rev 5:5', 'ἡ Ῥίζα Δαυείδ')]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-closure.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-reception.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (46,47,48,49,50) for r in jcs.drafts_for(ch)}
 assert len(d)==146
 alignment={r:r for r in d}
 assert set(alignment)==set(d) and len(set(alignment.values()))==146 and set(alignment.values())<=set(sw)
 packet={'id':'SCRIPTURE-GENESIS-CLOSURE-029','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_alignment':alignment,'swete_alignment_exceptions':{'Gen.46.4': 'MT emphatic bring up, Swete to the end', 'Gen.46.20': 'Swete additional Joseph descendants', 'Gen.46.21': 'Swete other generation assignments', 'Gen.46.22': 'MT fourteen, Swete eighteen', 'Gen.46.27': 'MT two/seventy; Swete nine/seventy-five; Acts 7:14 seventy-five', 'Gen.47.5': 'Swete speech redistributed across 47:5–6', 'Gen.47.6': 'Swete speech and arrival narrative rearranged', 'Gen.47.21': 'MT transfers to cities, Swete enslaves', 'Gen.47.31': 'MT bed, Swete staff, Heb 11:21 staff', 'Gen.48.4': 'Swete to you and your seed; MT to your seed', 'Gen.48.14': 'MT directs hands knowingly, Swete crossed hands', 'Gen.48.22': 'MT shekhem ambiguous, Swete place name', 'Gen.49.10': 'MT shiloh, Swete reserved things and expectation of nations', 'Gen.49.21': 'MT doe/words, Swete stem/produce', 'Gen.49.22': 'divergent Joseph poetic imagery', 'Gen.49.24': 'MT Joseph bow remains firm, Swete opponents bows broken', 'Gen.49.26': 'MT ancestors/desire of ancient hills, Swete mountains and everlasting hills', 'Gen.50.19': 'MT am I in place of God, Swete I am Gods', 'Gen.50.26': 'MT embalmed, Swete buried; both coffin in Egypt'},'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped covenant continuity, inheritance, edition scope, mortality and accountable agency models. Generated from bridge inputs. -/','namespace JCS.GenesisClosure']
 isa=['theory Genesis_Closure','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.GenesisClosure.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/GenesisClosure.model.lean.txt').read_text();im=(R/'formal/Genesis_Closure.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.GenesisClosure.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.GenesisClosure']);isa.extend([im,'end'])
 return {'evidence/genesis-46-50-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/GenesisClosure.lean':'\n'.join(lean)+'\n','formal/Genesis_Closure.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'146 draft bindings; {len(H)+len(G)} tag vectors; {len(generate()["evidence/genesis-46-50-bridge.json"])} certificate characters; {len(PHRASES)} phrase checks')
