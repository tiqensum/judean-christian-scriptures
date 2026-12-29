"""Independent extraction from pinned complete Nestle1904 Jude & 2 Peter."""
from pathlib import Path
import csv, hashlib, json, unicodedata, re, collections
here=Path(__file__).resolve().parent
source=here/'Judgment-Nestle1904.tsv'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def refcode(bcv):
 b,c=bcv.split();ch,v=map(int,c.split(':'));return (20000 if b=='2Pet' else 10000)+100*ch+v
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c).startswith('L'))
def build():
 rows=list(csv.DictReader(source.open(encoding='utf-8'),delimiter='\t'))
 d=collections.defaultdict(list)
 for r in rows:d[refcode(r['BCV'])].append(r)
 assert set(d)=={*range(20101,20122),*range(20201,20223),*range(20301,20319),*range(10101,10126)}
 assert len(rows)==1555
 keys={'angel':32,'archangel':743,'keep':5083,'guard':5442,'escape':668,'gloom':2217,'dwelling':3613,'tartarus':5020,'satan':4567,'devil':1228,'dominion':2963,'master':1203,'spare':5339,'sin':264,'judgment':2920,'corruption':5356,'hand_over':3860,'revile':987,'revilingNoun':988,'revilingAdj':989,'ifToken':1487,'heaven':3772,'enoch':1802,'michael':3413,'korah':2879,'balaam':903,'noah':3575,'sodom':4670,'cain':2535}
 def g(r):return int(r['strongs'].split('&')[0]) if r['strongs'].split('&')[0].isdigit() else -1
 forms={k:[{'verse':refcode(r['BCV']),'form':r['text'],'lemma':r['lemma'],'morph':r['form_morph'],'ordinal':i+1} for v,rs in sorted(d.items()) for i,r in enumerate(rs) if g(r)==x] for k,x in keys.items()}
 def seq(v):return [g(r) for r in d[v]]
 def phrase(v,pattern):
  a=seq(v);return [i+1 for i in range(len(a)-len(pattern)+1) if a[i:i+len(pattern)]==pattern]
 c={'source':{'edition':'Nestle 1904; CC0 morphology; public domain transcription','url':'https://github.com/biblicalhumanities/Nestle1904/blob/713f28a3b7d4d66132f5aa809fa223fe79762e5d/morph/Nestle1904.csv','blob_sha':'089f908875526b7b7d36d826ad92649e8bd7c5','inclusive_source_lines':[[123794,124891],[127492,127948]],'sha256':sha(source),'verse_count':len(d),'token_count':len(rows)}, 'lexemes':forms,'vectors':{k:[a['verse'] for a in v] for k,v in forms.items()},'phrase_matches':{},'syntax':{}}
 pats={'spared_not':[3756,5339],'for_judgment':[1519,2920],'reserved_gloom':[3739,3588,2217,3588,4655],'flesh_following':[3694,4561],'purpose_participation':[2443,1223,3778,1096,2304,2844,5449]}
 for k,p in pats.items():c['phrase_matches'][k]={'strongs':p,'positions':{str(v):phrase(v,p) for v in sorted(d) if phrase(v,p)}}
 def find(k,v):return [r for r in forms[k] if r['verse']==v]
 c['syntax']={'escape_same_form':find('escape',20104)[0]['form']==find('escape',20220)[0]['form'],'spare_indicative':find('spare',20204)[0]['morph'],'sin_participle':find('sin',20204)[0]['morph'],'jude_reservation':find('keep',10106)[1]['morph'],'jude_reservation_ordinal':find('keep',10106)[1]['ordinal'],'peter_conditional_ordinal':find('ifToken',20204)[0]['ordinal'],'jude6_has_if':bool(find('ifToken',10106))}
 return c
if __name__=='__main__':
 got=build();p=here/'judgment_certificate.json'
 if not p.exists():p.write_text(json.dumps(got,ensure_ascii=False,indent=2)+'\n')
 else:assert json.loads(p.read_text())==got
 print('PASS exact full epistle scan:',got['source']['verse_count'],'verses;',got['source']['token_count'],'tokens')
 print('vectors',json.dumps(got['vectors']))
 print('phrases',got['phrase_matches'],'syntax',got['syntax'])
