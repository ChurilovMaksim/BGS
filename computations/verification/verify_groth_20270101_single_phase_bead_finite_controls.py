#!/usr/bin/env python3
"""Finite controls only: cyclic Jacobi dual multiplier, analytic Cauchy-Vandermonde gauge,
rank-one root derivative positivity/column deficit, Huber flux and strict pair bound.
No native BGS proof, no formal infinite Palm theorem or probabilistic weak limit here."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

# Maintained artifact routing only: no source-tree side effect by default.
def _bgs_write_replay_artifact(payload):
    import argparse as _pa
    from pathlib import Path as _Path
    _p=_pa.ArgumentParser()
    _p.add_argument("--output", type=_Path)
    _args=_p.parse_args()
    if _args.output is not None:
        _args.output.parent.mkdir(parents=True, exist_ok=True)
        _args.output.write_text(payload)

import json, math, itertools
from pathlib import Path
import numpy as np
import scipy.optimize as so
import sympy as sp
rng=np.random.default_rng(20270101)

# 1. Pure exact algebra of all possible particle/complement selections.
counter=0
for N in (3,5,7,9):
    h=(N-1)//2; S=set(range(-h,h+1))
    for p in (1,2,3,4):
        Ebase=list(range(-h-p-2,-h))+list(range(h+1,h+p+3))
        for E0 in itertools.islice(itertools.combinations(Ebase,p),12):
            E=set(E0); full=S|E
            for B0 in itertools.islice(itertools.combinations(sorted(full),p),32):
                B=set(B0); A=full-B
                for gam in (1,sp.Rational(3,2),-2):
                    # exact Gaussian rational integer products, use expand_complex and cancel.
                    pe=sp.prod(x-sp.I*gam for x in E)
                    pb=sp.prod(x-sp.I*gam for x in B)
                    ps=sp.prod(x-sp.I*gam for x in S)
                    pa=sp.prod(x-sp.I*gam for x in A)
                    assert sp.expand(ps*pe-pb*pa)==0
                    counter+=1

# 2. Numerical Cauchy-Vandermonde gauge exact up to fixed scalar (ratio constant
# across arbitrary probe configurations with same N,p). q variables use turns.
gauge_max=0.0
gauge_cases=0
for N,p in ((3,2),(5,2),(3,4),(7,3)):
    c=math.pi/N; h=(N-1)//2
    for _ in range(16):
        x=np.sort(rng.uniform(0,N,N));z=np.exp(2j*c*x)
        zdet=np.linalg.det(np.column_stack([z**q for q in range(N)]))
        ratios=[]
        for k in range(3):
            u=rng.uniform(-.6,.6,p)+1j*rng.uniform(-.12,.12,p)
            v=rng.uniform(-.6,.6,p)+1j*(rng.choice((-1,1),p)*rng.uniform(.5,.8,p))
            U=np.exp(2j*c*u); V=np.exp(2j*c*v); X=np.r_[z,U]
            mat=np.column_stack([X**q for q in range(N)]+[1/(X-vv) for vv in V])
            L=np.linalg.det(mat)/zdet*np.prod(U**(-h))*np.prod(V**(h+1))
            Q=np.prod(np.sin(c*(x[:,None]-u[None,:])))/np.prod(np.sin(c*(x[:,None]-v[None,:])))
            J=c**p
            for i,j in itertools.combinations(range(p),2):J*=np.sin(c*(u[i]-u[j]))*np.sin(c*(v[i]-v[j]))
            J/=np.prod(np.sin(c*(u[:,None]-v[None,:])))
            ratios.append(L/(J*Q))
        if abs(ratios[0])>0:
            err=max(abs(y/ratios[0]-1) for y in ratios[1:]);gauge_max=max(gauge_max,err);gauge_cases+=1
assert gauge_max < 3e-4, gauge_max # near Cauchy determinant cancellation for smallest intervals

# 3. Finite rational line field roots, full column equality for h!=0 and
# exact positive deficit h=0. h=0 has no outer root and tests why only <=1.
root_cases=0; row_err=0.; col_err=0.; derivative_err=0.; deficit_positive=0

def roots(x,w,h):
    F=lambda y:np.sum(w/(y-x))-h
    eps=1e-9
    ys=[so.brentq(F,l+eps,r-eps,xtol=2e-13) for l,r in zip(x,x[1:])]
    if h>0: ys.append(so.brentq(F,x[-1]+eps,x[-1]+w.sum()/h+1,xtol=2e-13))
    if h<0: ys.insert(0,so.brentq(F,x[0]+w.sum()/h-1,x[0]-eps,xtol=2e-13))
    return np.array(ys)
for n in (3,5,9,13):
  for h in (-2.0,0.,.5,2.):
    for _ in range(25):
        x=np.r_[0.,np.cumsum(rng.uniform(.25,2.,n-1))];w=rng.uniform(.3,3.,n)
        y=roots(x,w,h);K=w[None,:]/(y[:,None]-x[None,:])**2;K/=K.sum(1)[:,None]
        row_err=max(row_err,np.max(abs(K.sum(1)-1)))
        target=np.ones(n) if h else 1-w/w.sum()
        ce=np.max(abs(K.sum(0)-target));col_err=max(col_err,ce)
        if not h: assert np.max(K.sum(0))<1;deficit_positive+=1
        v=rng.normal(size=n);e=2e-6
        d=(roots(x+e*v,w,h)-roots(x-e*v,w,h))/(2*e)
        derivative_err=max(derivative_err,np.max(abs(d-K@v)))
        root_cases+=1
assert row_err<1e-13 and col_err<2e-9 and derivative_err<2e-6

# 4. Exact Huber inequality including every incoming/outgoing term, arbitrary
# bistochastic positive matrices by random permutations, and strict pair deficit.
frac=sp.Rational
huber_cases=0
for n in (5,7,9):
  for _ in range(80):
    pmat=np.zeros((n,n),dtype=np.int64)
    for k in range(18):pmat[np.arange(n),rng.permutation(n)]+=1
    pmat+=np.eye(n,dtype=np.int64)
    K=[[frac(int(v),19) for v in row] for row in pmat]
    d=list(map(int,rng.integers(-15,16,n)));a=int(rng.integers(-8,9));M=int(rng.integers(1,11))
    hub=lambda x:x*x if abs(x)<=M else 2*M*abs(x)-M*M
    dp=[sum(k*v for k,v in zip(row,d)) for row in K]
    D=[sum(k*hub(v-a) for k,v in zip(row,d))-hub(y-a) for row,y in zip(K,dp)]
    assert all(v>=0 for v in D)
    I=list(range(n//2+1));out=[i for i in range(n) if i not in I]
    flux=sum(K[i][j]*hub(d[j]-a) for i in I for j in out)
    assert sum(D[i] for i in I) <= sum(hub(d[i]-a)-hub(dp[i]-a) for i in I)+flux
    for i in I[:-1]:
        if abs(d[i]-a)<=M and abs(d[i+1]-a)<=M and K[i][i]>0 and K[i][i+1]>0:
            v=K[i][i]*K[i][i+1]/(K[i][i]+K[i][i+1])*(d[i]-d[i+1])**2
            assert D[i]>=v
    huber_cases+=1

# 5. Adverse control: row stochasticity alone does not bound outgoing flux with
# column loss; and raw consecutive-gap stochastic monotonicity fails.
A=np.array([[1.,0.],[1.,0.]])
assert np.max(A.sum(0))>1
x=np.array([0.,2.4042086,4.74039826,7.12515926,7.40495355,7.49139095,8.94405146]);w=np.array([1.46744268,.38723336,.95084571,.07737189,13.98791755,10.3126965,1.21907466])
# fixed h reproducing one counterexample with some h; search small deterministic list.
negative_gap=0.
for h in (-3,-2,-1,.1,.5,1,2,3,5):
    y=roots(x,w,h);P=w[None,:]/(y[:,None]-x[None,:])**2;P/=P.sum(1)[:,None]
    c=np.cumsum(P,axis=1);negative_gap=min(negative_gap,np.min(c[:-1]-c[1:]))
assert negative_gap<-.001
res={'scope':'Finite algebra and adverse controls only', 'jacobi_exact_product_cases':counter,'cauchy_gauge_cases':gauge_cases,'cauchy_gauge_max_relative_error':gauge_max,'root_derivative_cases':root_cases,'row_max':float(row_err),'column_max':float(col_err),'root_fd_max':float(derivative_err),'h_zero_strict_column_deficit_cases':deficit_positive,'huber_exact_rational_cases':huber_cases,'negative_gap_cdf_difference':float(negative_gap)}
print(json.dumps(res,indent=2,sort_keys=True));_bgs_write_replay_artifact(json.dumps(res,indent=2,sort_keys=True)+'\n')
