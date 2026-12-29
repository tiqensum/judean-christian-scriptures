"""Recompute all selected Genesis/Exodus morphology projections; preserve edition differences."""
import csv,hashlib,json,re,sys,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
HERE=Path(__file__).resolve().parent; ROOT=HERE.parent
NS={'o':'http://www.bibletechnologies.net/2003/OSIS/namespace'}
BOOKS=['Genesis','Exodus']
IDS={430,6754,1823,7287,4910,3533,1961,5414}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).casefold()
def rawpath(b):return f'Corpus/{b}Foundation/{b}.oshb.xml'
def project(p,b):
    rows=[]
    for v in ET.parse(p).findall('.//o:verse',NS):
        c,n=map(int,v.get('osisID').split('.')[1:])
        words=[(int(m[0]) if (m:=re.search(r'\d+',w.get('lemma',''))) else 0,w.get('lemma',''),w.get('morph','')) for w in v.findall('.//o:w',NS)]
        ids=[x[0] for x in words]
        bef=any(a[0]==1961 and b[1]=='l' and z[1]=='l/430' for a,b,z in zip(words,words[1:],words[2:]))
        give=any(a[0]==5414 and b[0]==430 for a,b in zip(words,words[1:]))
        give2=any(a[0]==5414 and a[2]=='HVqp1cs/Sp2ms' and b[0]==430 for a,b in zip(words,words[1:]))
        rows.append([BOOKS.index(b)+1,c,n,[i for i in ids if i in IDS],int(bef),int(give),int(give2)])
    return rows
def key(r):return 10000*r[0]+100*r[1]+r[2]
def calc(rows):
    def freq(book):
        counts=[r[3].count(430) for r in rows if r[0]==book]
        return [counts.count(i) for i in range(1,max(counts)+1)]
    def verses(lemma,book=1):return [key(r) for r in rows if r[0]==book and lemma in r[3]]
    return {'genElohimHist':freq(1),'exoElohimHist':freq(2),
       'imageRows':[[key(r),r[3].count(6754)] for r in rows if r[0]==1 and 6754 in r[3]],
       'likenessVerses':verses(1823),'radahVerses':verses(7287),'mashalVerses':verses(4910),'kabashVerses':verses(3533),
       'beForElohim':[key(r) for r in rows if r[4]],'giveElohim':[key(r) for r in rows if r[5]],
       'giveDirectSecondPerson':[key(r) for r in rows if r[6]]}
def tokens(s):return re.findall(r'\w+',norm(s))
if __name__=='__main__':
    local=(HERE/'regency_certificate.json').exists()
    directory=HERE if local else ROOT/'evidence'
    cert=directory/('regency_certificate.json' if local else 'regency-certificate-v0.1.json')
    evidence=directory/('regency_evidence.json' if local else 'regency-evidence-v0.1.json')
    ledger=directory/'regency_ledger.json'
    d=json.loads(cert.read_text());ev=json.loads(evidence.read_text());rows=json.loads(ledger.read_text())
    assert sha(ledger)==d['ledger_sha256']
    assert len(rows)==2746 and len({key(r) for r in rows})==2746
    for i,b in enumerate(BOOKS):
        p=ROOT/rawpath(b)
        if not p.exists() and len(sys.argv)>i+1:p=Path(sys.argv[i+1])
        if p.exists():
            assert sha(p)==d['sources'][b]['sha256']
            assert project(p,b)==[r for r in rows if r[0]==i+1]
        else:print('Retained ledger only for',b,'; supply exact pinned XML for rescan.')
    s=calc(rows);assert s==d['vectors']
    assert s['beForElohim']==[11707,11708,20416,20607,22945]
    assert s['giveDirectSecondPerson']==[20701]
    for packet in ev['pinned_rows']:
        p=ROOT/packet['file']
        if p.exists():
            assert sha(p)==packet['sha256']
            full=list(csv.DictReader(p.open(),delimiter='\t'))
            assert all(r in full for r in packet['rows'])
    # Four exact quote tokens, independently normalize from short visible source fragments.
    fragments=ev['quote_fragments']
    ps=tokens(fragments['ps81_6']);jn=tokens(fragments['john10_34'])
    assert ps[:4]==jn==tokens('ἐγὼ εἶπα Θεοί ἐστε')
    dictionary={k:i+1 for i,k in enumerate(ps)}
    assert list(map(dictionary.get,ps))==d['quote_vectors']['psalmQuote']
    assert list(map(dictionary.get,jn))==d['quote_vectors']['johnQuote']
    # Greek Ex 4 and 18 use the same intermediary phrase; Ex 7 direct predicate.
    g=[r for p in ev['pinned_rows'] if p['file'].endswith('Swete-Exodus.tsv') for r in p['rows']]
    g={(r['chapter'],r['verse']):norm(r['text']) for r in g}
    assert 'τα προσ τον θεον' in g['4','16'] and 'τα προσ τον θεον' in g['18','19']
    assert 'δεδωκα σε θεον φαραω' in g['7','1']
    # Exact equality of source projections in both formal files.
    vs={**s,**d['quote_vectors']}
    for path in [ROOT/'ScriptureLean/Studies/DivineRegency.lean',ROOT/'theories/Divine_Regency.thy',ROOT/'formal/DivineRegency.lean',ROOT/'formal/Divine_Regency.thy']:
        if path.exists():
            for name,val in vs.items():
                m=re.search(r'\b'+name+r'\b[^\n]*?(?::=| = )\s*(\[.*\])',path.read_text())
                assert m,name
                assert json.loads(m[1].replace('(','[').replace(')',']'))==val,(name,m[1])
    print('PASS full 2,746-verse ledger; morphology, exact formula and quote vectors',s)
