#!/usr/bin/env python3
"""Finite independent checks for Schur condensation and complete prefix transport.
The true level-one multiplier, very-large-dimension return and asymptotic limits
are not numerical claims of this verifier.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import exp, log, sqrt
from cmath import exp as cexp
from random import Random
import sys,json

@lru_cache(None)
def partitions(n, top=None):
    if n==0: return ((),)
    if top is None: top=n
    return tuple((j,)+r for j in range(min(n,top),0,-1) for r in partitions(n-j,j))


def det(M):
    M=[list(r) for r in M];n=len(M); sign=1; out=F(1)
    for i in range(n):
        pivot=next((k for k in range(i,n) if M[k][i]),None)
        if pivot is None: return F(0)
        if pivot!=i: M[i],M[pivot]=M[pivot],M[i]; sign=-sign
        a=M[i][i];out*=a
        for k in range(i+1,n):
            v=M[k][i]/a
            if v:
                for j in range(i+1,n): M[k][j]-=v*M[i][j]
                M[k][i]=0
    return sign*out


def complete(p,maxn):
    h=[F(1)]
    for n in range(1,maxn+1):
        h.append(sum(p[k]*h[n-k] for k in range(1,n+1))/n)
    return h


def schur(l,h):
    if not l:return F(1)
    return det([[h[l[i]-i+j] if l[i]-i+j>=0 else F(0) for j in range(len(l))] for i in range(len(l))])


def interlace(l,mu):
    return all((l[i] if i<len(l) else 0)>=(mu[i] if i<len(mu) else 0)>=(l[i+1] if i+1<len(l) else 0) for i in range(max(len(l),len(mu))))


def identities():
    count_cauchy=count_pieri=count_branch=0; M=10
    for L,B,C,sgn in ((F(6,5),F(1,3),F(1,5),1),(F(11,10),F(-1,3),F(2,5),1),(F(101,100),F(1,4),F(-1,2),-1),(F(6,5),F(-1,2),F(3,8),-1)):
        b=[F(0)]+[B**j+sgn*C**j for j in range(1,M+1)]
        q=[F(0)]+[L**j+b[j] for j in range(1,M+1)]
        hb=complete(b,M);hq=complete(q,M)
        sb={p:schur(p,hb) for j in range(M+1) for p in partitions(j)}
        sq={p:schur(p,hq) for j in range(M+1) for p in partitions(j)}
        for p,a in sq.items():
            n=sum(p)
            via=sum(L**(n-sum(mu))*sb[mu] for j in range(n+1) for mu in partitions(j) if interlace(p,mu))
            assert a==via
            if p:
                h=p[0];nu=p[1:]
                rhs=sum(L**(-(sum(mu)-sum(nu)))*sb[mu] for j in range(sum(nu),n+1) for mu in partitions(j) if interlace(mu,nu) and (not mu or mu[0]<=h))
                assert a/L**h==rhs
            count_branch+=1
        for nu in sb:
            for k in range(M-sum(nu)+1):
                value=sum(sb[mu] for mu in partitions(sum(nu)+k) if interlace(mu,nu))
                assert value==sb[nu]*hb[k]
                count_pieri+=1
        # All degree coefficients including an arbitrary signed residual specialization;
        # independently generate exp(sum c_m d_m t^m /m) via Newton recurrence.
        for c,d,sc,sd in ((b,b,sb,sb),(q,q,sq,sq),(q,b,sq,sb)):
            H=complete([F(0)]+[c[j]*d[j] for j in range(1,M+1)],M)
            for n in range(M+1):
                assert sum(sc[p]*sd[p] for p in partitions(n))==H[n]
                count_cauchy+=1
    return count_cauchy,count_pieri,count_branch


def coherent_identity():
    rng=Random(625);checks=0
    for H in range(1,31):
        for _ in range(20):
            v=[complex(rng.uniform(-1,1),rng.uniform(-1,1))**1/(j+1) for j in range(H)]
            w=[complex(rng.uniform(-1,1),rng.uniform(-1,1))*rng.choice([.001,.01,.1])/(j+1) for j in range(H)]
            u=[a+b for a,b in zip(v,w)]
            A=sum(abs(a)**2 for a in v); B=sum(abs(b)**2 for b in w); z=sum(b*a.conjugate() for a,b in zip(v,w))
            mixed=sum(a*b.conjugate() for a,b in zip(u,v))
            lhs=exp(sum(abs(a)**2 for a in u))+exp(A)-2*cexp(mixed).real
            rhs=exp(A)*(abs(cexp(z)-1)**2+exp(2*z.real)*(exp(B)-1))
            assert abs(lhs-rhs)<1e-10*max(1,rhs)
            assert rhs>=0
            checks+=1
    return checks


def finite_shape_phase():
    # A two-variable reference L and B: only diagrams (h,k) survive.
    # Exact Weyl alternant gives normalized character for fixed n, k<=n/2,
    # independently of the branching/Pieri computation above.
    L=1.2;B=.36;R=L;v=B/L
    Zb=1/(1-v*v);c=1/(1-v);Cstar=c*c*Zb
    sizes=joint=0; max_large_degree_tail_tv=0.
    def scores(n):
        return [(v**k*(1-v**(n-2*k+1))/(1-v))**2 for k in range(n//2+1)]
    for n in range(1,321):
        row=scores(n);total=sum(row)
        # Cauchy coefficient for all four pairs of variables, direct geometric convolution.
        expected=sum((j+1)*v**j*v**(2*k) for j in range(n+1) for k in range(n-j+1))
        assert abs(total-expected)<1e-10
        tv=.5*(sum(abs(row[k]/total-(1-v*v)*v**(2*k)) for k in range(len(row)))+v**(2*len(row)))
        if n>=64:
            max_large_degree_tail_tv=max(max_large_degree_tail_tv,tv)
            assert abs(total-Cstar)<1e-12 and tv<1e-12
        sizes+=1
    # Compare complete reference degree-tail law directly against ideal
    # product (including impossible pairs) at fixed and moving critical radii.
    for H in (32,128,512):
        for xi in (1.1,1.3,1.44,exp(-2/H),1.,exp(2/H),exp(-1/sqrt(H)),exp(1/sqrt(H))):
            # moving scaling from the upper/lower endpoint to avoid overflow.
            kbase=H if xi>1 else 0
            geo=[xi**(n-kbase) for n in range(H+1)]
            Zideal=sum(geo)
            table=[scores(n) for n in range(H+1)]
            Z=sum(w*sum(row) for w,row in zip(geo,table))
            tv=.5*sum(sum(abs(geo[n]*c0/Z-geo[n]/Zideal*(1-v*v)*v**(2*k)) for k,c0 in enumerate(row))+geo[n]/Zideal*v**(2*len(row)) for n,row in enumerate(table))
            # Direct finite bound: total joint distance from product controlled
            # by degree errors plus conditional-tail errors, not phase independence.
            degree_tv=.5*sum(abs(w*sum(row)/Z-w/Zideal) for w,row in zip(geo,table))
            conditional_tv=sum(w*sum(row)/Z*.5*(sum(abs(c0/sum(row)-(1-v*v)*v**(2*k)) for k,c0 in enumerate(row))+v**(2*len(row))) for w,row in zip(geo,table))
            assert tv<=degree_tv+conditional_tv+1e-12
            if H==512:
                bound=.08 if xi<1-1/H else .03
                assert tv<bound and abs(Z/Zideal/Cstar-1)<bound, (H,xi,tv,Z/Zideal/Cstar)
            joint+=1
    return sizes,joint,max_large_degree_tail_tv


def main():
    if '--negative' in sys.argv:
        # Deliberately wrong reverse containment: (2,1) cannot be a subdiagram of (1,1).
        assert interlace((1,1),(2,1)), 'corrupted horizontal-strip direction'
    c,p,b=identities();v=coherent_identity();n,j,e=finite_shape_phase()
    print(json.dumps({"exact_specialized_cauchy_coefficients":c,"exact_pieri_checks":p,"exact_branch_checks":b,"numeric_coherent_identity_checks":v,"two_variable_degrees":n,"full_joint_product_laws":j,"max_tail_tv_n_ge_64":e,"status":"PASS"},sort_keys=True))

if __name__=='__main__': main()
