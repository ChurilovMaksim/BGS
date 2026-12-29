#!/usr/bin/env python3
"""Finite actual-shaped matrix cocycle and exponential taper constituent tests."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from fractions import Fraction as F
import math
import numpy as np
def ck(t,m):
    if not t:raise ArithmeticError(m)
def ham(rng,n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def cocycle():
    rng=np.random.default_rng(411652);cnt=0
    for n,p in ((3,7),(4,9),(5,11)):
        S=[ham(rng,n) for _ in range(p)];U=[ham(rng,n) for _ in range(p)];A=ham(rng,n)
        b=lambda l:(l[0]+3*l[1])%p
        def s(x,l):return S[(x+b(l))%p]@S[x].conj().T
        def u(x,l):return U[(x+b(l))%p]@U[x].conj().T
        def w(x,l):return s(x,l).conj().T@u(x,l)
        for l in product(range(-4,5),repeat=2):
            for k in ((0,0),(1,3),(-3,1)):
                x=(b(l)+2)%p;lpk=(l[0]+k[0],l[1]+k[1]);W=w(x,l);Sl=s(x,l);Al=Sl@W@A@Sl.conj().T
                exact=w(x,lpk)
                ck(np.linalg.norm(exact-Sl.conj().T@w((x+b(l))%p,k)@Sl@W)<1e-12,'true ordered stable/unstable same-leaf composition model')
                ck(abs(np.trace(A@exact)/n-np.trace(w((x+b(l))%p,k)@Al)/n)<1e-13,'shifted terminal exact contraction order');cnt+=1
                ck(abs(np.trace(Al)-np.trace(A@W))<1e-12,'zero emission equals center exact');cnt+=1
        # Incorrect same-fibre additive loop assumption must fail in this model.
        ck(np.linalg.norm(w(0,(2,1))@w(0,(1,0))-w(0,(3,1)))>.15,'do not replace base-shift composition by same-fibre independent pulses')
    return cnt
def taper():
    rng=np.random.default_rng(411653);ct=0
    for R in (3.,5.,12.):
        D=30;labs=np.array(list(product(range(-D,D+1),repeat=2)));rad=np.max(abs(labs),axis=1);w=np.exp(-rad/R);w/=sum(w)
        I={tuple(x):j for j,x in enumerate(labs)};Y=rng.uniform(size=len(labs));E=Y>.7
        for S in (1,2,4):
            off=list(product(range(-S,S+1),repeat=2));LHS=0;RHS=0;counts=np.zeros(len(Y));shift=np.array([0,0])
            for i,l in enumerate(labs):
                if not E[i]:continue
                for k in off:
                    t=I.get(tuple(l+np.array(k)))
                    if t is None:continue
                    ck(w[i]<=math.exp(S/R)*w[t]+1e-13,'sup norm exponential taper ratio');ct+=1
                    LHS+=w[i]*Y[t]**4;counts[t]+=1
            RHS=np.dot(w*Y**4,counts)
            ck(LHS<=math.exp(S/R)*RHS+1e-10,'weighted reverse count retains actual same weighted denominator')
        # Exact positive layer cake: truncated finite *radial* exponential law with last atom.
        vec=np.zeros_like(w);last=0.
        for r in range(D+1):
            t=math.exp(-r/R)-(math.exp(-(r+1)/R) if r<D else 0)
            vec[rad<=r]+=t
        vec/=sum(vec);ck(max(abs(vec-w))<3e-15,'positive mixture of exact square counts, no shift reweight normalization')
        for s in (1.,1.4,2.,3.7):
            M=lambda t:np.dot(w,Y**(2*t))
            ck(M(s+1)/M(s)<=M(math.ceil(s)+1)/M(math.ceil(s))+1e-13,'real adjacent ratio and ceiling');ct+=1
    # Relative Lp-root perturbation, rather than subtracting large absolute errors from tiny moments.
    for n in (41,1681,68921):
        eps=n**-4
        for r in (1,2,4,8):
            x=np.full(23,1/n);y=x.copy();y[0]+=eps
            norm=lambda z:np.mean(abs(z)**(2*r))**(1/(2*r))
            ck(abs(norm(x)-norm(y))<=eps+1e-16 and norm(x)>eps,'unitary denominator order1/N root guard');ct+=1
    return ct
if __name__=='__main__':print('PASS: exact local homoclinic-cocycle matrix guards',cocycle(),'; positive taper mixture/reverse counts/conditional relative-order tariffs',taper(),'; finite guards only, not a scalar-pin proof')
