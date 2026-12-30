#!/usr/bin/env python3
"""Independent test of paired constrained pressure curvature with nonreversible correlated data."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize: raise SystemExit("refusing disabled assertions")
import mpmath as mp
import itertools,json
from collections import Counter
mp.mp.dps=55
C=Counter(); values=[]
for h in range(3):
    K=mp.matrix([[6+h,4,1],[1,8,2+h],[5,1,7+h]])
    for i in range(3):
        mass=sum(K[i,j] for j in range(3))
        for j in range(3):K[i,j]/=mass
    L=K.T-mp.eye(3);L[2,0]=L[2,1]=L[2,2]=1;pi=mp.lu_solve(L,mp.matrix([0,0,1]))
    f=mp.matrix([-3,1,4+h]);g=f-mp.matrix([sum(pi[i]*f[i] for i in range(3))]*3)
    # Independent Green-Kubo sum via stationary fundamental matrix and asymptotic Perron log.
    Pi=mp.matrix(3,3); X=K.copy()
    for i,j in itertools.product(range(3),repeat=2):Pi[i,j]=pi[j];X[i,j]-=pi[j]
    v=mp.lu_solve(mp.eye(3)-X,X*g)
    sig=sum(pi[i]*(g[i]**2+2*g[i]*v[i]) for i in range(3))
    def p(t):
        A=mp.diag([mp.exp(t*x) for x in g])*K
        vals=mp.eig(A,left=False,right=False)
        return mp.log(max(z.real for z in vals))
    assert abs(mp.diff(p,0)-0)<mp.mpf('1e-49')
    assert abs(mp.diff(p,0,2)-sig)<mp.mpf('1e-46')
    assert abs(mp.diff(p,0,3))>mp.mpf('.1') # not symmetric in the single-shore derivatives
    errs=[]
    for t in (mp.mpf('0.009'),mp.mpf('0.0045'),mp.mpf('0.00225'),mp.mpf('0.001125')):
        delta=mp.diff(p,t)-mp.diff(p,-t)
        a,b=mp.diff(p,t),mp.diff(p,-t)
        paired=(t*a-p(t))+(-t*b-p(-t))
        err=paired-delta**2/(4*sig)
        assert abs(err)<mp.mpf('.2')*delta**4
        if errs:assert 13<abs(errs[-1]/err)<19
        errs.append(err);C['correlated_nonsymmetric_curvature_dual_scales']+=1
    values.append(mp.nstr(sig,12))
# check truncated asymmetric J explicitly by all pairs and threshold uniqueness
import numpy as np
from scipy.optimize import minimize_scalar,brentq
for a,b in itertools.product((.4,.7,1.3,1.9),(.25,.55,1.1)):
    J=lambda p:a*p*p if p<0 else b*p*p
    low=-np.sqrt(.5/a);hi=min(np.sqrt(.5/b),.43)
    def cost(d):
        x1=max(low,low+d);x2=min(hi,hi+d)
        if x1>=x2-1e-13: return J(x1)+J(x1-d)
        x=minimize_scalar(lambda v:J(v)+J(v-d),bounds=(x1,x2),method='bounded',options={'xatol':1e-13}).x
        return min(J(x)+J(x-d),J(x1)+J(x1-d),J(x2)+J(x2-d))
    assert abs(J(low)-.5)<2e-15 and cost(hi-low)>.5
    mid=brentq(lambda d:cost(d)-.5,0,hi-low)
    xx=np.linspace(0,hi-low,146)
    old=-1
    for d in xx:
        z=cost(d);assert z>old;old=z
        assert abs(z-cost(-d))<1e-12
        assert (z>.5)==(d>mid);C['whole_difference_asymmetric_capped_thresholds']+=1
print(json.dumps(dict(counts=C,positive_green_kubo=values,scope="Finite thermodynamic null, not a pressure evaluation for the actual map."),indent=2,sort_keys=True))
