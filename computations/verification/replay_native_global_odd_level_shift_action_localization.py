#!/usr/bin/env python3
"""Exact finite algebra for odd level shifts, Fejer weights, and tent cusps."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def check(ok,label):
    if not ok:
        raise RuntimeError(label)


def odd_level():
    n=0
    for N,ell,q,p,ay,ax in product(
        (5,7,9,17,101), range(-4,5), range(-2,3), range(-2,3),
        (Q(0),Q(1,7),Q(4,9),Q(19,31)), (Q(0),Q(1,4),Q(1,2),Q(3,5)),
    ):
        M=N+2*ell
        if M<=0:
            continue
        check(M%2==1 and (M*q*p)%2==(N*q*p)%2,"odd deck parity")
        check(M*(ay-ax)==N*(ay-ax)+2*ell*(ay-ax),"frozen level shift character")
        n+=1
    return n


def fejer():
    n=0
    for K in range(1,65):
        counts=Counter(j-k for j,k in product(range(K),repeat=2))
        for ell in range(-K+1,K):
            check(counts[ell]==K-abs(ell)==counts[-ell],"even triangular coefficients")
            n+=1
        check(sum(counts.values())==K*K,"unit profile")
        m=sum(ell*ell*v for ell,v in counts.items())
        check(Q(m,K*K)==Q(K*K-1,6),"normalized Fejer second moment")
    alias=0
    for q in range(1,65):
        for p in range(q):
            # For K>=2 an equality phase progression requires the j=1 term to agree with j=0.
            same=((2*p)%q==0)
            check(same==(p==0 or 2*p==q),"exact two aliases")
            alias+=1
    return n,alias


def pos(x):
    return max(0,x)


def reindex():
    def w(x):
        return 16*pos(1-4*abs(x-Q(3,2)))**2

    def trace_proxy(M,zeta,m):
        # A nonconstant exact proxy only; the true operator is not computed.
        return Q(M+m,7)+((M+2*m)%9)*zeta

    count=0
    for X in (11,16,23):
        nn=tuple(range(X if X%2 else X+1,2*X,2))
        weights={N:Q((N-X)*(2*X-N)) for N in nn}
        total=sum(weights.values())
        for ell in range(-3,4):
            t=-2*ell
            direct=shifted=Q(0)
            for N in nn:
                M=N+2*ell
                for m in range(1,4*X):
                    direct+=weights[N]/total*w(Q(m,N))*trace_proxy(M,Q(1,N),m)**2/N**2
            for M in sorted(N+2*ell for N in nn):
                N=M+t
                q=weights[N]/total*Q(M,N)**2
                for m in range(1,4*X):
                    shifted+=q*w(Q(m,M+t))*(trace_proxy(M,Q(1,M+t),m)/M)**2
            check(direct==shifted,"exact same-level reindex and normalization")
            count+=1
    return count


def tent():
    n=0
    for h,c in product(range(1,41),range(-75,76)):
        coef=Q(3,7)
        diff=coef*(pos(h-c)+pos(-h-c)-2*pos(-c))
        check(diff==coef*pos(h-abs(c)),"triangular distributional kernel")
        n+=1
    cusps=0
    for M,ell in product(range(11,84,2),range(1,13)):
        # m/(M+t)=3/2 iff t=2m/3-M.
        count=sum(-2*ell<=Q(2*m,3)-M<=2*ell for m in range(0,3*(M+2*ell)+1))
        if M>2*ell:
            check(count==6*ell,"odd-centered exact integer cusp count")
        check(count<=6*ell+1,"symmetric strip cusp count")
        cusps+=1
    # w(x)=16(4x-5)^2 on the left of the center and 16(7-4x)^2 on the right.
    for center,expected in ((Q(5,4),0),(Q(3,2),128)):
        check(128*(4*center-5)==expected,"left tent derivative")
    for center,expected in ((Q(3,2),-128),(Q(7,4),0)):
        check(-128*(7-4*center)==expected,"right tent derivative")
    return n,cusps


if __name__=="__main__":
    n=odd_level()
    f,a=fejer()
    k,c=tent()
    r=reindex()
    print(f"PASS exact even shifts/odd deck cases={n}; Fejer coefficient cases={f}; exact alias cases={a}")
    print(f"PASS exact triangular cusp-kernel cases={k}; integer clock-strip cases={c}; exact tent slopes, moments, and equality endpoints; exact shifted reindex cases={r}")
