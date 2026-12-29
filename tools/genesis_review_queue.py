#!/usr/bin/env python3
"""Whole-book source-bound review queue; lexical codes are locators, not meanings."""
import jcs, lexical_probes, json, hashlib, argparse
QUERIES={
 "nephesh":("5315","human nature: living being, person, life and affection"),
 "ruach":("7307","wind, breath, divine agency and personal disposition"),
 "basar":("1320","flesh, kinship, living creatures and mortality"),
 "muth":("4191","death, death warning, agency and causation"),
 "gava":("1478","expire/perish and death-event scope"),
 "asaph":("622","gathering/collection and death idiom"),
 "zera":("2233","offspring, collective and individual referents"),
 "olam":("5769","continuity, duration, age and promise"),
 "achuzzah":("272","holding, territorial promise, burial purchase"),
 "nachalah":("5159","inheritance classification and holdings"),
 "yarash":("3423","inherit, possess, dispossess"),
 "paqad":("6485","attend/appoint and promise visitation"),
 "chesed":("2617","loyal kindness in covenant-associated relations"),
 "emet":("571","truth, reliability and loyalty"),
 "shevet":("7626","scepter and tribe context"),
 "chaqaq":("2710","ruler's staff/legislator ambiguity"),
 "shiloh":("7886","single Genesis locator; competing readings"),
}
RUACH={
"Gen.1.2":"Over waters; divine association and movement; agent, wind and intensity readings need explicit tests.",
"Gen.3.8":"Time/weather circumstance in walking narrative; wind/breeze candidate.",
"Gen.6.3":"Divine possessive in relation to flesh and mortality; disputed verb and scope remain open.",
"Gen.6.17":"Breath of life in all flesh subject to flood; shared living-creature scope.",
"Gen.7.15":"Breath of life identifies entrants including animals.",
"Gen.7.22":"Neshamah + ruach + chayyim + nostrils; dry-land death context, no separable-agent inference.",
"Gen.8.1":"God causes a wind to pass over the earth; waters subside; wind as instrumental action.",
"Gen.26.35":"Bitterness of spirit; emotional relation in living persons.",
"Gen.41.8":"Pharaoh's spirit disturbed; continuing embodied person.",
"Gen.41.38":"Pharaoh's attribution of spirit of God in Joseph; narrator/report distinction.",
"Gen.45.27":"Jacob's spirit revives after testimony and wagons; alive before/after, not bodily resurrection."
}
def generate():
 c=jcs.corpus(); records={r['verse']:r for r in jcs.validate(c)}
 assert len(records)==1533
 groups=[]
 for name,(code,q) in QUERIES.items():
  hits=[]
  for ref,v in c.items():
   for t in v['tokens']:
    if code not in lexical_probes.codes(t):continue
    r=records[ref]
    hit={'reference':ref,'token':t,'candidate_sha256':r['candidate_sha256'],'candidate_verse':r['candidate'],'note':r['model']['hypothesis'],'alternatives':r['model']['alternatives']}
    if name=='ruach':hit['provisional_context']=RUACH[ref]
    hits.append(hit)
  groups.append({'id':name,'code':code,'question':q,'hits':hits,'count':len(hits),'status':'REVIEW_PENDING'})
 assert {x['reference'] for x in next(g['hits'] for g in groups if g['id']=='ruach')}==set(RUACH)
 assert len({x['token']['id'] for x in next(g['hits'] for g in groups if g['id']=='ruach')})==11
 alternatives=[{'reference':ref,'candidate_sha256':r['candidate_sha256'],'alternatives':r['model']['alternatives'],'note':r['model']['hypothesis']} for ref,r in records.items() if r['model']['alternatives']]
 return {'scope':'All 50 Genesis chapters; source tokens and whole-verse candidates. Code matches are not definitions or word-to-English alignment. No candidate approval.','source_blob_sha1':jcs.verify_source()['git_blob_sha1'],'source_sha256':jcs.verify_source()['sha256'],'verse_count':len(records),'blocked_count':len(jcs.release_errors(list(records.values()))),'groups':groups,'alternate_verse_count':len(alternatives),'alternative_count':sum(len(r['alternatives']) for r in alternatives),'alternatives':alternatives}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--write',action='store_true');opts=a.parse_args(); data=generate()
 f='evidence/genesis-review-queue.json'
 if opts.write:jcs.write(f,data)
 else:assert jcs.read(f)==data
 print('PASS',data['verse_count'],data['blocked_count'],len(data['groups']),sum(g['count'] for g in data['groups']),data['alternate_verse_count'],data['alternative_count'])
