#!/usr/bin/env python3
"""Actual fixed N eigenlabel factorial sums versus independent mixed coordinate masks.
Runs also a zero-kick exact bin control and a purposefully strong-kick scope control."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product, permutations
from functools import lru_cache
from math import factorial
from fractions import Fraction as F
import mpmath as mp
import json

def canonical(p):
    z=[];u=0
    for m in p:z+=list(range(u+1,u+m))+[u];u+=m
    return tuple(z)
def inverse(s):
    z=[0]*len(s)
    for i,j in enumerate(s):z[j]=i
    return z
def parts(n):
    if n==0:yield ();return
    for p in parts(n-1):
        for j in range(len(p)):yield p[:j]+(p[j]+(n-1,),)+p[j+1:]
        yield p+((n-1,),)
def run(n,mode,tauS):
    mp.mp.dps=165;tau=mp.mpf(tauS);iv=pow(8,-1,n);rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    M=mp.matrix([[mp.expjpi(mp.mpf(2)*((-iv*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n) for y in range(n)] for x in range(n)])
    A=mp.zeros(n)
    for x in range(n):
        xx=mp.mpf(x)/n;A[x,x]=mp.cospi(14*xx)+rr(xx)/10+rr(xx)*mp.sinpi(2*xx)/100-mp.mpf('.1')
        u=mp.mpc(-3,-4)/1000*rr(xx+(mp.mpf(1)/n+1)/2);A[x,(x+1)%n]+=u;A[(x+1)%n,x]+=mp.conj(u)
    U=mp.expm(1j*tau*n*A)*M;vals=mp.eig(U,left=False,right=False)
    D=mp.fsum(mp.fprod((vals[j]**x if x>=0 else mp.conj(vals[j])**(-x)) for j,x in zip(ind,mode))
              for ind in permutations(range(n),len(mode)))
    k=len(mode); maxerr=[mp.mpf(0)];checked=[];discord=[]
    @lru_cache(None)
    def t(w):
        V=U**w;return mp.fsum(V[i,i] for i in range(n))
    @lru_cache(None)
    def productcheck(P,Q):
        m=sum(P)
        if not m:return mp.mpc(1),mp.mpc(1)
        ap=canonical(P);am=canonical(Q);ip=inverse(ap);im=inverse(am);R=[i for i in range(m) if ap[i]==am[i]]
        words=list(product(range(n),repeat=m))
        plus=[mp.fprod(U[x[ap[i]],x[i]] for i in range(m)) for x in words]
        neg=[mp.conj(mp.fprod(U[x[am[i]],x[i]] for i in range(m))) for x in words]
        pforce=[tuple((-6*x[i]+x[ap[i]]+x[ip[i]])%n for i in R) for x in words]
        mforce=[tuple((-6*x[i]+x[am[i]]+x[im[i]])%n for i in R) for x in words]
        full=mp.fsum(plus)*mp.fsum(neg)
        # delta*n < 1 on all these tiny dimensions: every retained regular force is zero.
        clean=mp.fsum(x*y for i,x in enumerate(plus) for j,y in enumerate(neg) if pforce[i]==mforce[j])
        analytic=mp.fprod(t(z) for z in P)*mp.conj(mp.fprod(t(z) for z in Q))
        maxerr[0]=max(maxerr[0],abs(full-analytic))
        checked.append(len(words)**2);discord.append(m-len(R))
        return full,clean
    full=clean=mp.mpc(0);nn=0;sm=0
    for p in parts(k):
        coeff=1
        for g in p:coeff*=(-1)**(len(g)-1)*factorial(len(g)-1)
        sm+=abs(coeff);nn+=1
        v=[sum(mode[j] for j in g) for g in p];P=tuple(sorted(x for x in v if x>0));Q=tuple(sorted(-x for x in v if x<0));Z=sum(x==0 for x in v)
        f,h=productcheck(P,Q);full+=coeff*n**Z*f;clean+=coeff*n**Z*h
    d=abs(full-clean);err=max(abs(D-full),maxerr[0])
    assert sm==factorial(k) and err<mp.mpf('1e-135')
    if not tau:assert d<mp.mpf('1e-135')
    return dict(N=n,frequencies=mode,tau=tauS,partitions=nn,mobius_absolute_weight=sm,eigenlabel_injections=sum(1 for _ in permutations(range(n),k)),
                distinct_rooted_coordinate_pairs_checked=sum(checked),max_outgoing_seams=max(discord),
                independent_eigenvalue_and_trace_residual=mp.nstr(err,5),full_minus_all_clean_absolute=mp.nstr(d,17) if d>mp.mpf('1e-145') else '<1e-145',
                full_real=mp.nstr(mp.re(full),15),full_imag=mp.nstr(mp.im(full),15))
if __name__=='__main__':
    rows=[run(n,p,t) for n,p,t in [(3,(1,1,-2),'0'),(5,(1,2,-1,-2),'0'),(3,(1,1,-2),'1e-80'),
       (3,(1,1,1,-3),'1e-80'),(5,(1,2,-1,-2),'1e-80'),(5,(0,1,1,-2),'1e-80'),(5,(1,2,-1,-2),'0.037')]]
    print(json.dumps(dict(scope='exact cutoff geometry at tiny N; literal model at 165 digits plus zero and strong-kick scope controls; not a Heisenberg-limit simulation',rows=rows),indent=2))
