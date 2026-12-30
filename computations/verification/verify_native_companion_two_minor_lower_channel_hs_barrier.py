#!/usr/bin/env python3
"""Exact Gaussian-integer and finite-field interpolation; finite comparator controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import cmath
from fractions import Fraction
import json
import math
import random

ZERO=(0,0);ONE=(1,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def sumg(a):
    s=ZERO
    for v in a:s=add(s,v)
    return s
def norm2(a):return a[0]*a[0]+a[1]*a[1]
def mm(A,B):
    n=len(A)
    return [[sumg(mul(A[i][k],B[k][j]) for k in range(n)) for j in range(n)] for i in range(n)]
def power(a,k):
    z=ONE
    for _ in range(k):z=mul(z,a)
    return z


def exact(z):
    n=len(z);h=n-1;P=3*n+2
    c=[ONE]
    for v in z:
        old=c;c=[ZERO]*(len(old)+1)
        for i,k in enumerate(old):
            c[i]=add(c[i],k);c[i+1]=add(c[i+1],neg(mul(k,v)))
    inv=[ONE]
    for p in range(1,P+1):inv.append(neg(sumg(mul(c[j],inv[p-j]) for j in range(1,min(n,p)+1))))
    def getf(p,r):return mul(c[r],inv[p-r]) if 0<=r<=n and 0<=p-r<=P else ZERO
    def g(p,r):return sumg(getf(p,i) for i in range(r+1)) if p>0 else ZERO
    M=[[ZERO]*n for _ in range(n)]
    for j in range(h):M[j+1][j]=ONE
    for i in range(n):M[i][h]=neg(c[n-i])
    I=[[ONE if i==j else ZERO for j in range(n)] for i in range(n)]
    B=[[conj(M[h-i][h-j]) for j in range(n)] for i in range(n)]
    assert mm(M,B)==I and mm(B,M)==I
    pos=[I];negp=[I]
    for p in range(1,P+1):
        pos.append(mm(pos[-1],M));negp.append(mm(negp[-1],B))
    count=0
    weight=lambda m:16*max(Fraction(0),1-4*abs(Fraction(m,n)-Fraction(3,2)))**2
    weighted=Fraction(0)
    for p in range(1,2*n):
        for L in range(h):
            d=h-L
            for s in range(L+1):
                r=L-s;j=h-r
                H=sumg(mul(getf(p-1-a-b,r-a),conj(getf(p-1-a-b,s-b)))
                       for a in range(r+1) for b in range(s+1))
                shifted=mul(g(p+d,r+d),conj(g(p+d,s+d)))
                assert H==shifted
                coeff=add(mul(g(p,r),conj(g(p,s))),neg(H))
                minor=add(mul(negp[p][s][s],pos[p][j][j]),neg(mul(pos[p][s][j],negp[p][j][s])))
                assert coeff==minor
                assert mul(pos[p][s][j],negp[p][j][s])==mul(negp[p+d][j][j],pos[p+d][s][s])
                # The full signed p,L sum is real after pairing symmetry.
                weighted+=(weight(p)-weight(p+d))*minor[0]
                count+=1
    direct=sum(weight(m)*(norm2(sumg(power(v,m) for v in z))-n)
               for m in range(1,2*n+1))
    assert weighted==direct
    return count


def determinant_mod(A,P):
    a=[list(r) for r in A];n=len(a);out=1
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]%P),None)
        if k is None:return 0
        if k!=i:a[k],a[i]=a[i],a[k];out=-out
        pivot=a[i][i]%P;out=out*pivot%P
        inv=pow(pivot,-1,P)
        for k in range(i+1,n):
            v=a[k][i]*inv%P
            for j in range(i,n):a[k][j]=(a[k][j]-v*a[i][j])%P
    return out%P

def field(n,rng):
    P=1009
    z=rng.sample(range(1,P),n)
    h=n-1;c=[1]
    for v in z:
        old=c;c=[0]*(len(old)+1)
        for i,k in enumerate(old):
            c[i]=(c[i]+k)%P;c[i+1]=(c[i+1]-k*v)%P
    V=[[pow(v,i,P) for i in range(n)] for v in z]
    vd=determinant_mod(V,P);assert vd
    def col(k):
        vals=[pow(v,k%(P-1),P) for v in z]
        out=[]
        for i in range(n):
            W=[row.copy() for row in V]
            for j in range(n):W[j][i]=vals[j]
            out.append(determinant_mod(W,P)*pow(vd,-1,P)%P)
        return out
    count=0
    for p in (1,3,n,n+2):
        for s in range(n):
            for j in range(s+1,n):
                r=h-j
                if max(r,s)>=p:continue
                a,b=col(s-p),col(j+p)
                minor=(a[s]*b[j]-b[s]*a[j])%P
                exps=list(range(n));exps[s]=s-p;exps[j]=j+p;exps.sort()
                W=[[pow(v,k%(P-1),P) for k in exps] for v in z]
                char=determinant_mod(W,P)*pow(vd,-1,P)%P
                assert minor==((-1)**(r+s)*char)%P
                count+=1
    return count

def comparator_controls():
    # Integer lower bound and finite geometric replication at small base clocks.
    rank=0
    for n in (41,81,161,321,641):
        a=2*(math.isqrt(n)//2);r=n//2
        assert math.comb(r+a-1,a-1)>=Fraction(r,a-1)**(a-1)
        removed=[cmath.exp(2j*math.pi*j/n) for j in range((n-a+1)//2,(n+a+1)//2)]
        assert len(removed)==a and max(v.real for v in removed)<0
        for m in range(math.floor(5*n/4)+1, math.ceil(7*n/4)):
            total=a-sum(v**m for v in removed)
            assert abs(total-a)<=2+1e-8
        rank+=1
    return rank


def main():
    rng=random.Random(778999);roots=(ONE,neg(ONE),(0,1),(0,-1))
    count=checks=fieldchecks=0
    for n in (3,4,5,7,9):
        for _ in range(5):
            checks+=exact([rng.choice(roots) for i in range(n)])
            fieldchecks+=field(n,rng)
            count+=1
    print(json.dumps({"gaussian_integer_spectra":count,"exact_companion_minor_and_convolution_checks":checks,
                      "finite_field_alternant_checks":fieldchecks,"finite_cluster_coefficient_controls":comparator_controls(),
                      "scope":"finite algebra and nonnative comparator scale only; no native asymptotic"},sort_keys=True))
if __name__=="__main__":
    main()
