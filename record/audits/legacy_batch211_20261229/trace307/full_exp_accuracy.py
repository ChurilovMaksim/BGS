import argparse,json,sys,math,random
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=192
p=argparse.ArgumentParser();p.add_argument('--scratch',type=Path,required=True);p.add_argument('--archive',type=Path,required=True);p.add_argument('--digit-log',type=Path,required=True);p.add_argument('--full',action='store_true')
a=p.parse_args();sys.path.insert(0,str(a.scratch/'N14/code'));import digits as Dg
rows=[json.loads(l) for l in a.archive.read_text().splitlines()]
log=a.digit_log.read_text().split('code:')[0];bad=json.loads(log)['all_relative_failures']
# Deterministic random survey of actual c3 arguments plus every prior relative-failure twist.
rng=random.Random(30734);values=set(x[-1] for x in bad)
for r in rows:
 for z in Dg.seeds(*r['e']):
  ds=Dg.core(z,18)
  if a.full:values.update(ds)
  else:
   values.add(ds[rng.randrange(len(ds))])
   values.add(max(ds,key=abs))
NS=np.arange(-30,31,dtype=float);count=0;maxulp=[0.,0.];maxabs=[0.,0.];violations=[];nviol=0;seen=set();evaluated=0
for d in sorted(values):
 args=2j*np.pi*NS*d
 phases=np.exp(args)
 for arg,v,n in zip(args,phases,NS):
  # Verify each distinct actual signed argument/output tuple.
  key=(float(arg.imag),float(v.real),float(v.imag))
  count+=1
  if key in seen:continue
  seen.add(key);evaluated+=1
  x=arb(key[0]);true=[x.cos(),x.sin()]
  for j,y in enumerate((float(v.real),float(v.imag))):
   err=abs(arb(y)-true[j]);ulp=math.ulp(y)
   up=float(err.upper());maxabs[j]=max(maxabs[j],up)
   ratio=up/ulp;maxulp[j]=max(maxulp[j],ratio)
   if err.upper()>arb(ulp):
    nviol+=1
    if len(violations)<20:violations.append((d,int(n),j,ratio))
print(json.dumps(dict(sampled_twists=len(values),complex_exp_calls=count,unique_argument_output_tuples=evaluated,max_component_ulps=maxulp,max_component_abs=maxabs,violations_gt_one_ulp=nviol,first_violations=violations,scope='Exhaustive current original-dps34 regenerated argument/output phase checks (libm component ulps), not historical unknown binaries, not entire CA-fp floating arithmetic model.' if a.full else 'Sample only.'),indent=2))
