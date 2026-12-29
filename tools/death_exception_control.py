#!/usr/bin/env python3
"""Supplemental discriminating controls: Enoch, universal mortality, temporal warning."""
import argparse
import jcs,inheritance_life_judgment as core,reconcile_witnesses as rw
from pathlib import Path
BASE=jcs.ROOT
# Include only exact rows from previously pinned witnesses. Heb 11:5 comes
# from a word-row extract of the same edition, not an independent manuscript.
def generate():
 w=core.load_witnesses()
 p='sources/genesis-closure/nestle1904-closure.tsv';ref='Heb 11:5'
 txt=rw.exact(p,ref)
 assert core.norm('τοῦ μὴ ἰδεῖν θάνατον') in core.norm(txt)
 w[ref]={'reference':ref,'source_path':p,'source_sha256':core.sha(p),'edition':'Nestle 1904 word-row projection','text':txt,'text_sha256':jcs.digest(txt)}
 groups=[
 ('enoch_and_living_change',
  'Gen.5.5 Gen.5.21 Gen.5.22 Gen.5.23 Gen.5.24 Gen.5.27 Heb_11:5 19.09.27 19.09.28 19.11.09 19.11.13 19.11.39 19.11.40 07.15.22 07.15.23 07.15.51 07.15.52',
  'Genesis 5:24 lacks the surrounding death formula and says God took Enoch; Heb 11:5 explicitly describes transfer so as not to see death. Heb 9:27 gives the ordinary appointed-to-die-once pattern within an analogy to Christ’s once-offering; 1 Cor 15:51 says not all will sleep, all will be changed. Heb 11:13 follows Abraham, Sarah and the sojourn/coheir discussion; Heb 11:39 speaks of nonreceipt, not universal prior death.',
  'Mortality is vulnerability/condition, not a claim that every human must experience death before any divine transformation. Retain Enoch’s exception in the transfer report. Do not assert final incorruptibility, destination, or indefinite survival solely from Gen 5:24 or Heb 11:5. Distinguish all in Adam and all in Christ from the event and recipient scopes; the 1 Cor 15:51–52 living-change control prevents a universal prerequisite of prior death.',
  'The precise scope of Heb 11:13’s “all these” and duration of Enoch’s exception remain open; do not use Heb 9:27 to negate Heb 11:5. Elijah’s account and John 3:13 require source acquisition/verification; they are not inferred or added from memory.'),
 ('creature_breath_and_death',
  'Gen.2.7 Gen.6.17 Gen.7.22 Eccl.3.18 Eccl.3.19 Eccl.3.20 Eccl.3.21 Eccl.12.7 Ps.104.29 Ps.104.30',
  'Eccl 3:19 states humans/beasts have one event of death and one ruach; 3:20 all go to one place/dust; 3:21 raises the question of upward human ruach vs downward animal ruach. Eccl 12:7 later says dust returns to earth and ruach returns to God. Flood breath/nostril language includes all dry-land flesh as scoped.',
  'Shared creaturely life/death vocabulary constrains a uniquely human immortal component inference from the words themselves. Retain Eccl 3:21 as a question rather than flattening it into an assertion for either side; the divine return in 12:7 is a distinct positive relation.',
  'Question form, comparison domain, and meaning of upward/downward return need full linguistic review. No inference that all animal and human properties or postmortem states are identical.'),
 ('death_warning_time_and_execution',
  'Gen.2.4 Gen.2.17 Gen.3.3 Gen.3.4 Gen.3.19 Gen.3.22 Gen.3.24 Gen.5.1 Gen.5.2 Gen.5.5 Gen.20.3 Gen.20.7 Gen.26.11 06.05.12',
  'The Hebrew be-yom expression in 2:4 and 5:1 functions in creation recapitulation; the emphatic mot tamut is warning in 2:17 and conditional threat in 20:7. Adam is eventually said to die in 5:5. Gen 3:19 specifies dust return and 3:22–24 bars tree access. Rom 5:12 links sin and death.',
  'Retain in-the-day expression and temporal alternate “when”, rather than insert immediate spiritual death. Separate warning, disobedience, exclusion from life tree, eventual biological death and execution of judgment. The idiom alone does not specify the mechanism or elapsed duration.',
  'Precise construction in 2:17 and narrative timing need independent review; comparison with 2:4/5:1 is a scope control, not proof that these times are identical in reference.')
 ]
 out=[]
 for name,refs,obs,assessment,limit in groups:
  ids=[r.replace('_',' ') for r in refs.split()]
  rows=[w[r] for r in ids]
  out.append({'id':name,'observations':obs,'bounded_assessment':assessment,'reopen':limit,'witnesses':rows})
 # Check the exact discriminating words in the retained texts.
 for ref,phrase in {'Gen.5.24':'כי לקח אתו אלהים','Gen.5.27':'וימת','19.09.27':'ἅπαξ ἀποθανεῖν','07.15.51':'οὐ κοιμηθησόμεθα','Eccl.3.19':'ורוח אחד לכל','Eccl.3.21':'מי יודע','Gen.2.17':'מות תמות','Gen.20.7':'מות תמות'}.items():
  assert core.norm(phrase) in core.norm(w[ref]['text']), (ref,phrase,w[ref]['text'])
 return {'scope':'Supplemental control; original 12-group priority ledger unchanged. Selected existing witnesses; missing Elijah/John 3:13 sources explicitly deferred. No new formal theorem claims.','groups':out,'distinct_references':len({r['reference'] for g in out for r in g['witnesses']}),'witness_uses':sum(len(g['witnesses']) for g in out),'release':'BLOCKED'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');o=p.parse_args();d=generate()
 if o.write:jcs.write('evidence/death-exception-control.json',d)
 else:assert jcs.read('evidence/death-exception-control.json')==d
 print('PASS',len(d['groups']),d['distinct_references'],d['witness_uses'])
