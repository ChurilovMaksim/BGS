"""Checked LaTeX-only projection for admission into the existing unified article; no article or standalone chapter is created."""
from pathlib import Path
import hashlib,json,sys
p=Path(__file__).parent/'native_canonical_erasure_of_all_negative_half_calendars_and_full_beyond_lyapunov_slip_prefix.md'
raw=p.read_text()
if hashlib.sha256(raw.encode()).hexdigest()!='2c821252d7b56d0086bc53487b3323becb2f3175584eb67d87aa142263bfef67':raise ValueError('original SHA')
changes=[(r'The sole (K^\alpha) comes',r'The sole \(K^\alpha\) comes',1),('-.019,quad','-.019,\\quad',1),('-.49,quad','-.49,\\quad',1)]
render=raw
for a,b,n in changes:
 if render.count(a)!=n:raise ValueError('occurrence mismatch')
 render=render.replace(a,b)
back=render
for a,b,n in reversed(changes):back=back.replace(b,a)
if back!=raw:raise ValueError('body changed')
if '--stdout' in sys.argv:sys.stdout.write(render)
else:print(json.dumps({'source_sha256':hashlib.sha256(raw.encode()).hexdigest(),'canonical_render_sha256':hashlib.sha256(render.encode()).hexdigest(),'roundtrip_identical':back==raw,'changes':'two missing TeX spacing escapes and one omitted inline-math delimiter pair; proof, register quantities and all coefficient tokens unchanged'},sort_keys=True,indent=2))
