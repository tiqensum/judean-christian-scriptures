"""Checkpoint 077: book-level coverage audit, not semantic adjudication."""
import collections,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILES=['offerings','purification','consecration','holiness','examination','atonement','holiness-justice','appointed-times','jubilee-covenant']
# Native OSHB / Leningrad chapter counts, independently compared to pinned complete Lev.xml.
COUNTS=[17,16,17,35,26,23,38,36,24,20,47,8,59,57,33,34,16,30,37,27,24,33,44,23,55,46,34]
EXPECTED=[f'Lev.{c}.{v}' for c,n in enumerate(COUNTS,1) for v in range(1,n+1)]
def generate():
 by={};segments=[];all_refs=[];swete=[]
 for stem in FILES:
  p=ROOT/'evidence'/('leviticus-'+stem+'.json')
  d=json.loads(p.read_text());ds=d['decisions'];refs=[x['reference'] for x in ds]
  segments.append({'file':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'checkpoint':d['checkpoint'],'first':refs[0],'last':refs[-1],'rows':len(refs)})
  for x in ds:
   ref=x['reference'];assert ref not in by
   native=x['hebrew']['native_reference'];assert ref=='Lev.'+native
   assert x['release']=='BLOCKED' and x['candidate']
   by[ref]={'ledger':str(p.relative_to(ROOT)),'displayed_swete':x['swete'].get('displayed_reference',x['swete'].get('native_reference')),'candidate_sha256':x['candidate_sha256']}
   all_refs.append(ref);swete.append(x['swete'].get('displayed_reference',x['swete'].get('native_reference')))
 assert all_refs==EXPECTED and len(swete)==len(set(swete))==859
 assert by['Lev.5.20']['displayed_swete']=='6.1' and by['Lev.6.23']['displayed_swete']=='6.30'
 return {'checkpoint':'077','scope':'Native verse and unique displayed Swete row coverage, not a completed semantic reconciliation or human approval.','parent_oshb_git_blob':'71dca6003694912dd283b5d4f7e98d0790a123f6','native_chapter_counts':dict(enumerate(COUNTS,1)),'native_verses':len(all_refs),'unique_swete_rows':len(set(swete)),'segments':segments,'verse_index':by,'release':'BLOCKED'}
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
OUT=ROOT/'evidence/leviticus-coverage-077.json'
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
 d=generate()
 if a.check:assert OUT.read_text()==dump(d)
 else:OUT.write_text(dump(d))
 print('BOOK_COVERAGE',d['native_verses'],d['unique_swete_rows'],len(d['segments']))
