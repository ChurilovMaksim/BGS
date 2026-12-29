from pathlib import Path
import argparse, json, math
from flint import arb
p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);a=p.parse_args()
arbrows=[json.loads(l) for l in (a.work/'regenerated/N13/logs/c_replay.jsonl').read_text().splitlines()]
direct={r['k']:r for r in map(json.loads,(a.work/'outputs/direct_part1.jsonl').read_text().splitlines())}
def ck(b,m):
 if not b:raise ArithmeticError(m)
def iv(w,part):
 lo,hi=w[part];return arb(math.nextafter(lo,-math.inf)).union(arb(math.nextafter(hi,math.inf)))
result=[]
for ar in arbrows:
 dr=direct[ar['k']]
 for k in ['kind','name','h','s','G','e']:ck(ar[k]==dr[k],'job key')
 for z in ['A','B']:
  A=ar[z];D=dr[z];ck(A['n']==D['n'],'chain length')
  overlaps=all(iv(A,t).overlaps(iv(D,t)) for t in ['re','im'])
  contains=all(iv(A,t).contains(iv(D,t)) for t in ['re','im'])
  ck(overlaps,'Arb and CA-fp intervals disjoint')
  result.append(dict(row=ar['k'],side=z,arb_radius=A['rad'],ca_fp_radius=D['rad'],ratio=A['rad']/D['rad'],overlap=overlaps,arb_contains_ca_fp=contains))
print(json.dumps(dict(windows=len(result),results=result,scope='Targeted all-Arb chain at three original relative twist violation rows; exact freshly regenerated s/Phi/psi, not old raw vectors. Wide interval compounding; no complete all-Arb H2 cap.'),indent=2))
