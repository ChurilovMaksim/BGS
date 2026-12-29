#!/usr/bin/env python3
if not __debug__: raise RuntimeError("Run without -O/-OO")
from fractions import Fraction as Q
import math,cmath,collections,itertools,json
import numpy as np
from sympy import Matrix
cnt=collections.Counter()
# Circular discrepancy exact left/right limits at atoms, and the weaker
# grid prefix bound alone already controls the sorted quantiles.
for N in (17,29,53,81,123):
  for mode in range(6):
    M=6*N+1; xs=sorted(((i*(M//N)+(i%5==1)*3*mode)//(1+mode%3)*(1+mode%3))%M for i in range(N))
    lp=[Q(sum(t<x for t in xs),N)-Q(x,M) for x in set(xs)]
    rp=[Q(sum(t<=x for t in xs),N)-Q(x,M) for x in set(xs)]
    D=max(lp+rp+[Q(0)])-min(lp+rp+[Q(0)])
    for i,x in enumerate(xs):
        assert abs(Q(i,N)-Q(x,M))<=D+Q(1,N)
        cnt['quantiles_including_ties']+=1
    for P in range(2,min(N,22)):
        r=N//P
        inds=[[b*N//P+a for b in range(P)] for a in range(r)]
        assert len(set(itertools.chain.from_iterable(inds)))==r*P
        assert all(abs(Q(xs[k],M)-(Q(b,P)+Q(a,N)))<=D+Q(2,N) for a,row in enumerate(inds) for b,k in enumerate(row))
        cnt['floor_interlace_arrays']+=1
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def power(z,h):
    ans=(Q(1),Q(0))
    for _ in range(h):ans=mul(ans,z)
    return ans
for P in (3,5,7,9):
    H=(P-1)//2
    for shift0 in (0,.013,.047):
        # Approximate tan(y/2) by a low-denominator rational, then make an
        # exact Gaussian rational point on the circle. NOT a float inverse.
        nodes=[]
        for b in range(P):
            x=b/P+shift0+(.002/P)*(1 if b%2 else -1)
            t=Q(math.tan(math.pi*x)).limit_denominator(350)
            z=((1-t*t)/(1+t*t),2*t/(1+t*t))
            assert z[0]*z[0]+z[1]*z[1]==1;nodes.append(z)
        powers=[[power(z,h) for z in nodes] for h in range(1,H+1)]
        rows=[[Q(1)]*P]
        for a in powers:rows.extend([[x[j] for x in a] for j in (0,1)])
        A=Matrix(rows);tar=Matrix([1]+[0]*(P-1));w=A.inv()*tar
        assert A*w==tar and all(0<abs(w[j]) and w[j]>0 and abs(P*w[j]-1)<Q(1,10) for j in range(P))
        cnt['exact_gaussian_rational_positive_cubatures']+=1
for H in (2,3,7,14,24):
  P=H+1
  for shift in (.0,.14,.29):
    y=np.arange(P)/P+shift; d=.007*np.cos(1.7*np.arange(P))/P;x=y+d
    u0=np.exp(2j*np.pi*y[:,None]*np.arange(P)[None,:])/np.sqrt(P)
    u=np.exp(2j*np.pi*x[:,None]*np.arange(P)[None,:])/np.sqrt(P)
    assert np.linalg.norm(u0.conj().T@u0-np.eye(P),ord=2)<1e-12
    assert np.linalg.norm(u-u0,ord=2)<=np.expm1(2*math.pi*H*max(abs(d)))+1e-12
    cnt['dimension_free_orbit_operator_bounds']+=1
print(json.dumps({"status":"PASS",**cnt},sort_keys=True))
