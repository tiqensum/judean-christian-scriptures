#!/usr/bin/env python3
"""Exact OSHB lemma-code concordance probes, not verified semantic conclusions."""
import json
import jcs
QUERIES={
    "nephesh":{"code":"5315","question":"Which contexts refer to living beings, life, person or other senses?"},
    "ruach":{"code":"7307","question":"Which contexts support wind, breath, disposition or spirit?"},
    "adam":{"code":"120","question":"Which contexts indicate human, humanity or personal name?"},
    "adamah":{"code":"127","question":"How is ground/soil distinguished from earth/land?"},
    "erets":{"code":"776","question":"How does local land differ from earth in context?"},
    "zera":{"code":"2233","question":"When does collective seed/offspring refer to groups or a particular individual?"},
    "mot":{"code":"4191","question":"How does repeated root and verbal form express death?"},
    "ezer":{"code":"5828","question":"What relationships are expressed by help in attested contexts?"},
    "tsela":{"code":"6763","question":"What anatomical or spatial sense is supported?"},
    "shuf":{"code":"7779","question":"Does same-root usage in Genesis 3:15 support the same English verb?"},
    "teshuqah":{"code":"8669","question":"What does desire express in each construction?"},
    "olam":{"code":"5769","question":"What duration is implied in each narrative context?"},
    "shabat":{"code":"7673","question":"Does the verb express ceasing, resting or another sense?"}
}
def codes(token):
    return {piece.strip().split(" ")[0] for piece in (token["lemma"] or "").split("/") if piece.strip()}
def probe(c=None):
    c=c or jcs.corpus()
    results=[]
    for name,q in QUERIES.items():
        hits=[]
        for ref,v in c.items():
            for t in v["tokens"]:
                if q["code"] in codes(t):
                    hits.append({"verse":ref,"token_id":t["id"],"hebrew":t["display"],"lemma":t["lemma"],"morphology":t["morph"]})
        results.append({"id":name,"query":q,"match_count":len(hits),"hits":hits,"state":"candidate corpus probe; sense disambiguation pending"})
    phrase=[]
    for ref,v in c.items():
        for a,b in zip(v["tokens"],v["tokens"][1:]):
            if "5315" in codes(a) and "2416" in codes(b):
                phrase.append({"verse":ref,"token_ids":[a["id"],b["id"]],"hebrew":a["display"]+" "+b["display"],"lemma_codes":[a["lemma"],b["lemma"]]})
    return {"schema_version":1,"source_blob_sha1":jcs.verify_source()["git_blob_sha1"],"scope":"Genesis main-text tokens only; OSHB lemma codes are index keys, not definitions; no manuscript variants or external corpora checked","queries":results,"nephesh_chayyah_adjacent_candidates":phrase}
if __name__=="__main__":
    data=probe();jcs.write("lexicon/genesis-lexical-probes.json",data)
    print(" | ".join(f"{r['id']}={r['match_count']}" for r in data["queries"]))
    print("nephesh/chayyah adjacency:",", ".join(v["verse"] for v in data["nephesh_chayyah_adjacent_candidates"]))
