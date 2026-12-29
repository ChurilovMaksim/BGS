#!/usr/bin/env python3
"""Exact scalar algebra plus independent high-precision finite-degree checks.
No numerical sampling of the unknown physical trace or proof by experiments."""
import sys
if sys.flags.optimize or not __debug__:raise RuntimeError('optimized Python refused')
from fractions import Fraction as F
from math import comb
import json
import mpmath as mp
mp.mp.dps=75
def ck(x,s):
    if not x:raise ArithmeticError(s)
def Lag(n,x):
    l=[1+0*x,1-x]
    for k in range(1,n):l.append(((2*k+1-x)*l[-1]-k*l[-2])/(k+1))
    return l
def unit(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def geom():
    c=tail=poly=0
    for s in map(F,(F(1,8),F(4,5),F(21,22),F(67,68))):
        for u,w in [unit(F(j,5))for j in range(-48,49)]+[(F(-1),F(0))]:
            for x in (0,1,77):
                D=1-2*s*u+s*s
                real=(s*u-s*s)/D;ck(1-2*(1-s*u)/D==-(1-s*s)/D,'analytic conjugate Poisson algebra')
                ck(-2*real==1-(1-s*s)/D,'generating |G|² exponent')
                if u<F(-9,10):ck((1-s*s)/D<=F(20,19)*(1-s)/(1+s),'left angle fixed arc')
                c+=1
        z=s*s
        for n in (0,1,8,47,105):
            a=n+2
            def T(a):return F(a*a,1-z)+2*a*z/(1-z)**2+z*(1+z)/(1-z)**3
            ck(T(a)==a*a+z*T(a+1),'exact geometric polynomial tail')
            partial=sum((a+j)**2*z**j for j in range(100))
            ck(partial<T(a),'strict tail bound');tail+=1
    for x in map(F,(1,F(1,8),9,22,121)):
        p=Lag(64,x)
        for n in range(65):
            ck(sum(v*v for v in p[:n+1])>0,'positive Parseval lower');poly+=1
    return dict(circle_and_left_arc=c,exact_quadratic_geometric_tails=tail,positive_kernels=poly)
def frozen():
    cases=0;worst=mp.mpf(0);minosc=mp.inf
    for q in (25,70,160,320):
        for z in ('4.3','5.1','6','8','12','40','300'):
            z=mp.mpf(z);x=z*q;rho=2/(z-2+mp.sqrt(z*(z-4)));p=Lag(q,x);v=(-1)**q*p[q]
            lead=mp.exp(q*(1+rho-mp.log(rho)))/((1+rho)*mp.sqrt(2*mp.pi*q*(1-rho)/(1+rho)))
            ck(v>0,'true frozen polynomial sign')
            err=abs(lead/v-1);ck(err<mp.mpf('.12'),'finite frozen saddle')
            worst=max(worst,err);cases+=1
        for z in map(mp.mpf,('0','0.01','0.1','0.5','1','2','3','3.5','3.9')):
            x=q*z;l=Lag(q+1,x);m=max(abs(l[q]),abs(l[q+1]))*mp.exp(-x/2)
            minosc=min(minosc,m);ck(m>1/(100*q*q),'weighted floor finite');cases+=1
    return dict(frozen_or_oscillatory_cases=cases,worst_saddle_relative_error=float(worst),smallest_weighted_adjacent_observation=float(minosc))
def h(t):return -(t*mp.log(t) if t else 0)-((1-t)*mp.log(1-t) if t!=1 else 0)
def b(xi,t):
    if not t:return 0
    if 4*t>=xi:return xi/2
    z=xi/t;rho=2/(z-2+mp.sqrt(z*(z-4)))
    return t*(1+rho-mp.log(rho))
def phase():
    out=[];states=0
    for xi in map(mp.mpf,('.3','1','1.8','2','2.3','3.2','3.85','4','4.5','7')):
        r=420;x=xi*r;l=Lag(r,x);v=[mp.mpf(comb(r,n))*(-1)**n*l[n] for n in range(r+1)]
        wt=[sum(max(val,0) for val in v),sum(max(-val,0) for val in v)]
        gr=1+mp.log(xi) if xi>=2 else mp.log(2)+xi/2
        tr=1-1/xi if xi>2 else mp.mpf('.5')
        ck(abs(h(tr)+b(xi,tr)-gr)<mp.mpf('1e-60'),'positive variational maximum')
        for q in range(r+1):
            t=mp.mpf(q)/r;ck(h(t)+b(xi,t)<=gr+mp.mpf('1e-60'),'global phase upper')
            if 4*q<=x:ck(v[q]>0,'frozen true sign')
            states+=1
        ck(abs(mp.log(wt[0])/r-gr)<mp.mpf('.045'),'finite positive exponent')
        if xi<4:
            tn=max(mp.mpf('.5'),xi/4)
            gn=h(tn)+xi/2;ck(wt[1]>0,'nonempty negative')
            ck(abs(mp.log(wt[1])/r-gn)<mp.mpf('.13'),'finite negative exponent')
            if xi>2:ck(gn<gr,'strict separate rates')
        else:ck(wt[1]==0,'frozen finite counterexample at critical/above')
        out.append([str(xi),float(mp.log(wt[0])/r),None if not wt[1] else float(mp.log(wt[1])/r)])
    return dict(phase_cells=states,finite_sign_rates_r420=out,xi4_absent_negative=1)
print(json.dumps(dict(scope='finite exact rational identities and 75-digit scalar experiments; not actual trace evaluations or proof of limits',**geom(),**frozen(),**phase()),indent=2,sort_keys=True))
