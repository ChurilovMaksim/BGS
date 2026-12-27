#!/usr/bin/env python3
"""Contextual priority sentence only. The four frozen mathematical sources do not change."""
from pathlib import Path
import hashlib,json
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
O=Path(__file__).resolve().parent;R=O/'repo';E='evidence/research/grothendieck_moving_polarization_coherence_20261227/'
T='manuscript/unified_sections/fixed_map_frontier.tex';H=lambda b:hashlib.sha256(b).hexdigest()
original=O/'integration-plan.json';j=json.loads(original.read_text())
assert H((R/T).read_bytes())==j['destinations'][T]
assert '1813/1814' in (R/T).read_text()
assert 'Historical TRACE1290' in (R/'record/claims.json').read_text()
tex=r'''
\paragraph{Priority and scope for TRACE-1849--1852.}
TRACE-1290 already gave the equal-index monomial obstruction in isolation.
The rank-three moment comparison and the uniform physical polarization exclusion
in TRACE-1849 are separate conclusions. TRACE-1813 and TRACE-1814 already used
the rectangular Hilbert--Schmidt modulus bound by selfadjoint dilation and
treated bounded operator-Schmidt or inverse-power near-mode obstructions.
The qualitative moving products above do not give inverse-power temporal
defects. No new proof of the elementary matrix inequality is claimed.
'''
(R/T).write_text((R/T).read_text()+tex)
p=R/E/'README.md';p.write_text(p.read_text()+'\n**Priority.** TRACE1290 already identified the equal-index monomial obstruction. TRACE1813/1814 previously used the rectangular Hilbert–Schmidt modulus bound and give bounded-Schmidt and inverse-power obstructions; nothing here credits those facts anew. The moving products above have no asserted inverse-power temporal defects.\n')
j['priority_context']={'scope':'TRACE1290, TRACE1813/1814; no mathematical source or registry row changed','manuscript_suffix_sha256':H(tex.encode())}
for n in [T,E+'README.md']:j['destinations'][n]=H((R/n).read_bytes())
original.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
