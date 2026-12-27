#!/usr/bin/env python3
"""Remove only two known trailing ASCII spaces in the repository-facing Markdown.
The four independently reviewed original byte sequences stay frozen and reconstructible.
"""
from pathlib import Path
import hashlib,json
O=Path(__file__).resolve().parent;R=O/'repo';p=O/'integration-plan.json';j=json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
claims={'native_all_phase_commuting_product_quasimodes.md':'With \\(C_N e_{r,i}=e_{r+1,i}\\), ','native_overlapping_pair_twirl_coherence_witness.md':'and every \\(G,H\\le\\Lambda_N\\) with \\(|G|,|H|>1\\), '}
j['canonical_whitespace_only']={}
for n,suffix in claims.items():
 path='mathematics/fixed-map/'+n;f=R/path;b=f.read_text();assert H(b.encode())==j['destinations'][path] and b.count(suffix+'\n')==1
 clean=b.replace(suffix+'\n',suffix[:-1]+'\n');assert len(b)==len(clean)+1
 f.write_text(clean);j['destinations'][path]=H(clean.encode());j['canonical_whitespace_only'][n]={'removed_one_trailing_space_after':suffix.strip(),'frozen_bytes_unchanged':True}
p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
