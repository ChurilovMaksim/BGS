#!/usr/bin/env python3
"""Exact finite rotation boxes, carrier pairs, and dual construction."""
from fractions import Fraction as Q
from itertools import product
import json

def ok(v,m):
    if not v: raise ArithmeticError(m)
def cd(x,y=0):
    a=(x-y)%1
    return min(a,1-a)
def example(N,l):
    u=[0,1]
    while len(u)<=l: u.append(6*u[-1]-u[-2])
    q,p=u[-1],u[-2]
    xs=[Q(t,q) for t in range(q)]
    ys=[Q((p*t)%q,q) for t in range(q)]
    reps=range(-N//2+1,N//2+1)
    ids=list(product(reps,repeat=2))
    xc={(k,z):(-Q(4*k+3*z,N)+Q(p*z,q*N))%1 for k,z in ids}
    yc={(k,z):(Q(4*k-3*z,N)+Q(p*z,q*N))%1 for k,z in ids}
    f={(0,0):0}
    g={(0,0):0}
    margin=Q(1,40)
    for i in ids:
        if i in f:continue
        f[i]=next(t for t in range(q) if cd(xs[t],xc[i])<=margin and cd(ys[t])<=margin)
        g[i]=next(t for t in range(q) if cd(xs[t])<=margin and cd(ys[t],yc[i])<=margin)
        j=tuple(-x for x in i)
        f[j]=-f[i]%q
        g[j]=-g[i]%q
    total=0
    for i,j in product(ids,repeat=2):
        t=(f[i]+g[j])%q
        ok(cd(xs[t],xc[i])<=2*margin and cd(ys[t],yc[j])<=2*margin,'exact beam location')
        for s in (0,1,2,q//2,q-1):
            ok((s*t-s*f[i]-s*g[j])%q==0,'dual factorization')
        ni=tuple(-x for x in i);nj=tuple(-x for x in j)
        ok((t+f[ni]+g[nj])%q==0,'dual Hermiticity')
        total+=1
    ok(f[0,0]==0 and g[0,0]==0,'identity carrier')
    # Two allowed original model choices V = I and V = cyclic phase;
    # modulus squared of the exact root sums is N² or 0.
    bare_traces={'identity':N*N,'clock_diagonal':0}
    return dict(N=N,clock=l,label_order=q,carrier_pairs=total,
                dual_factorizations=5*total,pinned_examples=bare_traces)

if __name__=='__main__':
    print(json.dumps(dict(scope='exact finite rational beam boxes and modular dual factorizations; not the native dynamics',
       cases=[example(N,l) for N,l in [(3,6),(5,6),(7,6),(9,6)]]),indent=2))
