if not __debug__:
    raise RuntimeError('Verification requires assertions; run without -O/-OO')
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib
from flint import arb,ctx
ctx.prec=160
base=Path('/tmp/legacy-spectrum-fast')
def upper(s):
    x=arb(s).upper()
    if not x.is_exact():raise RuntimeError('nonexact outward end')
    m,e=x.man_exp()
    return Q(int(m))*Q(2)**int(e)
def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        while buf:=f.read(1<<20):h.update(buf)
    return h.hexdigest()
c=Q(14142135623731,10**13)
if c*c<=2:raise RuntimeError('invalid sqrt2 upper')
tight=json.loads((base/'tightened_existing.json').read_text())
n=0
for file in sorted(base.glob('actual_*_rest.json')):
    try:d=json.loads(file.read_text())
    except json.JSONDecodeError:continue  # writer may still be closing file
    if not d.get('certified') or d.get('version')!='rest-dyadic-v1':continue
    pre=d['prefix'];b=d['sector'];D=d['D'];prov=d['provenance']
    for suff,field in ((f'_b{b}_mid.npy','mid_sha256'),(f'_b{b}_rad.npy','rad_sha256'),('.json','build_json_sha256')):
        if sha(pre+suff)!=prov[field]:raise RuntimeError(f'input SHA changed {file}')
    u=Q(1,2**53); g=c*(2*D+2)*u/(1-(2*D+2)*u)
    e=Q(0);A={};f=s=None;old=None
    for row in d['logs']:
        k=row['k']
        if old:
            if k!=2*old:raise RuntimeError('non-dyadic log')
            e=2*s*e+e*e+g*f*f+Q(64*D*D,2**1022)
        elif k!=1:raise RuntimeError('missing initial power')
        f=upper(row['fro']);s=upper(row['midpoint_spectral'])
        if min(f,s)<0:raise RuntimeError('negative bound')
        A[k]=s+e;old=k
    key=file.stem.removeprefix('actual_trace223_')
    if key in tight:p=tight[key]['p'];R=Q(tight[key]['R'])
    else:p=d['p'];R=Q(d['R'])
    N=[Q(1)]
    for j in range(1,p+1):
        vals=([A[j]] if j in A else [])+[N[i]*N[j-i] for i in range(1,j)]
        N.append(min(vals))
    t=N[p]/R**p
    if not t<1:raise RuntimeError('dyadic contraction insufficient')
    SY=sum(N[j]/R**(j+1) for j in range(p))/(1-t)
    # Reconstruct perturbation from fresh radius enclosure and actual builder
    # JSON, not output pert metadata; reproduce exact binary64 conversion and pad.
    info=json.loads(Path(pre+'.json').read_text())
    pad=1+Q(1,2**40)
    X=Q.from_float(float(info['Xnorm']))*pad
    pert=sum(Q.from_float(float(info[k]))*pad for k in ('delta1','delta2','Delta'))+upper(d['epsA'])
    F=pert*((SY+1/R)*(1+X/R)+1/R)
    if not F<1:raise RuntimeError('strict rational fresh decision failed '+str(file))
    print(file.name,p,float(F),flush=True); n+=1
print('strict rational redecisions',n)
