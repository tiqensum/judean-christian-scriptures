from pathlib import Path
import json,csv,hashlib,re,unicodedata
here=Path(__file__).resolve().parent
root=here.parent
if (here/'sanctuary_certificate.json').exists():
    cert=here/'sanctuary_certificate.json'; packet=here/'sanctuary_evidence.json'; proj=here/'sanctuary_pinned_rows.json'
else:
    cert=root/'evidence/sanctuary-certificate-v0.1.json';packet=root/'evidence/sanctuary-evidence-v0.1.json';proj=root/'evidence/sanctuary_pinned_rows.json'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
d=json.loads(cert.read_text()); e=json.loads(packet.read_text())
sources=json.loads(proj.read_text())
assert sha(proj)==e['pinned_projection']['sha256']
assert sum(len(x['rows']) for x in sources)==e['pinned_projection']['row_count']
for s in sources:
    p=root/s['file']
    if p.exists():
        assert sha(p)==s['sha256']
        assert all(r in list(csv.DictReader(p.open(),delimiter='\t')) for r in s['rows'])
# Verify exact shared anchors when the package has them; JCS sees the evidence packet.
p=root/e['retained_anchor']['file']
if p.exists():
    assert sha(p)==e['retained_anchor']['sha256']
    rows=list(csv.DictReader(p.open(),delimiter='\t'))
    assert all(r in rows for r in e['retained_anchor']['rows'])
def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).casefold()
hmap=d['hebrew_lemma_ids']
def hid(t):
    return hmap.get(t,hmap.get(t[1:]) if t.startswith('ו') else None)
gmap={norm(k):v for k,v in d['greek_lexical_ids'].items()}
gmap.update({norm(k):gmap[norm(v)] for k,v in d['greek_form_aliases'].items()})
def gid(t):return gmap.get(norm(t))
def tokens(text):
    return [x for x in re.findall(r'[\w]+',norm(text)) if x]
def rows_from(file,chap,vs):
    return [r for s in sources if s['file'].endswith(file) for r in s['rows'] if r['chapter']==str(chap) and int(r['verse']) in vs]
hq=rows_from('Exodus.oshb.tsv',28,range(17,21))
gq=rows_from('Swete-Exodus.tsv',28,range(17,21))
hv=[hid(t) for r in hq for t in tokens(r['text']) if hid(t) is not None]
gv=[gid(t) for r in gq for t in tokens(r['text']) if gid(t) is not None]
ls=d['source_lists']
assert hv==[hid(t) for t in ls['hebrew_exodus']['tokens']],hv
assert gv==[gid(t) for t in ls['greek_exodus']['tokens']],gv
vectors=dict(hebExodus=hv,hebTyre=[hid(t) for t in ls['hebrew_tyre']['tokens']],greekExodus=gv,greekTyreWithMetals=[gid(t) for t in ls['greek_tyre_with_metals']['tokens']],greekCity=[gid(t) for t in ls['greek_city']['tokens']])
assert vectors==d['normalized_vectors']
he,ht,gx,gt,gc=[vectors[k] for k in ['hebExodus','hebTyre','greekExodus','greekTyreWithMetals','greekCity']]
family={gid(k):gid(v) for k,v in d['family_alias'].items()}
calc=dict(hebrew_shared=sum(x in he for x in ht),hebrew_missing=[x for x in he if x not in ht],greek_same_order=[x for x in gt if x not in [13,14]]==gx,greek_metals=[x for x in gt if x in [13,14]],city_lexical_overlap=[x for x in gc if x in gx],city_family_overlap=[family.get(x,x) for x in gc if family.get(x,x) in gx])
assert calc==d['expected']
# Check the guard root forms in exact pinned Hebrew verses and supplemental Num 3:7, with transparent source-specific normalization.
adam=rows_from('Genesis.oshb.tsv',2,[15])[0]['text'];guard=rows_from('Genesis.oshb.tsv',3,[24])[0]['text']
assert 'לעבדה' in norm(adam) and 'ולשמרה' in norm(adam) and 'לשמר' in norm(guard)
num=' '.join(x['clause'] for x in e['supplemental_clauses'] if x['reference']=='Num 3:7')
assert 'ושמרו' in num and 'לעבד' in num
assert d['guard_roots']==dict(adam=[5647,8104],guardian=[8104],levite=[8104,5647])
# Assert the vectors checked by each engine correspond to the reconstructed projections.
lean=root/'ScriptureLean/Studies/SanctuaryOrder.lean'
if not lean.exists():lean=root/'formal/SanctuaryOrder.lean'
hol=root/'theories/Sanctuary_Order.thy'
if not hol.exists():hol=root/'formal/Sanctuary_Order.thy'
if lean.exists():
    for name,val in vectors.items():
        m=re.search(r'def '+name+r' : List Nat := (\[[^\]]+\])',lean.read_text());assert m and json.loads(m[1])==val
if hol.exists():
    names=['so_heb_exodus','so_heb_tyre','so_greek_exodus','so_greek_tyre_metals','so_greek_city']
    for name,val in zip(names,vectors.values()):
        m=re.search(r'"'+name+r' = (\[[^\]]+\])"',hol.read_text());assert m and json.loads(m[1])==val
print('PASS independent source projection comparisons, Hebrew nine/three, Old Greek twelve, city seven/eight, guarded roots; supplemental lists are witness projections, not locally verified full corpus')
print(calc)
