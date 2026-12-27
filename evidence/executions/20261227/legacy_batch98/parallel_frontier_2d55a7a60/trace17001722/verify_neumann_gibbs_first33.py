#!/usr/bin/env python3
"""Finite guards and a numerical Andreief control for the finite-panel Gibbs witness.
The optional toy determinant is a *synthetic* full circular conditional
density, not a direct simulation of the 33 huge literal native dimensions."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import argparse, math

def guards():
    p=41; D=Q(41,5); eps=Q(1,1600); q=Q(903,1000)
    assert Q(975,10**13)*Q(1325,1000)*612**2/(4*Q(9,10)**2)<Q(15,10**6)
    assert (41**31)**3*Q(1,10**160)<Q(975,10**13)
    for j in range(1,30):
        N,T=p**j,5*p**(j-1); assert D==Q(N,T)
        assert Q(1,10**160)*N**3 < Q(975,10**13)
        assert (Q(1151,1000)*N*Q(1,10**80))**3*T/(3*eps)<Q(1,1000)
    assert eps*D < (40-Q(1999,50))/2
    assert 5-Q(1999,50)/D < Q(1,8) and Q(5,4)*Q(3,10**5)<Q(1,128)
    assert 5-Q(40)/D < Q(1,8)
    for c in (Q(1345,10**12),Q(353,10**9),Q(965,10**7)): assert D*c<Q(1,4)
    assert Q(233,1000)+Q(1614,10**5)<Q(1,4)
    for count in (4,5):
        for bad in range(count+1):
            assert q**(8*(count-bad))<=q**(8*count)+Q(bad,count)*(1-q**(8*count))
        for miss in range(101):
            assert q**max(0,8*count-miss)<=q**(8*count)+Q(miss,8*count)
    lower=Q(899,1000)-Q(1,1000)-q**32/8-7*q**40/8-Q(1,128)
    assert lower>Q(8706,10000)>Q(7344,10000)
    assert (2+40*Q(22,7))/20<7
    return lower

def conditional_control():
    import numpy as np
    # Conditional full-period beta=2 reference with all exterior pins at
    # the same position in the 1-unit complement. For each tested count
    # the true interactions are retained, via the Andreief moment ratio.
    N=41; q0=.9002+.0978*math.exp(-10)
    Z,W=np.polynomial.legendre.leggauss(12)
    out={}
    for K in (5,25):
        YY=[];WW=[]
        starts=np.arange(-20*K,20*K,dtype=float)
        for a,b in zip([0,.049,.05,.95,.951],[.049,.05,.95,.951,1.]):
            u=(a+b)/2+(b-a)*Z/2
            YY.append(((starts[:,None]+u[None,:])/K).reshape(-1))
            WW.append(np.tile(W*(b-a)/(2*K),len(starts)))
        y=np.concatenate(YY); wt=np.concatenate(WW)
        v=np.abs((K*y+.5)%1-.5)
        f=np.exp(-10*np.clip((.05-v)/.001,0,1))
        for n in (1,2,4):
            h=np.sin(np.pi*(y-20.25)/N)**(2*(N-n))
            X=np.exp(2j*np.pi*y[:,None]*np.arange(n)[None,:]/N)
            G=X.conj().T@((wt*h)[:,None]*X)
            B=X.conj().T@((wt*h*f)[:,None]*X)
            pred=float(np.exp(np.linalg.slogdet(B)[1]-np.linalg.slogdet(G)[1]))
            out[(n,K)]=pred-q0**n
    assert max(map(abs,out.values()))<1e-7, out
    return out

if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--numerical",action="store_true");opt=a.parse_args()
    l=guards();print("Exact arithmetical/fiber/cage guards: PASS; uniform lower ≈",float(l))
    if opt.numerical: print("Synthetic conditioned Andreief corrections vs q^n:",conditional_control())

