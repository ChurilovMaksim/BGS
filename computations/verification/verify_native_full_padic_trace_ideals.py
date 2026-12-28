#!/usr/bin/env python3
"""Exact finite kernels for TRACE-2062: 41-power split Weyl trace
ideals, full normalized divided-power coefficients and congruence.
No numerical p-adic/complex analytic transfer is asserted or inferred.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from math import gcd, factorial
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import json

def main():
    p=41
    def v_p(k):
        if k==0:return 10**9
        k=abs(k);v=0
        while k%p==0:k//=p;v+=1
        return v
    def add(a,b):return a[0]+b[0],a[1]+b[1]
    def neg(a):return -a[0],-a[1]
    def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def sc(a,t):return a[0]*t,a[1]*t
    ZERO=(0,0)
    def root2(n):
        r=17;N=p
        for _ in range(1,n):
            r=next(r+N*t for t in range(p) if ((r+N*t)**2-2)%(N*p)==0);N*=p
        return r
    def split(n):
        N=p**n;r=root2(n);lam=(3+2*r)%N
        assert (r*r-2)%N==0
        assert pow(lam,5*p**(n-1),N)==1
        if n>1:assert pow(lam,5*p**(n-2),N)!=1
        assert pow(lam,p**(n-1),N)!=1
        # Native modulation-first T=[[3,2],[4,3]];
        # columns of B are eigenvectors at lambda^-1,lambda, det=1.
        z=pow(2*r,-1,N)
        B=((1,z),(-r%N,r*z%N))
        Bi=((B[1][1],-B[0][1]%N),(-B[1][0]%N,B[0][0]))
        assert (B[0][0]*B[1][1]-B[0][1]*B[1][0])%N==1
        for j in (0,1):
            col=(B[0][j],B[1][j]);l=pow(lam,-1,N) if j==0 else lam
            assert ((3*col[0]+2*col[1])%N,(4*col[0]+3*col[1])%N)==tuple(l*t%N for t in col)
        return N,lam,Bi

    # Exact reduction of a cyclotomic monomial in Z[i][X]/Phi_{p^n}(X).
    # Phi=sum_{j=0}^{p-1} X^{j*p^(n-1)}.
    def cycloadd(poly,k,c,N):
        k%=N;h=N//p
        if k<(p-1)*h:
            poly[k]=add(poly[k],c)
        else:
            t=k%h
            for j in range(p-1):poly[t+j*h]=add(poly[t+j*h],neg(c))
    def clean(poly):return {k:c for k,c in poly.items() if c!=ZERO}

    # Predicted exact normalized trace of D_(a,b) P^m.
    # Return (d, phase) or (d,None).
    def trpred(a,b,m,lam,N):
        z=(pow(lam,m,N)-1)%N
        div=gcd(z,N);d=v_p(div)
        if a%div or b%div:return d,None
        if div==N:x0=0
        else:x0=((b//div)*pow(z//div,-1,N//div))%(N//div)
        phase=a*(x0+pow(2,-1,N)*b)%N
        return d,phase

    trace_checks=0
    for n in (1,2,3):
        N,lam,_=split(n);T=5*p**(n-1)
        pairs=[(0,0),(1,0),(0,1),(3,7),(N-1,N-1),(p,p),(p,0),(0,p),
               (p**(n-1),p**(n-1)),(2*p**(n-1)%N,3*p**(n-1)%N)]
        if n==1:pairs=list(product(range(N),repeat=2))
        clocks=[0,1,-1,5,10,T,-T,T+5,5*p**2,1+p]
        for m in clocks:
            d=trpred(0,0,m,lam,N)[0]
            expected=n if m==0 else (0 if m%5 else min(n,1+v_p(m//5)))
            assert d==expected
            l=pow(lam,m,N);z=(l-1)%N
            # Independently enumerate fixed positions grouped by affine b.
            roots=defaultdict(list)
            for x in range(N):roots[z*x%N].append(x)
            half=pow(2,-1,N)
            for a,b in pairs:
                a%=N;b%=N
                d,phase=trpred(a,b,m,lam,N)
                direct=defaultdict(lambda:ZERO)
                for x in roots[b]:cycloadd(direct,a*(x+half*b),(1,0),N)
                formula=defaultdict(lambda:ZERO)
                if phase is not None:cycloadd(formula,phase,(p**d,0),N)
                assert clean(direct)==clean(formula)
                trace_checks+=1

    # Exact original centered raw Weyl coefficients scaled by 4000.
    # The scale is prime to p. This uses f not the ordinary-half g.
    r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),
       6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
    rh=lambda x:r.get(x,F(0))
    raw={}
    for h in range(-9,10):
        re=(F(int(abs(h)==7),2)+rh(h)/10-F(int(h==0),10))*4000
        im=-(rh(h-1)-rh(h+1))*20
        assert re.denominator==im.denominator==1
        c=(int(re),int(im))
        if c!=ZERO:raw[h,0]=c
    for h,rh0 in r.items():
        c=(-12*rh0,-16*rh0);assert all(x.denominator==1 for x in c)
        raw[h,1]=tuple(map(int,c));raw[-h,-1]=(int(c[0]),-int(c[1]))
    assert len(raw)==32 and (0,0) not in raw
    def transformed(n):
        N,lam,Bi=split(n)
        out={}
        for (a,b),c in raw.items():
            v=tuple((Bi[j][0]*a+Bi[j][1]*b)%N for j in range(2))
            assert all(t%p for t in v)
            out[v]=c
        assert len(out)==len(raw)
        return N,lam,out

    # Compare exact normalized divided-power derivative j<=2 under
    # perturbations congruent modulo p^J, using the full Weyl chronology.
    # Traces are stored as canonical cyclotomic coefficient integers.
    # Positive m enough to replay the same finite ideal used for inverse.
    def coeffs(m,N,lam,A):
        half=pow(2,-1,N)
        coeff=[defaultdict(lambda:ZERO) for _ in range(3)]
        def include(j,a,b,q,c):
            d,phase=trpred(a,b,m,lam,N)
            if phase is not None:cycloadd(coeff[j],phase+q,c,N)
        include(0,0,0,0,(1,0))
        As=[]
        for ell in range(m):
            # Ad(P) D_(a,b)=D_(a lambda^-1,b lambda).
            As.append({(a*pow(lam,-ell,N)%N,b*pow(lam,ell,N)%N):c for (a,b),c in A.items()})
        for t,X in enumerate(As):
            for (a,b),c in X.items():
                include(1,a,b,0,(-c[1],c[0])) # factor i
            for u in range(t,m):
                Y=As[u]
                weight=1 if t==u else 2
                for (a,b),c in X.items():
                    for (aa,bb),cc in Y.items():
                        phase=half*(b*aa-a*bb)%N
                        include(2,(a+aa)%N,(b+bb)%N,phase,sc(mul(c,cc),-weight))
        return [clean(x) for x in coeff]

    derivative_checks=0
    for n in (1,2,3):
        N,lam,A=transformed(n)
        for m in (1,2,5,6,10):
            c=coeffs(m,N,lam,A)
            assert c[0]=={0:(1,0)}
            if m%5==0:assert not c[1]
            A2=dict(A);J=2;pert=p**J
            # Additional full Hermitian Weyl pair, p^J congruent.
            for v in ((0,1),(0,N-1)):A2[v]=add(A2.get(v,ZERO),(pert,0))
            c2=coeffs(m,N,lam,A2)
            for j in range(3):
                assert all(all(x%pert==0 for x in add(c2[j].get(k,ZERO),neg(c[j].get(k,ZERO)))) for k in c[j].keys()|c2[j].keys())
                derivative_checks+=1
    # Exact factorial valuation bounds, including rare large valuation jumps.
    factorial_checks=0
    for n in (1,2,3,7):
        v=0
        for j in range(1,20000):
            v+=v_p(j)
            assert 40*v<=j-1
            assert j*n-v>=n
            if j>=2:assert j*n-v>=2*n
            factorial_checks+=1
    # Arbitrary precision local congruence coexists with small real scale.
    density_checks=0
    for J in (1,2,3,7,12):
        modulus=p**J
        q=modulus*10**30+1
        assert q%modulus==1 and F(1,q)<F(1,10**30)
        for x in (F(1,7),F(-17,5),F(33,41)):
            k=round(q*x/modulus)
            y=F(modulus*k,q)
            assert y.denominator%p!=0
            assert y.numerator%modulus==0
            assert abs(y-x)<=F(modulus,2*q)
            density_checks+=1
    print(json.dumps({"result":"PASS","exact_cyclotomic_trace_checks":trace_checks,
                      "native_divided_power_checks":derivative_checks,
                      "factorial_valuation_checks":factorial_checks,
                      "rational_density_checks":density_checks,
                      "scope":"finite arithmetic only"},sort_keys=True))

if __name__ == "__main__":
    main()
