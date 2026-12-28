#!/usr/bin/env python3
"""Neutral evidence handoff: reproducible source anchors, not interpretation approval."""
import csv, hashlib, json, unicodedata, re
import jcs
ROOT=jcs.ROOT
OUT='evidence/shared-seedbed-v1.json'
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def norm(s):
    return ' '.join(''.join(x for x in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(x)!='Mn' and (x.isalnum() or x.isspace())).split())
def make():
    c=jcs.corpus()
    sources=jcs.read('sources/seedbed/registry.json')['sources']
    for s in sources:
        assert sha(s['path'])==s['sha256']
    def tsv(path):
        with (ROOT/path).open(encoding='utf-8') as f:
            d={r.get('book','Gen')+'.'+r['chapter']+'.'+r['verse']:r['text'] for r in csv.DictReader(f,delimiter='\t')}
        return d
    sw=tsv(sources[0]['path']); nt=tsv(sources[1]['path'])
    assert len(sw)==sources[0]['rows']==84
    assert len(nt)==sources[1]['rows']
    gp='sources/anthropology/greek-selected.txt'
    assert sha(gp)==jcs.read('sources/anthropology/registry.json')['local_sha256'][gp]
    greek=dict(x.split(' ',1) for x in (ROOT/gp).read_text().splitlines())
    gq='sources/promises/greek-selected.txt'
    assert sha(gq)==jcs.read('sources/promises/registry.json')['local_sha256'][gq]
    promises=dict(x.split(' ',1) for x in (ROOT/gq).read_text().splitlines())
    flood_path='sources/flood/nestle1904-noah-flood.tsv'
    assert sha(flood_path)==jcs.read('sources/flood/registry.json')['sources'][1]['sha256']
    flood=tsv(flood_path)
    def h(ref,codes):
        tokens=c[ref]['tokens']
        lemmas=[re.findall(r'\d+',t['lemma'])[-1] if re.findall(r'\d+',t['lemma']) else t['lemma'] for t in tokens]
        indices=[i for i in range(len(lemmas)-len(codes)+1) if lemmas[i:i+len(codes)]==codes]
        assert indices,(ref,codes,lemmas)
        return {'witness':'OSHB WLC','ref':ref,'source':'sources/oshb/Gen.xml','source_blob_sha1':c[ref]['source_blob_sha1'],'lemmas':codes,'matching_token_ids':[[t['id'] for t in tokens[i:i+len(codes)]] for i in indices]}
    def g(ref,snippet,table,path,witness='Nestle 1904'):
        txt=table[ref]
        assert norm(snippet) in norm(txt),(ref,snippet,txt)
        return {'witness':witness,'ref':ref,'source':path,'source_sha256':sha(path),'row_sha256':jcs.digest(txt),'phrase':snippet}
    s= sources[0]['path']; n=sources[1]['path']
    cases=[
      {'id':'GEN-SON-001','kind':'source_observation','claim':'The Hebrew repeated son title and wife-taking are two source observations; they do not name the fathers’ ontological kind.','anchors':[h('Gen.6.2',['1121','430']),h('Gen.6.4',['1121','430']),h('Gen.6.2',['3947','l','802'])],'limit':'Human covenant, human ruler and heavenly readings remain hypotheses pending evaluation of historical-nature bridge.'},
      {'id':'GEN-SON-002','kind':'source_observation','claim':'The Luke genealogy includes Adam under God; the resurrection comparison speaks of deathlessness, nonmarriage and sons of resurrection.','anchors':[g('Luke.3.38','τοῦ Ἀδὰμ τοῦ Θεοῦ',nt,n),g('03.20.35','οὔτε γαμοῦσιν οὔτε γαμίζονται',greek,gp),g('03.20.36','ἰσάγγελοι γάρ εἰσιν',greek,gp),g('03.20.36','υἱοί εἰσιν Θεοῦ',greek,gp)],'limit':'The comparison does not by itself assert a universal history of the heavenly servants.'},
      {'id':'GEN-SON-003','kind':'source_observation','claim':'Jude and 2 Peter describe judged messengers; the investigation includes human and angelic identity proposals, without naming the Genesis fathers.','anchors':[g('2Pet.2.4','ἀγγέλων ἁμαρτησάντων',flood,flood_path),g('Jude.1.6','ἀγγέλους',flood,flood_path),g('07.15.53','ἐνδύσασθαι ἀθανασίαν',greek,gp)],'limit':'Do not infer impeccability from immortality alone or identify the judged group by chronology alone.'},
      {'id':'GEN-NATIONS-001','kind':'source_observation','claim':'The Hebrew and Swete retain distinct post-flood lineage links, including Cainan in Swete.','anchors':[h('Gen.10.24',['775','3205','853','7974']),g('Gen.10.24','τὸν Καινάμ',sw,s,'Swete Old Greek'),h('Gen.11.12',['775','2421','2568','7970']),g('Gen.11.12','ἑκατὸν τριάκοντα πέντε',sw,s,'Swete Old Greek'),g('Luke.3.36','τοῦ Καϊνὰμ τοῦ Ἀρφαξὰδ',nt,n)],'limit':'Witness-specific age reports and lines remain distinct; no blended chronology.'},
      {'id':'GEN-NAME-001','kind':'source_observation','claim':'Human builders seek a name; YHWH promises to enlarge Abram’s name. Distinguish agents and purposes.','anchors':[h('Gen.11.4',['6213','l','8034']),h('Gen.12.2',['1431','8034']),h('Gen.12.3',['3605','4940','127'])],'limit':'Literary relation, not a claim about all human institutions or historical motives.'},
      {'id':'GEN-PROMISE-002','kind':'source_observation','claim':'Abram’s name and family blessing are distinct from the land promise to his offspring.','anchors':[h('Gen.12.7',['2233','5414','853','776']),g('Gen.12.7','Τῷ σπέρματί σου δώσω τὴν γῆν',sw,s,'Swete Old Greek'),g('09.03.08','ἐνευλογηθήσονται',promises,gq)],'limit':'Collective and representative uses of seed must be assessed in context; land promise and later possession are not identical.'},
      {'id':'GEN-LIFE-003','kind':'source_observation','claim':'Nephesh refers contextually to persons acquired in Haran and Abram’s own threatened life; compare Genesis 2:7.','anchors':[h('Gen.12.5',['5315','834','6213']),h('Gen.12.13',['2421','5315']),h('Gen.2.7',['5315','2416']),g('Gen.12.5','πᾶσαν ψυχὴν ἣν ἐκτήσαντο',sw,s,'Swete Old Greek')],'limit':'Lexical relations do not independently adjudicate an ontology of the interval between death and resurrection.'}
    ]
    premises=[
       {'id':'HIST','status':'hypothesis','meaning':'All relevant heavenly agents were already in the completed state at the time of the narrated acts.','depends_on':['GEN-SON-002'],'closure':'Requires a historical scope argument beyond Luke 20’s comparison.'},
       {'id':'NO_MARRIAGE','status':'hypothesis','meaning':'The completed state excludes marriage for all relevant completed agents.','depends_on':['GEN-SON-002'],'closure':'The resurrection scope is explicit; extension to all relevant completed agents is separately scoped.'},
       {'id':'NO_SIN','status':'hypothesis','meaning':'The completed state excludes sin permanently for all relevant completed agents.','depends_on':['GEN-SON-002','GEN-SON-003'],'closure':'Do not derive from mortality alone; requires a separate permanence argument.'}
    ]
    return {'schema_version':1,'id':'SCRIPTURE-SEEDBED-001','scope':'Genesis 6 and 10–12; evidence reused across implementations. Same digital source is not independent corroboration.','source_blob_sha1':jcs.verify_source()['git_blob_sha1'],'cases':cases,'premises':premises,'draft_chapters':[10,11,12],
      'draft_hashes':{r[0]:jcs.digest(r[1]) for ch in [10,11,12] for r in jcs.drafts_for(ch)},'promotion':'NO: draft and conditional model only; variant collation and external review pending.'}
if __name__=='__main__':
    d=make(); jcs.write(OUT,d); print(f"{d['id']}: {len(d['cases'])} source observations, {len(d['premises'])} explicit bridges, {len(d['draft_hashes'])} bound new draft verses")
