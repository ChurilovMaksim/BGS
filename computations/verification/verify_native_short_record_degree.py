#!/usr/bin/env python3
"""Exact independent-cycle, cyclotomic degree and total-order checks plus noisy nullspace fixtures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
import numpy as np

PH=((1,0),(0,1),(-1,0),(0,-1));ZERO=(0,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]
def cj(a):return a[0],-a[1]
def sq(a):return a[0]**2+a[1]**2

def cycle(q,t,identity):
    one=PH[0]
    def apply(u,k):
        if identity:return u
        for _ in range(k):u=(mul(PH[1],u[1]),u[0])
        return u
    n=2; total=ZERO;squares=0;reps=0
    for eta in product(PH,repeat=q):
        # Removing each column's first-coordinate phase preserves the cycle exactly.
        cols=[(one,e) for e in eta];v=one
        for a,k in enumerate(t):
            x,y=cols[a];x1,y1=apply(cols[(a+1)%q],k)
            v=mul(v,add(mul(cj(x),x1),mul(cj(y),y1)))
        total=add(total,v);squares+=sq(v);reps+=1
    raw_trace=add(apply((one,ZERO),sum(t))[0],apply((ZERO,one),sum(t))[1]);assert total==mul((reps,0),raw_trace)
    if identity and q>=3:assert F(squares,reps*n*n)>=n**(q-2)
    return reps


def lower(spec,factors):
    # z=exp(2*pi i/16), minimal polynomial z^8+1. Eight labels and flat coordinate probes.
    coef=[0]*8;d=len(factors)
    for inds in product(range(8),repeat=d):
        counts={};exp=0
        for row,(u,v,t) in zip(inds,factors):
            counts[(row,u)]=counts.get((row,u),0)-1
            counts[(row,v)]=counts.get((row,v),0)+1
            exp+=spec[row]*t
        if not any(k%4 for k in counts.values()):
            exp%=16;coef[exp%8]+=1 if exp<8 else -1
    return tuple(coef)


def lower_test():
    a=[4*h+2*j for h in range(4) for j in range(2)];b=[4*h+j for h in range(4) for j in range(2)]
    rng=Random(2039); nc=nonzero=0
    for d in (1,2,3):
        for k in range(36):
            chans=[rng.randrange(4) for _ in range(d)]; chans.append(chans[0]);f=[]
            for i in range(d):
                f.append((chans[i],chans[i+1] if k%3 else rng.randrange(4),rng.choice((-1,0,1))))
            x=lower(a,f);assert x==lower(b,f);nonzero+=any(x);nc+=1
    assert nonzero>10 and lower(a,[(0,0,4)])!=lower(b,[(0,0,4)])
    p=41; coords=[F(i,2) for i in range(p)];gaps=[b-a for a,b in zip(coords,coords[1:]+[F(p)])]
    void=sum(max(0,g-1) for g in gaps)/p; assert void==F(20,41)
    w=16*(1-4*abs(F(61,41)-F(3,2)))**2;assert w/(p*p)==F(16*39**2,41**4)>0
    return nc,nonzero


def polycoef(B0,bs,D,n):
    h=len(B0);I=np.eye(h,dtype=complex);E=I-B0
    coeff=[I]+[np.zeros_like(I) for _ in range(D)]
    for b in bs:
        out=[]
        for k in range(D+1):
            v=coeff[k]@b
            if k:v+=out[-1]@E
            out.append(v)
        coeff=out
    return sum(np.trace(x) for x in coeff)/n


def noise(n,q,D,rng):
    h=n+4;t=[1+(j%3) for j in range(q)]
    U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    R,_=np.linalg.qr(rng.normal(size=(h,n))+1j*rng.normal(size=(h,n)));S=np.sqrt(np.linspace(.7,.9,n))[:,None]*R.conj().T
    b0=S.conj().T@S; bs=[S.conj().T@np.linalg.matrix_power(U,j)@S for j in t]
    exact=np.trace(np.linalg.matrix_power(U,sum(t)))/n;y=polycoef(b0,bs,D,n)
    rho=.31; s=2.; bound=s**(-D)*(1-s*rho)**(-q)
    assert np.linalg.matrix_rank(b0)==n<h and abs(y-exact)<=bound+1.e-12
    def pert(eps,herm=False):
        e=rng.normal(size=(h,h))+1j*rng.normal(size=(h,h))
        if herm:e=e+e.conj().T
        return eps*e/np.linalg.norm(e,2)
    vals=[]
    for eps in (1.e-9,1.e-6):
        yt=polycoef(b0+pert(eps,True),[b+pert(eps) for b in bs],D,n);vals.append(abs(yt-y))
        Q=D+2;assert abs(yt-y)<=60*(h/n)*q*Q**2*eps
    return vals


def main():
    total=sum(cycle(q,[1+(j%3) for j in range(q)],kind) for q in range(1,6) for kind in (True,False))
    nc,nz=lower_test();scalar=0
    for q in (1,2,4,8):
        for rho in (F(1,8),F(1,3)):
            for D in (3,7,17,29):
                keep=(1-rho)**q*sum(comb(j+q-1,j)*rho**j for j in range(D+1))
                assert 0<1-keep<=F(2)**(-D)*(1-2*rho)**(-q);scalar+=1
    nr=np.random.default_rng(2039);noise_results=[noise(n,q,D,nr) for n,q,D in ((3,2,35),(5,4,41),(8,7,53))]
    print('PASS %d exact cyclic independent fourth-phase assignments (variance adversary included).'%total)
    print('PASS %d exact cyclotomic low-degree expectations (%d nonzero), degree boundary separation, tower void and canonical weight.'%(nc,nz))
    print('PASS %d exact negative-binomial total-cut bounds; three rectangular noisy matrix pencils, max perturbations:'%scalar,np.max(noise_results,axis=0).tolist())


if __name__=='__main__':main()
