"""Checkpoint 070 Leviticus opening offering families, source-bound candidate and model."""
import csv,hashlib,json,re,unicodedata,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT/'sources/leviticus-purification'
OUT=ROOT/'evidence/leviticus-purification.json';DRAFT=ROOT/'translation/leviticus-04-06-candidate.md'
REG=SOURCE/'registry.json'
PINS={'OSHB-Leviticus-4-6.xml': '5bff61a0527d5ca5c9375ed153f4bdae2eaca96528f009a0ca292b3fa4a8060d', 'Nestle1904-Heb-reception.xml': '5295336f2c2f4738b1b2c6e02332aaa00b3adf433c38001e70193689655f285a', 'Swete-Leviticus-4-6.tsv': '4bacf885ea91fd8a86e176695cab6c282ec337aae8e4905bd8c230eb5b8e392b'}
EXPECTED=[f'{c}.{v}' for c,n in [(4,35),(5,26),(6,23)] for v in range(1,n+1)]
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(d):return json.dumps(d,ensure_ascii=False,indent=2)+'\n'
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and not unicodedata.combining(c)).casefold()
def rows(n):
 with (SOURCE/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def load_hebrew():
 h={}
 for v in ET.parse(SOURCE/'OSHB-Leviticus-4-6.xml').getroot().findall('.//{*}verse'):
  ref=v.attrib['osisID'].removeprefix('Lev.')
  tokens=[];pieces=[]
  for w in v:
   k=w.tag.rsplit('}',1)[-1]
   if k in ('w','seg'):
    t=''.join(w.itertext());tokens.append({'kind':k,'text':t,**w.attrib});pieces.append(t.replace('/','') if k=='w' else t)
  txt=' '.join(pieces).replace(' ־ ','־').replace(' ׃','׃')
  h[ref]={'native_reference':ref,'text':txt,'sha256':sha(txt.encode()),'tokens':tokens}
 assert list(h)==EXPECTED
 return h
def displayed(x):
 c,v=map(int,x.split('.'))
 if c==5 and v>19:return f'6.{v-19}'
 if c==6:return f'6.{v+7}'
 return x
def registry():
 return {'checkpoint':'070','sources':[{'path':str((SOURCE/n).relative_to(ROOT)),'sha256':h,'provenance':p,'license':l} for (n,h),(p,l) in zip(((n,PINS[n]) for n in ('OSHB-Leviticus-4-6.xml','Swete-Leviticus-4-6.tsv','Nestle1904-Heb-reception.xml')),[('OSHB openscriptures/morphhb wlc/Lev.xml Git blob 71dca6003694912dd283b5d4f7e98d0790a123f6; exact native chapter elements', 'Hebrew public domain; OSHB markup CC BY 4.0; Daniel Owens and David Troidl.'),('Swete 1909 fourth edition, BibleHub/Wong NES-Swete-1930, https://biblehub.com/sepd/leviticus/4.htm /5.htm /6.htm; English-adjusted labels; four editorial headings stripped','Underlying public domain; digital transcription GPL v3.0 per source; attribute Eliran Wong.'),('biblicalhumanities/Nestle1904 Hebrews Git blob d2b8660eddee103fcb5db92f77a188986f8c68e6; exact ordered word elements','Nestle 1904 public domain; preserve upstream attribution.')])]}
def generate():
 for n,h in PINS.items():assert sha((SOURCE/n).read_bytes())==h,n
 hb=load_hebrew();gr={r['chapter']+'.'+r['verse']:r['text'] for r in rows('Swete-Leviticus-4-6.tsv')}
 assert list(gr)==[f'{c}.{v}' for c,n in [(4,35),(5,19),(6,30)] for v in range(1,n+1)]
 assert [displayed(x) for x in EXPECTED]==list(gr)
 ds=rows('decisions.tsv');assert [r['reference'] for r in ds]==EXPECTED
 decisions=[]
 for r in ds:
  x=r['reference'];g=displayed(x);assert r['status'] in ('P','O') and r['candidate'] and r['basis_and_alternatives']
  decisions.append({**r,'reference':'Lev.'+x,'hebrew':hb[x],'swete':{'displayed_reference':g,'text':gr[g],'sha256':sha(gr[g].encode())},'candidate_sha256':sha(r['candidate'].encode()),'release':'BLOCKED'})
 controls=[]
 for r in rows('controls.tsv'):
  x=r['reference'];g=displayed(x)
  assert norm(r['hebrew_anchor']) in norm(hb[x]['text']) and norm(r['swete_anchor']) in norm(gr[g]),(r,hb[x]['text'],gr[g])
  controls.append({**r,'reference':'Lev.'+x,'swete_displayed':g,'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[g].encode())})
 nt={}
 for w in ET.parse(SOURCE/'Nestle1904-Heb-reception.xml').getroot():
  a,i=w.attrib['osisId'].split('!');p=nt.setdefault(a,[]);assert int(i)==len(p)+1;p.append(w.text)
 assert list(nt)==['Heb.9.7','Heb.9.13','Heb.9.14','Heb.9.22','Heb.10.1','Heb.10.2','Heb.10.3','Heb.10.4','Heb.10.10','Heb.10.11','Heb.10.12','Heb.10.13','Heb.10.14','Heb.10.18']
 for ref,anchor in [('Heb.9.22','σχεδὸν'),('Heb.10.4','ἀδύνατον'),('Heb.10.14','τετελείωκεν'),('Heb.10.18','ἄφεσις')]:
  assert norm(anchor) in norm(' '.join(nt[ref])),(ref,nt[ref])
 mapping=[]
 for r in rows('formal-map.tsv'):
  refs=r['references'].split()
  mapping.append({'theorem':r['theorem'],'source_references':['Lev.'+x for x in refs],'witnesses':[{'reference':'Lev.'+x,'swete_displayed':displayed(x),'hebrew_sha256':hb[x]['sha256'],'swete_sha256':sha(gr[displayed(x)].encode())} for x in refs],'scope':'Named procedural model; no universal inference beyond stated cases. Absence from procedure means not specified, not universal prohibition.'})
 assert re.findall(r'^theorem (\w+)',(ROOT/'formal/PurificationReparation.lean').read_text(),re.M)==[x['theorem'] for x in mapping]
 return {'checkpoint':'070','book':'Leviticus','base_checkpoint':'069','source_registry':'sources/leviticus-purification/registry.json','source_sha256':{**PINS,**{n:sha((SOURCE/n).read_bytes()) for n in ('decisions.tsv','controls.tsv','formal-map.tsv')}},'metrics':{'draft_verses':len(ds),'hebrew_rows':len(hb),'greek_rows':len(gr),'paired_rows':len(ds),'bounded_open':sum(r['status']=='O' for r in decisions),'hebrew_word_elements':sum(t['kind']=='w' for h in hb.values() for t in h['tokens']),'source_controls':len(controls),'formal_theorems':len(mapping),'nt_reception_verses':len(nt)},'alignment':{'hebrew_native_order':EXPECTED,'displayed_swete_order':list(gr),'mapping':{x:displayed(x) for x in EXPECTED},'note':'Hebrew 5:20–26 = displayed Greek 6:1–7; Hebrew 6:1–23 = displayed Greek 6:8–30. Displayed labels are English-adjusted, not ancient native Greek numbering.'},'source_controls':controls,'formal_mapping':mapping,'reception_witnesses':nt,'reception_edges':[{'source':'Lev.5.11–13','target':'Heb.9.22','relation':'Flour own-offering without animal blood, explicit atonement and forgiveness; Hebrews uses almost in preceding purification clause and separate without blood-shedding forgiveness clause. Scope distinction preserved; not a denial of larger cultic blood context.'},{'source':'Lev.4.5–7','target':'Heb.9.7','relation':'Different inner-space procedures; Hebrews annual inner entry not identical to Leviticus 4.'},{'source':'Lev.4.20','target':'Heb.10.1–4','relation':'Named forgiveness in Torah; later inability of animal blood to remove sins/perfect worshipers; forgiveness and perfection not conflated.'},{'source':'Lev.5.13','target':'Heb.10.10–18','relation':'Later Messiah offering and final forgiveness; no retrojection into wording of Torah.'}],'decisions':decisions,'release':'BLOCKED','human_approved':0}
def render(d):
 out=['# Judean Christian Scriptures — Leviticus 4–6','','Checkpoint 070; Hebrew-primary candidate. ‡ marks bounded-open. Hebrew native numbering; Greek displayed equivalents are in the evidence ledger.',''];last=''
 for r in d['decisions']:
  _,c,v=r['reference'].split('.')
  if last!=c:out.extend(['## Leviticus '+c,'']);last=c
  out.extend(['**'+v+('‡' if r['status']=='O' else '')+'** '+r['candidate'],''])
 return '\n'.join(out)
def main():
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args();d=generate()
 for f,t in [(OUT,dump(d)),(DRAFT,render(d)),(REG,dump(registry()))]:
  if a.check:assert f.read_text()==t,f
  else:f.write_text(t)
 print(d['metrics'])
if __name__=='__main__':main()
