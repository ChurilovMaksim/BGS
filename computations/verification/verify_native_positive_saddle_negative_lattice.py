#!/usr/bin/env python3
"""Exact reduced geometric law plus finite ordinary Laguerre sign checks at
100 digits. These are scalar parameter examples, not samples of W6 traces."""
import sys
if sys.flags.optimize or not __debug__:raise RuntimeError('optimized Python refused')
from math import comb
from fractions import Fraction as F
import mpmath as mp
import json
mp.mp.dps=100
def ck(q,m):
    if not q:raise ArithmeticError(m)
def geo():
    ct=0;tails=0
    for theta in [F(i,17)for i in range(1,17)]:
        for gamma in [F(k,13)for k in range(14)]:
            K=theta/(1-theta)**2-gamma*theta/(1-theta)
            ck(K>0 and K>=theta**2/(1-theta)**2,'uniform tie-safe normalizer')
            for n in (0,1,7,30,51):
                tail=theta**(n+1)*((n+1-gamma)/(1-theta)+theta/(1-theta)**2)
                ck(sum((j-gamma)*theta**j for j in range(1,n+1))+tail==K,'exact tail');tails+=1
            ct+=1
    return dict(exact_moving_lattice_laws=ct,exact_geometric_tails=tails)
def scalar():
    a=mp.airyaizero(1);ap=mp.airyai(a,1);out=[];clt=neg=0
    for r,xi in [(640,'2.8'),(1200,'3.2'),(1800,'3.5'),(2100,'3.75'),(800,'4.2'),(1500,'6')]:
        xi=mp.mpf(xi);x=xi*r;d=mp.root(16/x,3);v=[mp.mpf(1),x-1]
        for k in range(1,r):v.append(((x-2*k-1)*v[-1]-k*v[-2])/(k+1))
        C=[mp.mpf(comb(r,n))*V for n,V in enumerate(v)];pos=sum(max(c,0)for c in C);N=sum(max(-c,0)for c in C)
        # Exact polynomial identity divided by the much larger positive variation here.
        ck(abs((pos-N)/pos-x**r/(mp.factorial(r)*pos))<mp.mpf('1e-80'),'complete signed sum')
        mu=r*(1-1/xi);var=(xi-2)/xi**2
        mx=0
        for n in range(r+1):
            s=(n-mu)/mp.sqrt(r)
            if abs(s)<mp.mpf('1.5'):
                p=mp.sqrt(r)*max(C[n],0)/pos
                tar=mp.exp(-s*s/(2*var))/mp.sqrt(2*mp.pi*var)
                mx=max(mx,abs(p-tar));clt+=1
        ck(mx<mp.mpf('.15'),'positive local profile at finite clock')
        item=dict(r=r,xi=float(xi),max_positive_density_error=float(mx))
        if xi<4:
            Q=x/4-mp.mpf('.5')-a/d+a*a*d/30+(3*a**3/2800-mp.mpf(11)/2240)*d**3
            n0=int(mp.floor(Q));gamma=Q-n0;theta=(4-xi)/xi
            Z=theta/(1-theta)**2-gamma*theta/(1-theta)
            lead=mp.mpf('.5')*ap*mp.exp(x/2)*d**2*comb(r,n0)*Z
            tv=sum(abs(max(-C[n],0)/N-(max(n-n0-gamma,0)*theta**(n-n0)/Z if n>=n0 else 0))for n in range(r+1))/2
            # At xi=2.8 the finite r=640 extremal layer is not yet asymptotic;
            # quantify, not pretend a finite sharp error theorem.
            ck(tv<mp.mpf('.22') and mp.mpf('.45')<N/lead<mp.mpf('1.6'),'finite rare shape and actual mass')
            item.update(negative_lattice_tv=float(tv),true_over_predicted_negative_mass=float(N/lead),first_negative=int(next(i for i,s in enumerate(C)if s<0)));neg+=1
        else:ck(N==0,'no negative beyond true cone')
        out.append(item)
    return dict(positive_local_probability_cells=clt,negative_moving_lattice_cases=neg,finite_profiles=out)
print(json.dumps(dict(scope='exact geometric laws; synthetic scalar trace parameters, 100 decimal digits; not evaluation of physical trace',**geo(),**scalar()),indent=2,sort_keys=True))
