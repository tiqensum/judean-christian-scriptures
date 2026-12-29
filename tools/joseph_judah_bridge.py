#!/usr/bin/env python3
"""Exact source binding plus two independently executed kernels for stated scoped relations."""
import argparse,csv,collections,hashlib,json,re
import jcs
R=jcs.ROOT;S=R/'sources/joseph-judah'
H={r:None for r in ([f"Gen.{c}.{i}" for c,n in [(37,36),(38,30),(39,23)] for i in range(1,n+1)]+['Gen.12.3', 'Gen.20.6', 'Gen.22.1', 'Gen.26.24', 'Gen.28.15', 'Gen.30.27', 'Gen.35.12', 'Gen.35.19', 'Gen.35.23', 'Gen.40.8', 'Gen.40.15', 'Gen.41.16', 'Gen.41.25', 'Gen.41.46', 'Gen.42.6', 'Gen.42.9', 'Gen.42.21', 'Gen.42.22', 'Gen.42.38', 'Gen.43.26', 'Gen.43.28', 'Gen.44.33', 'Gen.45.4', 'Gen.45.5', 'Gen.45.7', 'Gen.45.8', 'Gen.45.26', 'Gen.46.12', 'Gen.48.5', 'Gen.48.7', 'Gen.49.3', 'Gen.49.4', 'Gen.49.8', 'Gen.49.10', 'Gen.50.19', 'Gen.50.20', 'Exod.20.16', 'Exod.23.1', 'Exod.23.7', 'Deut.19.15', 'Deut.19.18', 'Deut.25.5', 'Deut.25.6', 'Lev.19.11', 'Lev.19.15', 'Lev.19.16', 'Lev.21.9', 'Ps.105.17', 'Ps.105.18', 'Ps.105.19', 'Ps.51.6', 'Ps.146.4', 'Eccl.9.5', 'Eccl.9.10', '2Sam.7.12', '2Sam.7.13', '2Sam.7.16', '2Sam.13.18', '2Sam.13.19', 'Ruth.4.5', 'Ruth.4.10', 'Ruth.4.12', 'Ruth.4.17', 'Ruth.4.18', 'Ruth.4.19', 'Ruth.4.20', 'Ruth.4.21', 'Ruth.4.22', '1Chr.2.3', '1Chr.2.4', '1Chr.2.5', '1Chr.5.1', '1Chr.5.2', 'Prov.18.13', 'Prov.18.17'])}
G={r:None for r in ['Acts 2:22', 'Acts 2:23', 'Acts 2:24', 'Rom 8:28', 'Rom 8:35', 'Rom 8:36', 'Rom 8:37', 'Rom 8:38', 'Rom 8:39', 'Rom 12:17', 'Rom 12:19', 'Rom 12:21', 'Jas 1:2', 'Jas 1:3', 'Jas 1:12', 'Jas 1:13', 'Jas 1:14', 'Jas 1:15', 'Jas 1:19', 'Jas 1:20', 'Heb 4:15', 'Heb 4:16', 'Heb 7:14', 'Heb 11:13', 'Heb 11:21', 'Heb 11:22', 'Heb 11:35', 'Heb 11:36', 'Heb 11:37', 'Heb 11:38', 'Heb 11:39', 'Heb 11:40', '1Cor 6:18', '1Cor 6:19', '1Cor 6:20', '1Cor 10:12', '1Cor 10:13', '1Pet 2:19', '1Pet 2:20', '1Pet 2:21', '1Pet 2:22', '1Pet 2:23', '1Pet 3:14', '1Pet 3:17', '2Tim 2:22', '2Cor 1:22', 'Eph 1:14']}
PHRASES=[('Gen.37.3', 'χιτῶνα ποικίλον'), ('Gen.37.8', 'βασιλεύων βασιλεύσεις'), ('Gen.37.9', 'ἕνδεκα ἀστέρες'), ('Gen.37.11', 'διετήρησεν τὸ ῥῆμα'), ('Gen.37.13', 'Ἰδοὺ ἐγώ'), ('Gen.37.21', 'εἰς ψυχήν'), ('Gen.37.27', 'ἀδελφὸς ἡμῶν καὶ σὰρξ ἡμῶν'), ('Gen.37.28', 'εἴκοσι χρυσῶν'), ('Gen.37.32', 'ἐπίγνωθι'), ('Gen.37.35', 'πενθῶν εἰς ᾅδου'), ('Gen.37.36', 'Μαδιηναῖοι'), ('Gen.38.8', 'ἀνάστησον σπέρμα τῷ ἀδελφῷ σου'), ('Gen.38.9', 'τοῦ μὴ δοῦναι σπέρμα'), ('Gen.38.18', 'τὸν ἀρραβῶνά'), ('Gen.38.21', 'πόρνη'), ('Gen.38.25', 'Ἐπίγνωθι'), ('Gen.38.26', 'Δεδικαίωται Θαμὰρ ἢ ἐγώ'), ('Gen.38.28', 'Οὗτος ἐξελεύσεται πρότερος'), ('Gen.39.2', 'Κύριος μετὰ Ἰωσήφ'), ('Gen.39.5', 'διὰ Ἰωσήφ'), ('Gen.39.9', 'ἁμαρτήσομαι ἐναντίον τοῦ θεοῦ'), ('Gen.39.12', 'ἔφυγεν καὶ ἐξῆλθεν ἔξω'), ('Gen.39.21', 'κατέχεεν αὐτοῦ ἔλεος'), ('Acts 7:9', 'ζηλώσαντες τὸν Ἰωσὴφ'), ('Matt 1:3', 'τὸν Φαρὲς καὶ τὸν Ζαρὰ ἐκ τῆς Θάμαρ')]
def digest(b):return hashlib.sha256(b).hexdigest()
def name(ref):return ('nt_' if ref[0].isdigit() else '')+ref.lower().replace('.','_').replace(' ','_').replace(':','_')
def jq(v):return json.dumps(v,ensure_ascii=True)
def iq(v):return "''"+v+"''"
def generate():
 c=jcs.corpus();m=json.loads((S/'source-manifest.json').read_text());hebrew=json.loads((S/'hebrew-context.json').read_text())
 for f,h in m['sha256'].items():assert digest((S/f).read_bytes())==h,f
 sw={f'Gen.{a}.{b}':t for a,b,t in (s.split('\t',2) for s in (S/'swete-genesis.tsv').read_text().splitlines()[1:])}
 nt=collections.defaultdict(list)
 for row in csv.DictReader((S/'nestle1904-joseph.tsv').read_text().splitlines(),delimiter='\t'):
  assert int(row['ordinal'])==len(nt[row['reference']])+1
  nt[row['reference']].append(row)
 acts={r:t for r,t in (s.split('\t',1) for s in (S/'nestle1904-reception.tsv').read_text().splitlines()[1:])}
 counts={'hebrew_context_verses':len(hebrew),'swete_verses':len(sw),'nt_tagged_verses':len(nt),'nt_word_rows':sum(map(len,nt.values())), 'nt_verse_rows':len(acts)}
 assert counts==m['counts']
 d={r[0]:jcs.digest(r[1]) for ch in (37,38,39) for r in jcs.drafts_for(ch)}
 assert len(d)==89
 alignment={r:r for r in d}
 assert set(alignment)==set(d) and len(set(alignment.values()))==89 and set(alignment.values())<=set(sw)
 packet={'id':'SCRIPTURE-JOSEPH-JUDAH-026','scope':'Hebrew-first draft, pinned original-language context and scoped paired formal obligations; not doctrinal or philological approval','source_sha256':jcs.verify_source()['sha256'],'draft_sha256':d,'swete_alignment':alignment,'swete_alignment_exceptions':{'Gen.37.3': 'Swete varied/ornamented tunic; Hebrew passim uncertain', 'Gen.37.5': 'Swete lacks MT increase of hatred here', 'Gen.37.9': 'Swete includes father in audience of second dream here', 'Gen.37.28': 'Hebrew twenty silver; Swete twenty gold', 'Gen.37.36': 'MT Medanites, Swete Midianites', 'Gen.38.2': 'MT Shua father; Swete daughter named Shua', 'Gen.38.3': 'MT masculine naming verb, Swete feminine', 'Gen.38.5': 'MT he was at Chezib, Swete she was when she bore them', 'Gen.38.12': 'MT companion, Swete shepherd', 'Gen.38.15': 'Swete adds non-recognition', 'Gen.38.21': 'Hebrew qedesha, Greek porne also in v15', 'Gen.38.28': 'MT past came out first, Swete future', 'Gen.39.17': 'Swete adds speech lie with me'},'counts':counts,'source_manifest':m,'phrase_checks':[],'anchors':[],'correspondence':[]}
 for r,p in PHRASES:
  assert p in (sw if r.startswith("Gen.") else acts)[r],(r,p)
  packet['phrase_checks'].append({'reference':r,'phrase':p})
 lean=['/-! Exact source-tag controls and scoped Joseph, Judah, providence, evidence and accountable agency models. Generated from bridge inputs. -/','namespace JCS.JosephJudah']
 isa=['theory Joseph_Judah','  imports Main','begin']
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
  packet['correspondence'].append({'id':ob,'lean':'JCS.JosephJudah.'+ob,'isabelle':ob,'scope':'ordered tag vector length and consequential position checks, full fields compared in regeneration'})
 lm=(R/'formal/JosephJudah.model.lean.txt').read_text();im=(R/'formal/Joseph_Judah.model.thy.txt').read_text()
 names=re.findall(r'^theorem (\w+)',lm,re.M)
 assert names==re.findall(r'^lemma (\w+)',im,re.M)
 for n in names:packet['correspondence'].append({'id':n,'lean':'JCS.JosephJudah.'+n,'isabelle':n,'scope':'scoped explicit model/countermodel, not an independent linguistic inference'})
 lean.extend([lm,'end JCS.JosephJudah']);isa.extend([im,'end'])
 return {'evidence/genesis-37-39-bridge.json':json.dumps(packet,ensure_ascii=False,indent=2)+'\n','formal/JosephJudah.lean':'\n'.join(lean)+'\n','formal/Joseph_Judah.thy':'\n'.join(isa)+'\n'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
 for f,v in generate().items():
  if a.write:(R/f).write_text(v)
  else:assert (R/f).read_text()==v,f
 print(f'89 draft bindings; {len(H)+len(G)} tag vectors; {len(generate()["evidence/genesis-37-39-bridge.json"])} certificate characters; {len(PHRASES)} phrase checks')
