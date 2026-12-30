#!/usr/bin/env python3
"""Checkpoint 035: explicit verse review and reversible integrated candidate.
Review rows contain linguistic judgments; checks prove provenance, completeness,
exact patch application and fail-closed approval, not the truth of judgments.
"""
import argparse,collections,csv,hashlib,io,json,re
import jcs,reconcile_genesis as prior
ROOT=jcs.ROOT;D='sources/translation-closure/';P='evidence/genesis-translation-closure.json';PREVIEW='translation/genesis-reviewed-candidate.md'
SW=D+'Swete-Genesis.tsv';DEC=D+'decisions.tsv';PIN='2005aab9dd61a6056486a6d36081db849a4eff94104b795fd3c1336f06f082c8'
STUDIES=['evidence/genesis-reconciliation-witnesses.json','evidence/atonement-reconciliation.json','evidence/messiah-convergence.json']
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def ref(x):return 'Gen.'+x
def native(r):
 c,v=map(int,r.split('.')[1:]);return f'{31}.{55}' if (c,v)==(32,1) else f'{c}.{v-1}' if c==32 else f'{c}.{v}'
def generate():
 c=jcs.corpus();records={r['verse']:r for r in jcs.validate(c)};old=jcs.read('evidence/genesis-reconciliation.json');assert len(records)==1533
 inventory={x['reference']:x for x in old['alternate_inventory']};inherited={x['reference']:x for x in old['patches']};assert len(inventory)==309 and len(inherited)==8
 # Pin the complete retained printed witness; not a new manuscript collation.
 assert sha(SW)==PIN; sw={}
 for x in csv.DictReader(io.StringIO((ROOT/SW).read_text()),delimiter='\t'):
  k=x['chapter']+'.'+x['verse'];assert k not in sw;sw[k]=x['text']
 assert len(sw)==1535
 # Check selected previous Swete projections against full retained parent by native numbering.
 checks=0
 for p in sorted((ROOT/'sources').glob('*/swete-genesis*.tsv')):
  for row in csv.DictReader(io.StringIO(p.read_text()),delimiter='\t'):
   if set(row)!={'chapter','verse','text'}:continue
   k=row['chapter']+'.'+row['verse'];assert sw[k]==row['text'],(p,k);checks+=1
 # Prior study groups are real, possibly overlapping sets, not new axioms.
 studies={}
 for p in STUDIES:
  for g in jcs.read(p)['groups']:
   assert g['id'] not in studies;studies[g['id']]={'path':p,'sha256':sha(p),'group':g['id']}
 source_rows={};decisions={};previous_counts=collections.Counter();codes={'K':'retain_contextually_preferred','R':'revise_contextually_preferred','O':'bounded_open_candidate'}
 for x in csv.DictReader(io.StringIO((ROOT/DEC).read_text()),delimiter='\t'):
  r=ref(x['reference']);assert r in inventory and r not in decisions
  q=records[r];ii=inventory[r];assert q['candidate_sha256']==ii['candidate_sha256'] and q['model']['alternatives']==ii['alternatives']
  base=q['candidate'];before=inherited[r]['after'] if r in inherited else base
  if r in inherited:assert inherited[r]['base_sha256']==q['candidate_sha256'] and jcs.digest(before)==inherited[r]['after_sha256']
  after=before;patches=[]
  if x['old_span']:
   aa=x['old_span'].split('|||');bb=x['new_span'].split('|||');assert len(aa)==len(bb)
   for a,b in zip(aa,bb):
    assert a and b and a!=b and after.count(a)==1,(r,a);after=after.replace(a,b);patches.append({'before':a,'after':b})
  else:assert not x['new_span']
  assert x['status'] in codes and (x['status']!='R' or patches) and (x['status']!='K' or not patches)
  assert x['basis'] and x['genesis_controls']
  refs=[r]+[ref(t) for t in x['genesis_controls'].split()];assert len(refs)==len(set(refs)) and all(t in c for t in refs),(r,refs)
  st=[studies[g] for g in x['study_groups'].split()]
  for t in refs:
   g=native(t);assert g in sw,(t,g)
   # Exact native verse coordinates, known offset after Laban's farewell. Chapter 31 split verses are not silently merged.
   source_rows[t]={'hebrew_token_ids':[i['id'] for i in c[t]['tokens']],'hebrew_main_text_sha256':jcs.digest(' '.join(i['display'] for i in c[t]['tokens'])),'source_note_count':c[t]['source_note_count'],'swete_native_ref':g,'swete_text_sha256':jcs.digest(sw[g])}
  old_state=ii['disposition'];previous_counts[old_state]+=1
  # Alternate readings remain visible even when their contextual preference differs.
  decisions[r]={'reference':r,'base_candidate_sha256':q['candidate_sha256'],'inherited_candidate_sha256':jcs.digest(before),'before':before,'after':after,'candidate_sha256':jcs.digest(after),'disposition':codes[x['status']],'prior_disposition':old_state,'patches':patches,'original_alternatives':ii['alternatives'],'prior_note':ii['note'],'basis':x['basis'],'genesis_controls':refs[1:],'cumulative_study_groups':st,'reopening_rule':'Reopen if morphology, discourse, relevant lexical usage or independent textual witness contradicts this specific basis; bounded-open rows explicitly retain competing readings.','release':'BLOCKED'}
 assert set(decisions)==set(inventory)
 # Additional explicit variant case already in prior reconciliation but not in its alternate queue.
 v='Gen.46.27';q=records[v];g=native(v);source_rows[v]={'hebrew_token_ids':q['source_token_ids'],'hebrew_main_text_sha256':jcs.digest(' '.join(i['display'] for i in c[v]['tokens'])),'source_note_count':c[v]['source_note_count'],'swete_native_ref':g,'swete_text_sha256':jcs.digest(sw[g])}
 assert 'seventy' in q['candidate'].lower() and 'ἑβδομήκοντα πέντε' in sw[g]
 supplement={'reference':v,'candidate':q['candidate'],'candidate_sha256':q['candidate_sha256'],'disposition':'bounded_open_candidate','basis':'WLC total seventy; Swete seventy-five and Acts 7:14 reception; counts and added descendant details are edition-specific. No silent harmonization.','study':studies['edition_conflicts'],'release':'BLOCKED'}
 all_candidates={r:(decisions[r]['after'] if r in decisions else inherited[r]['after'] if r in inherited else q['candidate']) for r,q in records.items()}
 changed={r for r,q in records.items() if all_candidates[r]!=q['candidate']}
 return {'schema_version':1,'scope':'All 309 previously recorded alternate-bearing verses reviewed; not every ambiguity in Genesis, not complete collation, not approval. Integrated preview includes every verse.','source':{'hebrew_blob_sha1':jcs.verify_source()['git_blob_sha1'],'hebrew_sha256':jcs.verify_source()['sha256'],'swete_path':SW,'swete_parent_sha256':PIN,'swete_edition':'Swete Genesis 1909 (reprinted 1925), OpenLXX CC0 transcription','swete_revision':'3cdcb910b1574976428fc24c1914f42267411c47','swete_origin':'https://github.com/openlxx/openlxx.org/blob/3cdcb910b1574976428fc24c1914f42267411c47/data/sources/swete/01-gen.tsv','swete_prior_projection_rows_checked':checks,'native_numbering':'WLC Genesis 32:1 = Swete 31:55; WLC 32:2–33 = Swete 32:1–32. Swete chapter 31 includes split verse labels. No corresponding same-numbered row presumed to be same witness when different.','manual_decisions_sha256':sha(DEC),'inherited_overlay_sha256':sha('evidence/genesis-reconciliation.json')},'metrics':{'base_verses':len(records),'reviewed_alternate_verses':len(decisions),'original_alternate_renderings_retained':sum(len(d['original_alternatives']) for d in decisions.values()),'prior_dispositions_reviewed':dict(previous_counts),'current_dispositions':dict(collections.Counter(d['disposition'] for d in decisions.values())),'revision_rows':sum(bool(d['patches']) for d in decisions.values()),'integrated_changed_verses':len(changed),'distinct_source_rows':len(source_rows),'supplemental_variant_controls':1,'human_approved':0,'release_blocked':len(jcs.release_errors(list(records.values())))},'source_rows':source_rows,'decisions':list(decisions.values()),'supplemental_variants':[supplement],'inherited_patches_outside_queue':[inherited[r] for r in inherited if r not in inventory],'candidate_hashes':{r:jcs.digest(t) for r,t in all_candidates.items()},'release':'BLOCKED'}
