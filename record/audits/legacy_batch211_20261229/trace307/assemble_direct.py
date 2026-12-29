import json,math,argparse,hashlib
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from flint import arb,acb,ctx
ctx.prec=192
pa=argparse.ArgumentParser();pa.add_argument('--repo',type=Path,required=True);pa.add_argument('--work',type=Path,required=True);pa.add_argument('--assembled',type=Path,required=True);pa.add_argument('--terms',type=Path,required=True)
a=pa.parse_args()
def ck(x,msg):
 if not x:raise ArithmeticError(msg)
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while b:=f.read(1<<20):h.update(b)
 return h.hexdigest()
r=a.repo
rel='computations/verification/lineN15/logs/c3_mid.jsonl'
arch=r/rel;receipt=json.load(open(r/'evidence/executions/20261101/lineNgas/receipt.json'))['sha256']
ck(digest(arch)==receipt[rel],'archived row authenticity')
fresh={}
for j in range(3):
 p=a.work/f'outputs/direct_part{j}.jsonl'
 rows=[json.loads(x) for x in p.read_text().splitlines()]
 ck(len(rows)==520 and {x['k'] for x in rows}==set(range(520*j,520*(j+1))),('part',j))
 fresh.update({x['k']:x for x in rows})
old={x['k']:x for x in map(json.loads,arch.read_text().splitlines())}
ck(set(fresh)==set(old)==set(range(1560)),'row census')
counts=Counter(x['kind'] for x in fresh.values());ck(counts==dict(single=5,single_eps=5,pair=1350,short=200),'kind census')
keys=['kind','name','h','s','G','e']
for k,x in fresh.items():
 ck(all(x[f]==old[k][f] for f in keys),('job mismatch',k))
 ck(all(x[z]['n']==old[k][z]['n'] and x[z]['n']>0 for z in 'AB'),('chain length mismatch',k))
def iv(a,b):
 ck(math.isfinite(a) and math.isfinite(b) and a<=b,'serialized endpoints')
 return arb(math.nextafter(a,-math.inf)).union(arb(math.nextafter(b,math.inf)))
def box(x):return acb(iv(*x['re']),iv(*x['im']))
def W(x):return (box(x['A'])*box(x['B']))**3
def total(rows,terms=False):
 S={(x['name'],int(x['kind']=='single_eps')):W(x) for x in rows.values() if x['kind'] in ('single','single_eps')}
 ck(len(S)==10,'singles')
 total=arb(0);n=0;out=[]
 for k,x in sorted(rows.items()):
  if x['kind']!='pair':continue
  i,j=x['name'].split('+')
  term=abs(W(x)-S[i,0]*S[j,x['h']])
  total+=term;n+=1
  if terms:out.append(dict(k=k,upper=str(term.upper()),interval=str(term)))
 ck(n==1350,'all pair terms')
 if terms:a.terms.write_text(''.join(json.dumps(t)+'\n' for t in out))
 return total
newsum=total(fresh,True);oldsum=total(old)
cap=arb('5.14476e-7')
disjoint=[];same=0;max_mid_diff=F(0);max_ratio=F(0)
for k,x in fresh.items():
 for z in ['A','B']:
  n=x[z];o=old[k][z]
  if n==o:same+=1
  N,O=box(n),box(o)
  if not(N.real.overlaps(O.real) and N.imag.overlaps(O.imag)):disjoint.append((k,z))
  re=abs((F(n['re'][0])+F(n['re'][1])-F(o['re'][0])-F(o['re'][1]))/2)
  im=abs((F(n['im'][0])+F(n['im'][1])-F(o['im'][0])-F(o['im'][1]))/2)
  dist=re+im;max_mid_diff=max(max_mid_diff,dist);max_ratio=max(max_ratio,dist/F(o['rad']))
a.assembled.write_text(''.join(json.dumps(fresh[k])+'\n' for k in sorted(fresh)))
out=dict(fresh_count=1560,window_count=3120,pairs=1350,archived_row_sha256=digest(arch),fresh_raw_sha256=digest(a.assembled),fresh_pair_terms_sha256=digest(a.terms),fresh_arb_interval=str(newsum),fresh_arb_upper=str(newsum.upper()),fresh_cap_pass=bool(newsum.upper()<cap),fresh_strict_margin_lower=str((cap-newsum).lower()),archived_arb_upper=str(oldsum.upper()),archived_cap_pass=bool(oldsum.upper()<cap),exact_box_objects_equal=same,disjoint_boxes=disjoint,max_center_l1_difference=float(max_mid_diff),max_center_l1_over_archived_radius=float(max_ratio),scope='Fresh direct original c3-mid algorithm CA-fp chain on regenerated inputs + Arb scalar postprocess. Not actual old raw identity or all-Arb chain. Overlap is diagnostic, not proof of historical equality.')
print(json.dumps(out,indent=2))
ck(oldsum.upper()<cap,'archived box bound')
ck(newsum.upper()<cap,'fresh direct chain cap not certified')
