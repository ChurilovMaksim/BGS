#!/usr/bin/env python3
"""High-precision independent cotangent / reflected unitary / marked-lift checks, not a proof of sine convergence."""
from collections import Counter
import mpmath as mp
import numpy as np
import json
if not __debug__: raise RuntimeError("fail closed: run without -O/-OO")
mp.mp.dps=70
c=Counter()
def ck(v,name):
    if not v:raise ValueError(name)
    c[name]+=1
pi=mp.pi
def field(X,W,n,z):return mp.j/n*sum(w*mp.cot(pi*(z-x)/n) for x,w in zip(X,W))
def peak_data(X,n):
    X=sorted(map(mp.mpf,X));out=[];weights=[]
    for j in range(len(X)):
        lo=X[j];hi=X[(j+1)%len(X)]+(n if j+1==len(X) else 0)
        for t in range(178):
            y=(lo+hi)/2
            val=sum(mp.cot(pi*(y-x)/n) for x in X)
            if val>0:lo=y
            else:hi=y
        y=(lo+hi)/2; inv=sum(1/mp.sin(pi*(y-x)/n)**2 for x in X)/n**2
        out.append(y);weights.append(1/inv)
        ck(X[j]<y<X[(j+1)%len(X)]+(n if j+1==len(X) else 0),"true_interlacing_strict")
        ck(abs(sum(mp.cot(pi*(y-x)/n) for x in X))<mp.mpf('1e-45'),"true_gap_stationarity")
    return out,weights
def full(X,n):
    X=sorted(map(mp.mpf,X));y,w=peak_data(X,n)
    ck(abs(sum(w)-n)<mp.mpf('1e-47'),"mean_curvature_exact")
    q=np.ones(n)/np.sqrt(n); U=np.diag([complex(mp.expj(2*pi*x/n)) for x in X])
    val,vec=np.linalg.eig(U@(np.eye(n)-2*np.outer(q,q)))
    for jj,(a,b) in enumerate(zip(y,w)):
        zz=complex(mp.expj(2*pi*a/n)); i=np.argmin(abs(val-zz))
        ck(abs(val[i]-zz)<2e-10,"independent_flat_reflection_peak")
        ck(abs(abs(q@vec[:,i])**2*n-float(b))<3e-9,"independent_reflected_eigenvector_curvature")
        g=X[(jj+1)%n]+(n if jj+1==n else 0)-X[jj]
        ck(b<=pi**2*g*g/8+mp.mpf('1e-40'),"gap_endpoint_weight_bound")
    for h in ('0.137','0.9','2.3'):
        for t in ('-1.11','0.233','1.719','7.3'):
            z=mp.mpc(t,h);a=field(X,[1]*n,n,z);b=field(y,w,n,z)
            ck(mp.re(a)>0 and mp.re(b)>0 and abs(a*b-1)<mp.mpf('1e-45'),"meromorphic_reciprocal_complex_probes")
    for h in (1,2,4):ck(abs(field(X,[1]*n,n,mp.j*n*h)-1)<10*mp.exp(-2*pi*h),"large_height_cotangent_pin")
    return y,w
for n in (2,3,5,8,11):
    full([i+mp.mpf('0.231') for i in range(n)],n)
    full([i+mp.mpf('.19')*mp.sin(7*i+mp.mpf('.2')) for i in range(n)],n)
# Exact even counterexample: reflecting spectral pair ±t changes only peak weights, not peak sites.
y1,w1=full([mp.mpf('.17'),mp.mpf('1.83')],2)
y2,w2=full([mp.mpf('.39'),mp.mpf('1.61')],2)
ck(max(abs(a-b) for a,b in zip(y1,y2))<mp.mpf('1e-49') and max(abs(a-b) for a,b in zip(w1,w2))>mp.mpf('.25'),"unweighted_peak_only_noninjective_even")
# Uniform h/R tail difference, including frequencies near modular seam.
for n in (31,57,101):
    for t in range(1,n//2+1):
        def Q(h):
            return mp.sin(2*pi*t/n)/(n*(mp.cosh(2*pi*h/n)-mp.cos(2*pi*t/n)))
        exact=mp.sin(2*pi*t/n)/n*(mp.cosh(2*pi*3/n)-mp.cosh(2*pi*mp.mpf('.43')/n))/((mp.cosh(2*pi*mp.mpf('.43')/n)-mp.cos(2*pi*t/n))*(mp.cosh(2*pi*3/n)-mp.cos(2*pi*t/n)))
        diff=Q(mp.mpf('.43'))-Q(3);ck(abs(exact-diff)<mp.mpf('1e-61') and abs(diff)*(1+t)**3<25,"two_height_hilbert_tail")
for n in (11,21,41):
    m=(n-1)//2;M=n/(3+mp.sqrt(mp.log(n)));d=(n/2-M)/m
    X=[mp.mpf(n)/2]+[sgn*(M+d*(j+mp.mpf('.5'))) for sgn in (-1,1) for j in range(m)]
    W=1/(sum(1/mp.sin(pi*x/n)**2 for x in X)/n**2)
    ck(abs(sum(mp.cot(-pi*x/n) for x in X))<mp.mpf('1e-62') and W>M/4,"symmetric_exceptional_peak")
    for r in (3,5):
        N=r*n; XX=[x+s*n for s in range(r) for x in X]
        for j in range(r):
            y=j*n
            WW=1/(sum(1/mp.sin(pi*(x-y)/N)**2 for x in XX)/N**2)
            ck(abs(WW-W)<mp.mpf('1e-62'),"actual_curvature_preserved_sector_lift")
        for k in range(1,r):
            ck(abs(sum(mp.expj(2*pi*k*x/N) for x in XX))<mp.mpf('1e-61'),"exact_low_trace_prefix_lift")
print(json.dumps({"pass":True,"checks":dict(c),"scope":"finite true Fourier/cotangent and reflection identities, not infinite-volume Sine2 or rare-mass UI proof"},sort_keys=True))
