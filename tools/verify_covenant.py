"""Independent source extraction/checker. With pinned XML available, re-scan all 1,533 verses.
In JCS without XML, validate the complete retained compact ledger and named code projections."""
import csv, hashlib, json, re, sys, unicodedata, xml.etree.ElementTree as ET
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
SOURCE='Corpus/GenesisFoundation/Genesis.oshb.xml'
GREEK='Corpus/GenesisFoundation/Swete-Genesis.tsv'
NS={'o':'http://www.bibletechnologies.net/2003/OSIS/namespace'}
KEYS={7200,2896,3947,977,7451,1121,1323,3205}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).casefold()
def seq(xs,pattern):
    it=iter(xs)
    return all(any(y==x for y in it) for x in pattern)
def code(c,v):return int(c)*100+int(v)
def project(p):
    rows=[]
    for verse in ET.parse(p).findall('.//o:verse',NS):
        c,v=verse.get('osisID').split('.')[1:]
        words=[]
        for w in verse.findall('.//o:w',NS):
            m=re.search(r'\d+',w.get('lemma',''))
            words.append((int(m[0]) if m else 0,w.get('morph','')))
        ids=[x for x,_ in words]
        pair=any(a==1121 and b==1323 and 'Ncmpa' in am and 'Ncfpa' in bm for (a,am),(b,bm) in zip(words,words[1:]))
        birth=pair and 3205 in ids
        rows.append([code(c,v),[x for x in ids if x in KEYS],int(birth)])
    return rows
def summarize(rows):
    sg=[[v,[x for x in refs if x in {7200,2896,3947,977}]] for v,refs,_ in rows if 7200 in refs and 2896 in refs]
    return {'see_good_rows':sg,
            'see_good_take':[v for v,refs in sg if seq(refs,[7200,2896,3947])],
            'choose':[v for v,refs,_ in rows if 977 in refs],
            'birth_plural_pair':[v for v,_,b in rows if b],
            'see_evil':[v for v,refs,_ in rows if seq(refs,[7200,7451])]}
def actual_summary(rows):
    s=summarize(rows)
    s['preflood_birth_pair']=[v for v in s['birth_plural_pair'] if v<600]
    return s
if __name__=='__main__':
    here=HERE if (HERE/'covenant_certificate.json').exists() else ROOT/'evidence'
    cert=here/('covenant_certificate.json' if here==HERE else 'covenant-certificate-v0.1.json')
    ledger=here/'covenant_genesis_ledger.json'
    evidence=here/('covenant_evidence.json' if here==HERE else 'covenant-evidence-v0.1.json')
    d=json.loads(cert.read_text());rows=json.loads(ledger.read_text());ev=json.loads(evidence.read_text())
    assert sha(ledger)==d['ledger_sha256'] and len(rows)==1533 and len({v for v,_,_ in rows})==1533
    p=ROOT/SOURCE
    if p.exists():
        assert sha(p)==d['source_sha256'] and project(p)==rows
    elif len(sys.argv)>1:
        p=Path(sys.argv[1]);assert sha(p)==d['source_sha256'] and project(p)==rows
    else:print('SOURCE SCOPE: retained ledger only; provide exact OSHB XML as optional argument for full independent rescan.')
    assert actual_summary(rows)==d['summary']
    assert d['summary']['see_good_take']==[306,602] and d['summary']['choose']==[602,1311]
    assert len(d['summary']['preflood_birth_pair'])==9
    for packet in ev['pinned_rows']:
        path=ROOT/packet['file']
        if path.exists():
            assert sha(path)==packet['sha256']
            full=list(csv.DictReader(path.open(),delimiter='\t'))
            assert all(row in full for row in packet['rows'])
    # Exact-form Greek projections for Genesis 6:2 and 13:11 (not a lemmatized Greek concordance).
    gr=[row for p in ev['pinned_rows'] if p['file']==GREEK for row in p['rows']]
    forms={code(r['chapter'],r['verse']):norm(r['text']) for r in gr}
    assert 'εξελεξαντο' in forms[602] and 'εξελεξατο' in forms[1311]
    assert 'εαυτοισ' in forms[602] and 'εαυτω' in forms[1311]
    # Machine source correspondence, exact input vectors—not semantic equivalence of engines.
    for path,patterns in [(ROOT/'ScriptureLean/Studies/CovenantChoice.lean',('seeGoodRows','chooseVerses','birthVerses','seeEvilVerses')),
                          (ROOT/'theories/Covenant_Choice.thy',('cc_see_good','cc_choose','cc_birth','cc_see_evil')),
                          (ROOT/'formal/CovenantChoice.lean',('seeGoodRows','chooseVerses','birthVerses','seeEvilVerses')),
                          (ROOT/'formal/Covenant_Choice.thy',('cc_see_good','cc_choose','cc_birth','cc_see_evil'))]:
        if path.exists():
            for i,(name,val) in enumerate(zip(patterns,[d['summary']['see_good_rows'],d['summary']['choose'],d['summary']['birth_plural_pair'],d['summary']['see_evil']])):
                m=re.search(r'\b'+name+r'\b[^\n]*?(?::=| = )\s*(\[.*\])',path.read_text())
                assert m,name
                s=m[1]
                if i==0:s=s.replace('(','[').replace(')',']')
                assert json.loads(s)==val,(name,s,val)
    print('PASS full Genesis projection/retained ledger, ordered lemma sequences, birth morphology, Greek exact forms, proof inputs')
    print(d['summary'])
