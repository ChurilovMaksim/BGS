#!/usr/bin/env python3
"""Exact inverse-support evolution and high-precision scalar crossover.
No physical spectral calculation is used.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial
from pathlib import Path
import runpy

rank = runpy.run_path(str(Path(__file__).with_name(
    'replay_native_transverse_critical_flags.py')))['rank']

def flag_order(A, tx, ty):
    d=len(ty)
    p=len(tx)
    F=[[int(i==j) for j in range(d)] for i in range(d)]+list(A)
    full=(1<<(d+p))-1
    w=list(ty)+[1-t for t in tx]
    defect=[rank([F[j] for j in range(d+p) if (S>>j)&1],d)-
            sum(w[j] for j in range(d+p) if (S>>j)&1)
            for S in range(full+1)]
    m=min(defect)
    lengths=[0]*(full+1)
    for S in range(full+1):
        best=0
        T=S
        while T:
            T=(T-1)&S
            best=max(best,lengths[T])
        lengths[S]=best+int(defect[S]==m)
    return sum(1-t for t in tx)+m,max(lengths)-1

def inverse(A):
    d=len(A)
    a=[list(map(Fraction,row))+[Fraction(i==j) for j in range(d)]
       for i,row in enumerate(A)]
    for j in range(d):
        i=next((k for k in range(j,d) if a[k][j]),None)
        if i is None:
            return None
        a[i],a[j]=a[j],a[i]
        v=a[j][j]
        a[j]=[x/v for x in a[j]]
        for k in range(d):
            if k!=j:
                v=a[k][j]
                a[k]=[x-v*y for x,y in zip(a[k],a[j])]
    return [r[d:] for r in a]

def support_ode(B, nmax):
    d=len(B)
    full=(1<<d)-1
    masks=[sum((1<<j) for j,v in enumerate(r) if v) for r in B]
    ds=[S.bit_count()-sum(M&S==M for M in masks) for S in range(full+1)]
    assert min(ds)==0
    a=[1]*(full+1)
    out=[1]
    for _ in range(nmax):
        a=[-ds[S]*a[S]+sum(a[S^(1<<j)] for j in range(d) if (S>>j)&1)
           for S in range(full+1)]
        out.append(a[full])
    best=0
    numer=Fraction()
    for order in permutations(range(d)):
        S=full
        zeros=1
        weight=Fraction(1)
        for i in order:
            S^=1<<i
            if ds[S]:
                weight/=ds[S]
            else:
                zeros+=1
        k=zeros-1
        if k>best:
            best,numer=k,Fraction()
        if k==best:
            numer+=weight
    return out,best,numer/factorial(best)

def main():
    H=Fraction(1,2)
    for t,w in [(Fraction(1,4),(1,0)),(H,(1,2)),(Fraction(3,4),(H,1))]:
        assert flag_order([[1,1],[1,1]],[t,t],[t,t])==w
    assert flag_order([[0,0],[0,0],[0,0]],[H]*3,[H]*2)==(0,0)
    assert flag_order([[1],[0],[1]],[H]*3,[H])==(H,0)
    for d in range(1,6):
        E=[[int(i==j) for j in range(d)] for i in range(d)]
        a,r,c=support_ode(E,d+3)
        assert r==d and c==1 and a==[factorial(n)*comb(d,n) if n<=d else 0
                                    for n in range(d+4)]
        T=[[1+i**j for j in range(d)] for i in range(d)] # support only
        a,r,c=support_ode(T,d+3)
        assert r==1 and c==d and a==[1,d]+[0]*(d+2)
    a,r,c=support_ode([[1,1],[0,1]],5)
    assert (a,r,c)==([1,2,1,0,0,0],2,Fraction(1,2))
    n=0
    for entries in product((0,1),repeat=9):
        A=[entries[3*i:3*i+3] for i in range(3)]
        B=inverse(A)
        if B is None:
            continue
        n+=1
        rho,r=flag_order(A,[H]*3,[H]*3)
        assert rho==Fraction(3,2) and support_ode(B,5)[1]==r
    print(f'PASS {n} invertible binary 3x3 matrices; exact inverse flags, '
          'rectangular rank transitions and support ODE guards.')
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--high-precision',action='store_true')
    if not parser.parse_args().high_precision:
        return
    import mpmath as mp
    mp.mp.dps=100
    for lam in (mp.mpf(".25"),mp.mpf(1),mp.mpf(2)):
        errs=[]
        for t in (mp.mpf(1)/25,mp.mpf(1)/100,mp.mpf(1)/500):
            K=mp.exp(lam/t)
            h=(1-t)/2
            I=mp.power(2,1-t)*mp.gamma(h)**2*mp.hyp2f1(h,h,mp.mpf(".5"),-K*K)
            errs.append(abs(K*I/(2*mp.pi*mp.exp(lam)*(1+lam))-1))
        assert errs[2]<errs[1]<errs[0] and errs[2]<mp.mpf(".02")
        print('lambda=',lam,'relative error at t=1/500:',mp.nstr(errs[2],14))
if __name__=='__main__':
    main()
