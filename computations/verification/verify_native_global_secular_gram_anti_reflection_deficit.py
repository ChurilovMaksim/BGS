#!/usr/bin/env python3
"""Exact finite Gaussian-integer ratio/anti-reflection and rational Gram tests."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import defaultdict
from fractions import Fraction as F
import itertools
import json
import random

ZERO=(0,0);ONE=(1,0)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def norm2(a):return a[0]*a[0]+a[1]*a[1]
def scale(a,n):return (a[0]*n,a[1]*n)
def sumg(a):
    s=ZERO
    for v in a:s=add(s,v)
    return s
def power(a,k):
    s=ONE
    for _ in range(k):s=mul(s,a)
    return s


def physical(z,P):
    n=len(z); h=n-1
    c=[ONE]
    for v in z:
        old=c;c=[ZERO]*(len(old)+1)
        for i,k in enumerate(old):
            c[i]=add(c[i],k)
            c[i+1]=add(c[i+1],neg(mul(k,v)))
    inv=[ONE]
    for p in range(1,P+1):
        inv.append(neg(sumg(mul(c[j],inv[p-j]) for j in range(1,min(n,p)+1))))
    Fp=[[mul(c[r],inv[p-r]) for r in range(min(n,p)+1)] for p in range(P+1)]
    for p in range(1,P+1):assert sumg(Fp[p])==ZERO
    gp=[]
    for p in range(P+1):
        gp.append([sumg(Fp[p][:r+1]) for r in range(min(n,p))] if p else [])
    pp=[sumg(power(v,m) for v in z) for m in range(1,P+1)]
    for p in range(1,P+1):assert sumg(gp[p])==pp[p-1]
    Z={}
    for p,f in enumerate(Fp):
        Z[p]={(r,s):mul(v,conj(w)) for r,v in enumerate(f) for s,w in enumerate(f)}
    C=[]
    full=[]
    for p in range(P+1):
        a=defaultdict(lambda:ZERO)
        for r,v in enumerate(gp[p]):
            for s,w in enumerate(gp[p]):a[r,s]=add(a[r,s],mul(v,conj(w)))
        for j in range(p):
            k=p-1-j
            for t in range(j+1):
                u=j-t
                for (r,s),v in Z[k].items():
                    a[r+t,s+u]=add(a[r+t,s+u],neg(v))
        C.append(dict(a))
        if p>=n+1:
            j=p-n-1
            for r in range(j+1):
                a[n+r,n+j-r]=add(a[n+r,n+j-r],ONE)
        full.append({(r,s):v for (r,s),v in a.items() if v!=ZERO})
        assert all(r<=h and s<=h and r<=p-1 and s<=p-1 for r,s in full[-1])
    reflection=0
    for p,a in enumerate(full):
        for r in range(n):
            for s in range(n):
                pp2=p+h-r-s
                if 0<=pp2<=P:
                    assert a.get((r,s),ZERO)==neg(full[pp2].get((h-s,h-r),ZERO))
                    reflection+=1
    diag=[defaultdict(lambda:ZERO) for _ in range(P+1)]
    for p,a in enumerate(full):
        for (r,s),v in a.items():diag[p][r+s]=add(diag[p][r+s],v)
        assert diag[p][h]==ZERO
        assert sumg(a.values())==(norm2(pp[p-1])-min(p,n),0) if p else not a
    for m in range(1,P+1):
        val=ZERO
        for L in range(h):
            val=add(val,diag[m][L])
            p=m-h+L
            if p>=0:val=add(val,neg(diag[p][L]))
        assert val==(norm2(pp[m-1])-min(m,n),0)
    # Finite factor L=(1-xTT')^{-1}P, polynomial bidegree n-2.
    L=[]
    for p in range(P+1):
        a=defaultdict(lambda:ZERO)
        for j in range(p+1):
            for (r,s),v in full[p-j].items():a[r+j,s+j]=add(a[r+j,s+j],v)
        a={k:v for k,v in a.items() if v!=ZERO}
        assert all(r<=n-2 and s<=n-2 for r,s in a)
        L.append(a)
    for m in range(1,P+1):
        assert sumg(L[m].values())==(sum(norm2(pp[j-1])-min(j,n) for j in range(1,m+1)),0)
    return reflection,P


def boundary(n,p_max,rng):
    # Arbitrary row/col-zero shells via double differences of random prefixes.
    C={};E={}
    for p in range(1,p_max+1):
        C[p]={(r,s):rng.randrange(-9,10) for r in range(p) for s in range(p)}
        e=defaultdict(int)
        for (r,s),v in C[p].items():
            for i,j in itertools.product((0,1),repeat=2):
                e[r+i,s+j]+=((-1)**(i+j))*v
        for r in range(p+1):assert sum(e[r,s] for s in range(p+1))==0
        for s in range(p+1):assert sum(e[r,s] for r in range(p+1))==0
        E[p]=e
    def weight(m):
        return 16*max(F(0),1-4*abs(F(m,n)-F(3,2)))**2
    exact=F(0)
    for m in range(1,p_max+1):
        acc=0
        for p in range(1,m+1):
            for (r,s),e in E[p].items():
                D=n-r-s
                if D>0:f=(r*s if p==m else 0)+min(m-p,D)
                elif D==0:f=r*s
                else:f=0
                acc+=e*f
        exact+=weight(m)*acc
    got=F(0)
    for p in range(1,p_max+1):
        c=defaultdict(int);b=defaultdict(int)
        for (r,s),v in C[p].items():
            c[r+s]+=v;b[r+s]+=r*s*v
        S=b[n]-2*b[n-1]+b[n-2]+(n-1)*c[n-2]-(n-2)*c[n-1]
        T=b[n]-b[n-1]-(n-1)*c[n-1]
        got+=sum((weight(p)-weight(p+n-L-1))*c[L] for L in range(n-1))
        got+=sum(weight(m) for m in range(p+1,p_max+1))*S+weight(p)*T
    assert exact==got


def det2(M):
    return M[0][0]*M[1][1]-M[0][1]*M[1][0]

def gram_rational():
    # U=I in dimension two: D(z)=(1-z)^2, coefficients -2,1.
    # h_p=p+1, g_{p,0}=p+1; g_{p,1}=1-p, with zero at p=1.
    # Summation by rational geometric first and second derivatives.
    for x in (F(1,7),F(1,3),F(3,5),F(8,9)):
        m0=x/(1-x);m1=x/(1-x)**2;m2=x*(1+x)/(1-x)**3
        G=[[m2+2*m1+m0,m0-m2],[m0-m2,m2-2*m1+m0]]
        # Similarity scaling determinant without rational square roots.
        determinant=(1-x)**2/x**3*det2(G)
        assert determinant==4/(1-x)**2
        # Exact eigenvector relation in unscaled matrix.
        for s in range(2):assert G[s][0]+G[s][1]/x==x/(1-x)
        # Exact complete Abel deficit from p_m=2 at every clock.
        B=x*(1-x**2)/(1-x)**2
        actual=4*x/(1-x)
        assert sum(map(sum,G))-B==actual-B
        # Toeplitz determinant by explicit coefficients of (1-rz)^-2.
        # T00=(1+x)/(1-x)^3, T01 = 2 sqrt(x)/(1-x)^3.
        toeplitz=((1+x)**2-4*x)/(1-x)**6
        assert toeplitz==(1-x)**-4
        assert determinant==(1-x)**2*4*toeplitz
    return 4


def main():
    rng=random.Random(778963)
    roots=(ONE,neg(ONE),(0,1),(0,-1))
    spectra=reflections=clocks=boundaries=0
    for n in (2,3,4,5,7,9,11):
        for _ in range(12):
            z=[rng.choice(roots) for i in range(n)]
            a,b=physical(z,2*n+3)
            spectra+=1;reflections+=a;clocks+=b
            boundary(n,2*n,rng);boundaries+=1
    print(json.dumps({"exact_gaussian_integer_spectra":spectra,
                      "coefficient_anti_reflections":reflections,"complete_clock_deficits":clocks,
                      "arbitrary_signed_shell_boundary_comparisons":boundaries,
                      "exact_rational_gram_checks":gram_rational(),
                      "scope":"finite algebra only, not a native asymptotic estimate"},sort_keys=True))
if __name__=="__main__":
    main()