def render(d):
 records={r['verse']:r for r in jcs.validate()};dec={x['reference']:x for x in d['decisions']};priorpatch={x['reference']:x for x in jcs.read('evidence/genesis-reconciliation.json')['patches']};extra={x['reference'] for x in d['supplemental_variants']}
 lines=['# Judean Christian Scriptures — Genesis','', '**Checkpoint 035: integrated working translation, not approved.**','', 'All fifty chapters; previous drafts preserved. Double dagger (‡) after a verse number marks a bounded-open source or interpretation decision; dagger (†) marks a context-preferred reviewed decision. Unmarked verses retain the prior draft or inherited overlay and have not received full verse-level review. See `evidence/genesis-translation-closure.json` for sources, notes, original alternatives, exact patches and hashes.','']
 for r,q in records.items():
  ch,v=r.split('.')[1:];x=dec.get(r);candidate=x['after'] if x else priorpatch[r]['after'] if r in priorpatch else q['candidate'];assert jcs.digest(candidate)==d['candidate_hashes'][r]
  if v=='1':lines.extend(['',f'## Genesis {ch}',''])
  mark='‡' if r in extra or x and x['disposition']=='bounded_open_candidate' else '†' if x else ''
  lines.append(f'**{v}{mark}** {candidate}');lines.append('')
 return '\n'.join(lines)+'\n'
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');o=a.parse_args();d=generate();p=render(d)
 if o.write:(ROOT/P).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');(ROOT/PREVIEW).write_text(p)
 else:assert d==jcs.read(P) and p==(ROOT/PREVIEW).read_text()
 print(json.dumps(d['metrics'],ensure_ascii=False,indent=2))
