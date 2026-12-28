#!/usr/bin/env python3
"""Finite adversarial tests of oriented Schur and mountain-word formulas,
inertia congruence and scalar constants. Reference-free finite controls;
not a numerical assertion of the asymptotic native law or pencil QE."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
import json
import numpy as np


def push(w,v):
    if w and w[-1]==-v: w.pop()
    else: w.append(v)


def free_mountain(polys,n,m):
    """Expand actual free group trace; no heightwise moment formula inside."""
    total=0
    for terms in product(*(tuple(p.items()) for p in polys)):
        w=[];coef=1
        for j,(power,v) in enumerate(terms):
            for _ in range(abs(power)): push(w,2 if power>0 else -2)
            coef*=v
            if j<n+m: push(w,1 if j<n else -1)
        if not w: total+=coef
    return total


def exact_word_checks():
    cases=0
    banks=[{-1:1,0:2,2:-2},{-2:3,0:-1,1:2},{-1:2,0:-2,1:3}]
    for n,m in product(range(5),repeat=2):
        ps=[banks[(j*j+j//2+2*n+m)%3] for j in range(1+n+m)]
        got=free_mountain(ps,n,m)
        if n!=m: pred=0
        else:
            pred=ps[n].get(0,0)
            for j in range(n):
                pred*=sum(a*ps[2*n-j].get(-h,0) for h,a in ps[j].items())
        assert got==pred
        cases+=1
    # Deliberately unequal to naive upper-upper factorization:
    assert free_mountain([{1:1},{0:1},{-1:1}],1,1)==1
    assert free_mountain([{1:1},{0:1},{-1:1}],2,0)==0
    # Off-diagonal mixed marks with zero product obstruct 'just Wick multiply'.
    return cases


def cayley_numeric():
    rng=np.random.default_rng(20261228); tests=0;worst=0.
    for n in (5,13,35):
        d0=rng.normal(size=n)
        d1=np.linspace(-2,3,n)+.071
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        X=(X+X.conj().T)/(2*np.sqrt(n))
        # Make chart tails real, noncommuting and asymmetric.
        X[0,0]+=50
        X[2,2]-=41
        I=np.eye(n);K=np.linalg.solve(I-1j*X,I+1j*X)
        assert np.linalg.norm(K@K.conj().T-I)<1.e-11
        marks=np.diag(np.exp(.3j*d0))
        rec=[]
        for d,z in ((d0,.27+.61j),(d1,-.18+.85j)):
            A=np.diag(d);H=A-X;R=np.linalg.inv(H-z*I)
            a=1/(d-z-1j);T=1+2j*a
            assert np.max(np.abs(abs(d-z-1j)**2-abs(d-z+1j)**2-4*z.imag))<2.e-14
            direct=(I+K)@np.linalg.solve(I+T[:,None]*K,np.diag(a))
            err=np.linalg.norm(direct-R);worst=max(worst,float(err))
            assert err<2.e-12
            # A second construction of R from its one-sided finite word sum.
            r=np.max(abs(T))
            ell=max(3,int(np.ceil(np.log(1.e-13)/np.log(r))))
            step=-(T[:,None]*K)
            series=np.linalg.solve(I-step,(I-np.linalg.matrix_power(step,ell)))
            trunc=np.diag(a)-2j*(a[:,None]*K)@series@np.diag(a)
            assert np.linalg.norm(trunc-R)<1.e-10
            rec.append((R,trunc))
            # Compare signs by independent dense eigenvalue decompositions.
            Hhalf=np.diag(1/np.sqrt(abs(d)))
            B=Hhalf@X@Hhalf
            be=np.linalg.eigvalsh(B)
            for s in (-3,-1,-.31,0,1,1.3,4):
                exact=np.linalg.eigvalsh(np.diag(s*abs(d))-X)
                assert np.sum(be>s)==np.sum(exact<0)
                tests+=1
        r,tr=rec[0];w,tw=rec[1]
        assert abs(np.trace(marks@r@marks.conj()@w.conj().T)-
                   np.trace(marks@tr@marks.conj()@tw.conj().T))<1.e-9
        # Both zero-sign overlaps positive in a noncommuting finite chart,
        # but their difference equals the signed count (not their sum).
        vals,vec=np.linalg.eigh(np.diag(d0)-X)
        q=(vec*(vals<0))@vec.conj().T
        p=np.diag((d0<0).astype(float))
        x=np.trace(p@(I-q)).real;y=np.trace((I-p)@q).real
        assert min(x,y)>0 and abs((x-y)-(np.trace(p)-np.trace(q)).real)<1.e-10
    return tests,worst


def oriented_path_tests():
    """Direct free reduction of positive/negative kick legs in the monotone
    bare Fourier cone; not merely sorting and comparing the two lists."""
    def original(up,down,cat_extra=0):
        pos=0;word=[]
        def shift(d):
            for _ in range(abs(d)): push(word,2 if d>0 else -2)
        for h,q in [(h,1) for h in up]+[(h,-1) for h in down]:
            shift(h-pos);pos=h;push(word,q)
        shift(cat_extra-pos)
        return word
    lists=[p for n in range(5) for p in combinations_with_replacement(range(-2,3),n)]
    tests=0
    for up,revdown in product(lists,repeat=2):
        down=revdown[::-1]
        assert (not original(up,down))==(up==revdown)
        assert original(up,down,1)
        tests+=1
    # Scrambled descending leg: zero histogram is now insufficient.
    assert original((0,1),(0,1))
    # Rational phase formula and orientation of the pole, including a
    # bare angle very close to its pole.
    for z in [0.2+.8j,-.4+.2j,1.3+1j]:
        zet=np.exp(.12j)
        m=np.exp(1j*np.linspace(-np.pi,np.pi,19,endpoint=False))
        d=(1j*(m-zet)/(m+zet)).real
        a=1/(d-z-1j)
        assert np.max(abs(a+(m+zet)/(z*m+(z+2j)*zet)))<1.e-14
        assert abs(z+2j)>abs(z)
    # Rank-plus-norm control for radial pole removal. A finite adversarial
    # phase 1.e-7 away from -1 contributes an unbounded-size tangent.
    rng=np.random.default_rng(411)
    n=21
    V,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    ph=np.linspace(-2.8,2.8,n)
    ph[0]=np.pi-1.e-7
    lam=np.exp(1j*ph);eps=.3;z=.4+.7j;I=np.eye(n)
    D=np.diag(np.linspace(-4,7,n)**2)
    def res(t):
        X=(V*(1j*(1-t*lam)/(1+t*lam)))@V.conj().T
        return np.linalg.inv(D-X-z*I)
    R=res(1)
    for t in (0.9,.98,.997):
        bound=2*np.mean(abs(1+lam)<eps)/z.imag+4*(1-t)/(eps**2*z.imag**2)
        assert np.linalg.svd(res(t)-R,compute_uv=False).sum()/n<bound
    return tests


def rational_limits():
    # Turning angle t=x/(2*pi). Conditional H>=0 probability for bare
    # d<0 is 1/2+t, exactly linear on (-1/2,0): midpoint quadrature is exact.
    for n in (2,12,100,410):
        pts=[Q(2*j+1,2*n)-Q(1,2) for j in range(n)]
        assert sum(Q(1,2)+t for t in pts if t<0)/n==Q(1,8)
        assert sum(Q(1,2)-t for t in pts if t>0)/n==Q(1,8)
        # Compare absolute angle magnitudes, exactly equivalent to comparing
        # two half-Cauchys through the strictly increasing tangent map.
        gt=sum(abs(a)>abs(b) for a,b in product(pts,repeat=2))
        eq=sum(abs(a)==abs(b) for a,b in product(pts,repeat=2))
        assert 2*gt+eq==n*n and eq==2*n
    # Ward correction: exact for arbitrary two-point bare law. Opposite
    # half-plane is not the independent product, even at f=g=1.
    for eta in [Q(1,5),Q(1,2),Q(3,2)]:
        for E in [Q(-1,4),Q(0),Q(7,3)]:
            v=[Q(-2),Q(1,3),Q(3)];p=[Q(1,2),Q(1,3),Q(1,6)]
            b=sum(pi/((u-E)**2+(1+eta)**2) for pi,u in zip(p,v))
            rr=sum(pi*((u-E)**2+(eta-1)**2)/((u-E)**2+(eta+1)**2)
                   for pi,u in zip(p,v))
            assert 1-rr==4*eta*b
            assert b+4*b*b/(1-rr)==(1+eta)*b/eta
    return 4


def main():
    words=exact_word_checks()
    inert,err=cayley_numeric()
    print(json.dumps({'mountain_expansions':words,'inertia_thresholds':inert,
                      'max_matrix_resolvent_error':err,
                      'exact_half_arc_constant_cases':rational_limits(),
                      'causal_path_pairs':oriented_path_tests(),
                      'scope':'finite kernels only'},sort_keys=True))


if __name__=='__main__': main()
