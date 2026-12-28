#!/usr/bin/env python3
"""Independent exact cyclotomic-integer edge signatures, determinant
quotient and physical three-date chronology. Not a density proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
import json
import numpy as np
from sympy import Poly, cyclotomic_poly, symbols


def exact_fibers(n):
    x=symbols('x')
    phi=Poly(cyclotomic_poly(n,x),x)
    coeff=list(reversed([int(c) for c in phi.all_coeffs()]))
    d=len(coeff)-1
    assert coeff[-1]==1
    # Residue vectors for all monomials, in the integer cyclotomic ring.
    powers=[];v=[1]+[0]*(d-1)
    for i in range(n):
        powers.append(tuple(v))
        leading=v[-1]
        v=[0]+v[:-1]
        if leading:
            v=[a-leading*b for a,b in zip(v,coeff[:-1])]
    assert tuple(v)==powers[0]
    # Build true g(z)^2 by polynomial convolution, before calculating
    # the centered second difference; no use of claimed mod-2 formula.
    g={0:2,7:-1,-7:-1}
    g2=Counter()
    for a,c in g.items():
        for b,e in g.items():g2[a+b]+=c*e
    V=pow(2,-1,n)
    triples=[];triples2=[]
    for j in range(n):
        vars=[]
        for k in (0,1,-1):
            ans=[0]*d
            for b,c in g2.items():
                m=b+k
                for dr,sgn in [(0,2),(-1,-1),(1,-1)]:
                    a=powers[(m*(j+V+dr))%n]
                    ans=[u+c*sgn*t for u,t in zip(ans,a)]
            vars.extend(ans)
        triples.append(tuple(vars))
        triples2.append(tuple(x%2 for x in vars))
    assert max(Counter(triples).values())<=2
    assert max(Counter(triples2).values())<=2
    assert len({k for k in range(n) if 7*(k+V)%n==0})==7
    return max(Counter(triples).values()),max(Counter(triples2).values())


def quotient(h):
    def act(p,x): return (x+4*p)%7
    # source block j moved to j−4p; second factor's permutation
    # determines the first factor's source determinant coordinate.
    def mul(a,b):
        p,u=a;q,v=b
        return (p+q)%7,tuple((u[(j-4*q)%7]+v[j])%7 for j in range(7))
    n=7*h;c0=-pow(2,-1,n)
    # Construct raw source-block determinants directly from Weyl entries.
    # D'=T_N(4h,3h), phase 3h[x+v*4h] at output row x.
    idx=tuple(tuple((c0+j*h+t)%n for t in range(1,h+1)) for j in range(7))
    v=pow(2,-1,n)
    d_tuple=tuple(sum(3*((x-4*h+v*4*h)%n) for x in xs)%7 for xs in idx)
    e_tuple=tuple(sum(xs)%7 for xs in idx)
    id=(0,(0,)*7);d=(1,d_tuple);e=(0,e_tuple)
    def powr(x,k):
        q=id
        for _ in range(k):q=mul(q,x)
        return q
    assert powr(d,7)==id and powr(e,7)==id
    c=mul(mul(mul(d,e),powr(d,6)),powr(e,6))
    assert c==(0,(4*h*h%7,)*7)
    assert mul(d,c)==mul(c,d) and mul(e,c)==mul(c,e)
    G={id};waiting=[id]
    while waiting:
        a=waiting.pop()
        for b in [d,e]:
            x=mul(a,b)
            if x not in G: G.add(x);waiting.append(x)
    assert len(G)==(7 if h%7==0 else 343)
    assert all(powr(g,7)==id for g in G)
    return len(G)


def native(n,s):
    j=np.arange(n);x=j/n
    def r(q): return (1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))
    A=np.diag(np.cos(14*np.pi*x)+r(x)/10+r(x)*np.sin(2*np.pi*x)/100-.1).astype(complex)
    A[j,(j+1)%n]+=r(x+.5+.5/n)*(-3-4j)/1000
    A[j,(j-1)%n]+=r(x+.5-.5/n)*(-3+4j)/1000
    M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*j[:,None]**2-2*j[:,None]*j+3*j**2))%n)/n)/np.sqrt(n)
    e,W=np.linalg.eigh(A)
    K=(W*np.exp(1j*s*e))@W.conj().T
    return A,M,K,np.exp(2j*np.pi*x)


def chrono():
    rng=np.random.default_rng(132037)
    errs=[];cases=0
    for n in (21,35,49):
        h=n//7
        A,M,K,Z=native(n,.38)
        cut=-pow(2,-1,n)
        labels=((np.arange(n)-cut-1)%n)//h
        for b0,b1 in [(-3,4),(2,0),(7,-11)]:
            P0=M*Z[None,:]**b0;P1=M*Z[None,:]**b1
            T0=K@P0;T1=K@P1
            D=np.diag(Z**h)
            obs2=(T1@T0).conj().T@D@(T1@T0)
            obs1=T0.conj().T@D@T0
            conjugated=[K@P0@V@P0.conj().T@K.conj().T for V in [D,obs1,obs2]]
            supp_next=(labels[:,None]==(labels[None,:]-4)%7)
            cross=(labels[:,None]!=labels[None,:])
            E1=P1@conjugated[1]@P1.conj().T;E2=P1@conjugated[2]@P1.conj().T
            assert np.max(np.abs(E1[~supp_next]))<1e-12
            assert np.max(np.abs(E2[cross]))<1e-12
            # Verify actual pair's normalizer supports in frame P0.
            D0=P0@D@P0.conj().T;D1=P0@obs1@P0.conj().T
            assert np.max(np.abs(D0[~supp_next]))<1e-12 and np.max(np.abs(D1[cross]))<1e-12
            # A second block Cartan conjugated through the true physical
            # P1 is available regardless of b0 and b1.
            u,v=np.where(labels==0)[0][:2];Q=np.zeros((n,n));Q[u,v]=1
            R=P1.conj().T@Q@P1
            errs.append(float(np.max(abs(abs(R)-1/n))))
            assert errs[-1]<1.e-13
            d=np.zeros(n,dtype='int64')
            for j in range(7):
                I=np.where(labels==j)[0]
                d[I[:-1]]=rng.integers(-10**10,10**10,len(I)-1)
                d[I[-1]]=-d[I[:-1]].sum()
            dif=(d[:,None]-d[None,:])[~np.eye(n,dtype=bool)]
            assert 0 not in dif and len(set(dif))==n*(n-1)
            cases+=1
    # N=7: every chronological operator remains a raw Weyl, including
    # after offsets chosen adaptively here by a deterministic RNG.
    n=7;A,M,K,Z=native(n,.71)
    assert np.max(abs(A-.9*np.eye(n)))<2.e-15
    C=np.eye(n,dtype=complex);D=np.diag(Z)
    idx=np.arange(n)
    for b in rng.integers(-27,28,20):
        C=(K@M*Z[None,:]**int(b))@C
        B=C.conj().T@D@C
        matches=0
        for a in range(n):
            for d in range(n):
                W=np.zeros((n,n),complex)
                W[idx,(idx+a)%n]=np.exp(2j*np.pi*(d*(idx+pow(2,-1,n)*a)%n)/n)
                c=np.trace(W.conj().T@B)/n
                if abs(c)>.9:
                    matches+=1
                    assert np.max(abs(B-c*W))<1.e-12 and abs(c**n-1)<1.e-11
        assert matches==1
    return cases,max(errs)


if __name__=='__main__':
    fibers=[exact_fibers(7*h) for h in range(3,34,2)]
    dims=[3,5,7,9,11,13,21]
    q=[quotient(h) for h in dims]
    c,e=chrono()
    print(json.dumps({'exact_dimensions':len(fibers),'max_fiber_char0':max(a[0] for a in fibers),
                      'max_fiber_char2':max(a[1] for a in fibers),
                      'quotient_sizes':dict(zip(dims,q)),'dense_chronologies':c,
                      'flat_mixing_error':e,'dimension7_raw_Weyl_steps':20},sort_keys=True))
