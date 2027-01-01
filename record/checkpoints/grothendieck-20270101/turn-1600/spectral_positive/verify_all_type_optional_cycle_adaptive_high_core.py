#!/usr/bin/env python3
import json, math, numpy as np
from pathlib import Path
# Synthetic cubic main + optional log of arbitrary-type chart pressure; actual direct multipliers exact.
# Test across canonical cusp/endpoints and moving terminal range, not native quantum traces.
from numpy.polynomial.legendre import leggauss
nodes,weights=leggauss(80);a=(nodes+1)/2;weights=weights/2;qa=(1-a)**3+a**3
cases=[]
for N in (16001,160001):
    d=math.ceil(N**(2/3)/4);W=N/d;D=N**.25;h=N/D**(1/3);K=int(8*D)
    cap=int(math.floor(7*N/4))-math.ceil(5*N/4)
    k=np.arange(1,cap+1,dtype=float);t=k/N
    main=np.ones_like(k);opt=np.zeros_like(k)
    # R0=exp(-D t³ q_a), log RB=-t³ q_a per unit optional dimension.
    for j in range(1,K//3+1):
        n=3*j;mask=k>=n*d
        if not np.any(mask):break
        km=k[mask];f=np.ones_like(km)
        for r in range(1,n):f*=(km-n*d+r)/km
        moment=float(np.dot(weights,qa**j));base=(t[mask]**n)*f*moment
        main[mask]+=((-D)**j/math.factorial(j))*base
        opt[mask]+=(-(-D)**(j-1)/math.factorial(j-1))*base
    G=math.ceil(N**.75)
    pvals=set([math.ceil(5*N/4),N*3//2,math.floor(7*N/4)-G])
    for p0 in np.linspace(math.ceil(5*N/4),math.floor(7*N/4)-G,9):pvals.add(int(p0))
    for p in sorted(pvals):
        g=7*N/4-p;mask=k<=g;m=p+k[mask];w=16*np.maximum(1-4*np.abs(m/N-1.5),0)**2
        A=np.dot(w,k[mask]*main[mask]);B=-np.dot(w,k[mask]*opt[mask]);assert A>0 and B>0
        ratio=A/B;norm=ratio/max(D,(N/g)**3)
        assert 0<norm<1e3
        cases.append({'N':N,'D':D,'g_over_h':g/h,'p_over_N':p/N,'target_dimension_ratio':norm,'A':A,'B':B})
out={'status':'PASS','cases':cases,'normalized_dimension_ratio_range':[min(r['target_dimension_ratio'] for r in cases),max(r['target_dimension_ratio'] for r in cases)],'scope':'synthetic exact duration cubic main + linear optional log, weighted period-adaptive bracket; physical tuning and mixed coefficients analytic proof'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='cases'}))
