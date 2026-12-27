if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import factorial
# Independent exact p-th cyclotomic field represented by coefficients
def calc(p,B):
    def mk(x=0):return (F(x),)+(F(0),)*(p-2)
    def norm(a):
        c=list(a)+[F(0)]*(max(0,p-len(a)))
        return tuple(c[j]-c[p-1] for j in range(p-1))
    def add(a,b):return tuple(x+y for x,y in zip(a,b))
    def mul(a,b):
        c=[F(0)]*p
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[(i+j)%p]+=x*y
        return norm(c)
    def conj(a):
        c=[F(0)]*p
        for j,x in enumerate(a):c[-j%p]+=x
        return norm(c)
    def sc(a,x):return tuple(t*x for t in a)
    def sq(a):return mul(a,conj(a))
    def su(it):
        o=mk()
        for a in it:o=add(o,a)
        return o
    def root(j):
        c=[F(0)]*p;c[j%p]=1;return norm(c)
    labels=list(product(range(p),repeat=2))
    # columns of rational orthogonal basis supplied
    def entry(i,j,k,l):
        return su(sc(root(k*(x+l*pow(2,-1,p))),B[x][i]*B[(x+l)%p][j]) for x in range(p))
    aa=[[entry(i,i,k,l) for k,l in labels] for i in range(p)]
    pair=list(product(range(p),repeat=2))
    R=[[sc(mul(aa[i][k],aa[j][k]),F(1,p)) for k in range(p*p)] for i,j in pair]
    W=[[su(mul(x,conj(y)) for x,y in zip(a,b)) for b in R] for a in R]
    assert all(su(r)==mk(1) and all(x[1:]==mk()[1:] and x[0]>=0 for x in r) for r in W)
    bk=[su(sq(aa[i][k]) for i in range(p)) for k in range(p*p)]
    assert su(bk)==mk(p*p)
    S=sc(su(add(sc(sq(bk[t]),2),sc(su(sq(sq(aa[i][t])) for i in range(p)),-1)) for t in range(p*p)),F(1,p*p))
    off=sc(su(add(sq(bk[t]),su(sq(sq(entry(i,j,*labels[t]))) for i,j in pair if i!=j)) for t in range(p*p)),F(1,p*p))
    assert S==off and S[1:]==mk()[1:] and F(3*p,p+1)<=S[0]<=2*p-1
    return S[0]
for p in (3,5,7):
    I=[[F(i==j) for j in range(p)] for i in range(p)]
    assert calc(p,I)==2*p-1
    v=list(map(F,range(1,p+1)));norm=sum(x*x for x in v)
    B=[[F(i==j)-2*v[i]*v[j]/norm for j in range(p)] for i in range(p)]
    assert all(sum(B[x][i]*B[x][j] for x in range(p))==F(i==j) for i in range(p) for j in range(p))
    print('exact spectral pair Gram and two late formulas',p,calc(p,B))
# Count matching gamma for which gamma sigma is a full cycle, no common edge
def matching(xs):
    if not xs:yield {};return
    x,*tail=xs
    for y in tail:
        for p in matching([t for t in tail if t!=y]):yield {**p,x:y,y:x}
for k in (4,8,12):
    n=0
    for g in matching(list(range(k))):
        orbit={0};x=g[1%k]
        while x not in orbit:
            orbit.add(x);x=g[(x+1)%k]
        if len(orbit)==k:n+=1
    assert n==factorial(k)//(2**(k//2)*factorial(k//2)*(k//2+1))
    print('matching target count',k,n)
# Gaussian deck completing-square identity independent finite lifts
n=0
for x,y,r,s in product(range(-3,4),repeat=4):
    a=F(x,5);b=F(y,5)
    assert ((a-r)**2+(b-s)**2+a*a+b*b)/2==(a-F(r,2))**2+(b-F(s,2))**2+F(r*r+s*s,4)
    n+=1
print('Gaussian deck square identities',n)
# ratio-free row exponents / mesoscopic regime exact margin
eps=F(1,100); alpha=F(1,2)
assert 1-(F(1,2)-eps)*(3+alpha)==-F(715,1000)
assert -F(715,1000)+F(1,3)<0
assert 1-2*F(3,5)<0
assert F(1,3)-F(1,2)+eps<0
assert F(1,40)-F(1,100)>0
print('all exact margins PASS')
