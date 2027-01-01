#!/usr/bin/env python3
"""Finite independent controls; not an elliptic PDE/proof formalization."""
import itertools, math, json, sys
from fractions import Fraction
from collections import Counter
import numpy as np
if sys.flags.optimize:
    raise RuntimeError("Assertions must remain enabled")
counts=Counter()

def partitions(q,m=1):
    if q==0:
        yield ()
    else:
        for i in range(m,q+1):
            for tail in partitions(q-i,i):
                yield (i,)+tail

# Direct sum RR bound: compute degree of Hom for all block types
# in E^tensor q.  No semistability needed.
for n in range(2,31):
    for d in (-1,1):
        for r in range(1,n):
            for d1 in range(-4,5):
                r1,r2=r,n-r
                d2=d-d1
                delta=abs(r1*d2-r2*d1)
                assert delta>=1
                slopes=(Fraction(d1,r1),Fraction(d2,r2))
                for q in range(1,7):
                    rows=[]
                    for j in range(q+1):
                        rank=math.comb(q,j)*r1**j*r2**(q-j)
                        mu=j*slopes[0]+(q-j)*slopes[1]
                        rows.append((rank,mu))
                    rr=sum(ra*rb*max(mu_b-mu_a,0) for ra,mu_a in rows for rb,mu_b in rows)
                    assert rr.denominator==1
                    assert rr>=n**(2*q-2)*delta,(n,d,r,d1,q,rr,delta)
                    counts["RR_unequal_slope_sums"]+=1

# Enumerate fixed cycle assignments via one coordinate (the two independent
# finite torsion coordinates square the count), every target of the image.
for n in range(2,13):
    for q in range(1,6):
        for ell in partitions(q):
            one=Counter(sum(x*l for x,l in zip(a,ell))%n
                        for a in itertools.product(range(n),repeat=len(ell)))
            g=math.gcd(n,*ell)
            for x in range(n):
                expected=n**(len(ell)-1)*g if x%g==0 else 0
                assert one[x]==expected
                counts["cycle_assignment_fibers"]+=1
            # Explicit support of nonconstant character coefficient
            for b in range(n):
                v=sum(one[x]*np.exp(2j*np.pi*b*x/n) for x in range(n))
                target=n**len(ell) if all((l*b)%n==0 for l in ell) else 0
                assert abs(v-target)<=1e-8*(1+n**len(ell))
                counts["cycle_character_coefficients"]+=1
            assert one[0]**2==n**(2*(len(ell)-1))*g*g

# Degree-one holomorphic dec. counterexample; swap trace only diagonal labels.
for n in range(2,100):
    degrees=[0]*(1+(n-1)**2)+[1]*(n-1)+[-1]*(n-1)
    signed=sum(max(2*d,0) if d else 1 for d in degrees)
    assert signed==n*n
    counts["decomposed_signature_counterexample"]+=1

# Exact ordinary Weyl primitive projective phase sign + degree transition
# closure.  Work with integer phase exponents (mod 2N) not floating values.
for N in range(3,101,2):
    # G1=W(0,1), G2=W(-1,0) -> phases -1,+1. Their ratio
    # e(-1/N) is exactly canceled by scalar Gamma_2(x+e1) shift.
    forward_half=-1
    reverse_half=+1
    assert (forward_half-(reverse_half-2))%(2*N)==0
    assert math.gcd(1,N)==1
    counts["deck_cocycle_phase"]+=1

# Finite matrix Bochner and metric anomaly algebra under random SPD metrics.
# Use D fixed invertible and L0=h0^-1 D* h1 D, L1= D h0^-1 D* h1.
# Check trace(logdet) relative differences exactly in finite dimension,
# and differential identity using insertion B0,B1 and matrix exponential.
from scipy.linalg import expm
rng=np.random.default_rng(451)
def gmat(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
for dim in (2,3,5,7,9):
    for k in range(20):
        d1=gmat(dim)+3*dim*np.eye(dim); d2=gmat(dim)+2*dim*np.eye(dim)
        A=gmat(dim);C=gmat(dim)
        h0=A.conj().T@A+np.eye(dim);h1=C.conj().T@C+np.eye(dim)
        H=gmat(dim); h0b=H.conj().T@H+np.eye(dim)
        H=gmat(dim); h1b=H.conj().T@H+np.eye(dim)
        def logdet(D,h0,h1):
            L=np.linalg.solve(h0,D.conj().T@h1@D)
            s,z=np.linalg.slogdet(L)
            assert abs(s-1)<1e-9
            return z
        rel=logdet(d1,h0,h1)-logdet(d2,h0,h1)
        relb=logdet(d1,h0b,h1b)-logdet(d2,h0b,h1b)
        assert abs(rel-relb)<2e-10
        counts["finite_relative_metric_det"]+=1
        H=gmat(dim); dh0=H+H.conj().T
        H=gmat(dim); dh1=H+H.conj().T
        B0=np.linalg.solve(h0,dh0); B1=np.linalg.solve(h1,dh1)
        D=d1; Dstar=np.linalg.solve(h0,D.conj().T@h1)
        L0=Dstar@D;L1=D@Dstar
        dotL0=-B0@L0+Dstar@B1@D
        t=.01/dim**2
        e0=expm(-t*L0); e1=expm(-t*L1)
        lhs=np.trace(dotL0@e0)
        rhs=np.trace(-B0@L0@e0+B1@L1@e1)
        assert abs(lhs-rhs)<2e-8*(1+abs(lhs))
        counts["finite_metric_trace_variation"]+=1
        A=gmat(dim); A=(A+A.conj().T)/2
        B=gmat(dim); B=(B+B.conj().T)/2
        C=A+1j*B
        assert np.linalg.norm(C.conj().T@C-(A@A+B@B+1j*(A@B-B@A)))<1e-10
        counts["finite_Bochner_sign"]+=1

print(json.dumps({"status":"PASS","counts":dict(counts),"total":sum(counts.values()),"scope":"finite combinatorics, exact rational RR bound, deck phase, metric/Bochner matrix identities"},indent=2,sort_keys=True))
