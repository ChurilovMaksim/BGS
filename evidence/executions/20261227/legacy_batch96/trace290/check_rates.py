import json, math, sys
from fractions import Fraction as F
from pathlib import Path
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
p=Path(sys.argv[1]); caps={'8V':'1.0529012','8E':'1.0519234','16V':'1.0534557','16E':'1.0529202'}
rows=[json.loads(l) for l in open(p/'logs/e_r2_cert.jsonl')]; assert len(rows)==4 and {r['fam'] for r in rows}==set(caps)
for r in rows:
 assert (r['k'],r['V'],r['J1'],r['E0'],r['states'],r['a'])==(4000,40,14,10,441,1.0)
 assert r['minx']>0 and math.isfinite(r['r2_upper'])
 assert F(math.nextafter(r['r2_upper'],math.inf))<F(caps[r['fam']]); assert json.loads((p/(r['fam']+'.log')).read_text().splitlines()[-1])==r
 print(r['fam'],r['r2_upper'],'<',caps[r['fam']])
