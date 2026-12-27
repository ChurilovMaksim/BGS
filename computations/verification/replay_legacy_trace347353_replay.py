if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from pathlib import Path
from math import gcd,isqrt
from fractions import Fraction as Q
from itertools import combinations,product
import numpy as np,json,subprocess
import tempfile
_root=Path(__file__).resolve().parents[2]
_tmp=tempfile.TemporaryDirectory(prefix="legacy-heights-")
D=Path(_tmp.name)
subprocess.run(["g++","-O2","-std=c++17",str(_root/'record/audits/legacy_batch19_20261227/trace347353_heights.cpp'),"-o",str(D/"heights")],check=True)
R=Path(__file__).resolve().parents[2]
def mul(x,y,M=None):
    a,b=x;c,d=y;u,v=a*c+2*b*d,a*d+b*c
    return (u,v) if M is None else (u%M,v%M)
def power(x,n,M=None):
    r=(1,0)
    while n:
        if n&1:r=mul(r,x,M)
        x=mul(x,x,M);n//=2
    return r
def h(n):return power((1,1),n)[0]
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
ps=[p for p in range(3,1501,2) if prime(p)]
H={p:h(p) for p in ps}; count=0
for p,q in combinations(ps,2):
    assert gcd(H[p],H[q])==1;count+=1
print('pairwise exact gcd',count)
sg=[]
for p in ps:
    q=2*p+1
    assert (H[p]%q==0)==(p%4==3 and prime(q))
    assert all(H[p]%r for r in range(2,q) if prime(r))
    if p>=5 and H[p]%q==0:sg.append(p)
assert len(sg)==25
print('Sophie Germain exact',sg)
qs=[q for q in range(3,100001,2) if prime(q)]
hits=0
for p in ps:
    a,b=power((1,1),p)
    assert a*a-2*b*b==-1
    for q in qs:
        if a%q:continue
        assert q%(2*p)==1 and q%8 in (1,7)
        s=2*b%q; assert s*s%q==2 and pow((1+s)**2,p,q)==1 and (1+s)**2%q!=1
        hits+=1
print('independent exhaustive q<1e5 hits',hits)
# Exact recurrence product formula via determinant of circulant 6I-S-S^-1.
# det = (6-2)*h_n². Use cycle tridiagonal recurrence via Chebyshev trace.
for n in range(1,302,2):
    t=power((3,2),n)[0]*2
    assert t-2==4*h(n)**2
print('exact cycle determinant factor identities',151)
# Independent conductor inclusion, order, finite section archived bounds.
for p,d,beta,lower in [(19,3437426497,(-208,0),'1.4587724663901533'),(19,24061985479,(227,227),'1.511980597518887'),(29,2735635252619983,(-89,0),'1.4686852948918225')]:
    hp=h(p);K=4*hp*hp+3
    assert K%d==0 and gcd(d,hp)==1 and d*d<=h(3*p)
    assert power((3,2),3*p,d)==(1,0)
    assert all(power((3,2),j,d)!=(1,0) for j in range(1,3*p))
    assert gcd(gcd(*beta),d)==1 and Q(lower)>Q('1.42785')
    print('conductor',p,d,'h3p/d2',h(3*p)//(d*d),'order',3*p)
# Exact Q(sqrt2) comparator vectorized; arrays are nonnegative height coefficient pairs.
def nonneg(a,b): # sign(a+b√2)>=0, exact integer squares
    return ((a>=0)&(b>=0))|((a>=0)&(b<0)&(a*a>=2*b*b))|((a<0)&(b>0)&(2*b*b>=a*a))
def hts(hh,r):
    x=np.arange(hh,dtype=np.int64); A=np.minimum(x,hh-x);B=np.zeros_like(A)
    b=1
    while True:
        # Stop when b√2 >= all current heights: subsequent coefficients cannot improve.
        if nonneg(-A,b-B).all():break
        for sb in (b,-b):
            t=(x-sb*r)%hh; a=np.minimum(t,hh-t)
            sel=~nonneg(a-A,b-B);A[sel]=a[sel];B[sel]=b
        b+=1
    return A,B,b
def sqge(a,b,d):return nonneg(a*a+2*b*b-d,2*a*b)
classes=0
for p,q1,q2 in [(11,23,353),(13,79,599),(17,103,15607)]:
    hh=q1*q2;assert hh==h(p)
    roots1=[r for r in range(q1) if r*r%q1==2];roots2=[r for r in range(q2) if r*r%q2==2]
    for r1,r2 in product(roots1,roots2):
        r=r1+q1*((r2-r1)*pow(q1,-1,q2)%q2);e=pow(1+r,p,hh)
        dp=np.prod([q for q in (q1,q2) if e%q==1],dtype=np.int64);dm=hh//dp
        if dp==1 or dm==1:
            assert e in (1,hh-1);continue
        if p==17:
            subprocess.run([str(D/"heights"),str(hh),str(r),str(e),str(dp),str(dm)],check=True);classes+=hh;continue
        A,B,bb=hts(hh,r);x=np.arange(hh,dtype=np.int64);y=x*e%hh
        aa=A+A[y];bb2=B+B[y]
        for d1,d2 in ((dp,dm),(dm,dp)):
            t=x%d2!=0
            assert sqge(aa[t],bb2[t],d1*np.gcd(x[t],d2)).all()
        axis=(x%min(dp,dm)==0)&(x!=0)
        assert (A[axis]==A[y[axis]]).all() and (B[axis]==B[y[axis]]).all() and sqge(A[axis],B[axis],min(dp,dm)).all()
        classes+=hh
        print('exact all heights',p,r,'classes',hh,'b stop',bb,flush=True)
print('cross line complete class checks',classes)
# Polymer norm bound exact comparison in Q(sqrt2), chosen coefficient vectors all.
def sign(a,b):
    if a*b>=0:return (a+b>0)-(a+b<0)
    return ((a*a>2*b*b)-(a*a<2*b*b))*((a>0)-(a<0))
cnt=0
for A,K in [(1,9),(2,5),(3,3)]:
    U,V=power((1,1),K+2)
    for vec in product(range(-A,A+1),repeat=K+1):
        if not any(vec):continue
        for sigma in (1,-1):
            x=(0,0)
            for c in reversed(vec):
                a,b=mul(x,(sigma,sigma));x=(a+c,b)
            a,b=x;M=abs(a*a-2*b*b)
            assert sign(A*A*U-2*M,A*A*V)>0
            cnt+=1
assert sign(*(lambda r,s:(2**131-r,-s))(*power((1,1),103)))>0
assert sign(*(lambda r,s:(r-2**75,s))(*power((1,1),59)))>0
print('exact polymer norm cases',cnt)
