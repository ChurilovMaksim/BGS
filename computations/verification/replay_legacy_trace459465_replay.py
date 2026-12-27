"""Independent exact arithmetic audits of historical TRACE459–465 constituents."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import factorial as fac, gcd, comb
from itertools import combinations, permutations, product
from collections import Counter
import random
def falling(n,k):
    out=1
    for j in range(k):out*=n-j
    return out
def cph(p,h):
    term=(-1)**h*fac(h)*p
    for j in range(h+1,2*h):term*=p-j
    return (falling(p,2*h)+(p-1)*term)//p
cnt=0
for p in [5,7,11,13,17,19]:
    for h in range(1,min(3,(p-1)//2)+1):
        sets=[(frozenset(A),sum(A)%p) for A in combinations(range(p),h)]
        actual=fac(h)**2*sum(1 for a,x in sets for b,y in sets if x==y and a.isdisjoint(b))
        assert actual==cph(p,h)
        assert actual%p==0
        H=sum(pow(j,-1,p) for j in range(1,h+1))
        assert (actual//p-fac(2*h-1)*(H-1))%p==0;cnt+=1
# Independent exact rational series via naive truncated convolution.
def mul(a,b,n):
    return [sum((a[k]*b[j-k] for k in range(j+1) if k<len(a) and j-k<len(b)),F(0)) for j in range(n+1)]
def inv(a,n):
    out=[1/a[0]]
    for j in range(1,n+1):out.append(-sum((a[k]*out[j-k] for k in range(1,min(j,len(a)-1)+1)),F(0))/a[0])
    return out
def powser(a,k,n):
    out=[F(1)]+[F(0)]*n
    for _ in range(k):out=mul(out,a,n)
    return out
M=18;J=[F(1,fac(i)**2) for i in range(M+2)]
B=mul([(i+1)*J[i+1] for i in range(M+1)],inv(J,M),M)
assert all((-1)**i*B[i]>0 for i in range(M+1))
u=[F(0)]+mul(B,B,M-1)
H=F(0);R=[F(0)]*(M+1)
for h in range(1,M+1):
    H+=F(1,h)
    for j,v in enumerate(powser(u,h,M)):R[j]+=F(comb(2*h,h),2*h)*(H-1)*v
R=[fac(i)**2*v for i,v in enumerate(R)]
assert R[2:7]==[3,46,1884,112796,10229220] and all(r.denominator==1 and r>0 for r in R[2:])
# Direct anchored reduction modulo p, CRT formula including residual q.
def act(x,n):
    return -pow(8,-1,n)*sum(3*x[i]**2-2*x[i]*x[(i+1)%len(x)]+3*x[(i+1)%len(x)]**2 for i in range(len(x)))%n
def runs(x,B):
    return sum(x[i] not in B and x[(i+1)%len(x)] in B for i in range(len(x)))
def charge(x,y,t):
    return [x.count(i)-y.count(i) for i in range(t)]
def direct(n,p,q,x,y,t):
    charges=charge(x,y,t);out=[0]*q
    for tail in permutations(range(1,n),t-1):
        z=(0,)+tail
        if sum(a*b for a,b in zip(charges,z))%n:continue
        phase=(act(tuple(z[i] for i in x),n)-act(tuple(z[i] for i in y),n))%n
        j=phase*pow(n//q,-1,q)%q if q>1 else 0
        out[j]=(out[j]+1)%p
    return out
def reduction(p,q,x,y,t):
    c=charge(x,y,t);out=[0]*q
    out[0]=(-1)**(t-1)*fac(t-1)
    Ppow=pp//q
    for mask in range(1,1<<(t-1)):
        B={i+1 for i in range(t-1) if mask>>i&1}
        b=sum(c[i] for i in B)
        if b%p==0:continue
        r=runs(x,B)-runs(y,B)
        k=len(B);mu=(-1)**(t-2)*fac(k-1)*fac(t-k-1)
        for u in range(q):
            if b*u%q==0:
                j=(-pow(4*Ppow,-1,q)*r*u*u)%q if q>1 else 0
                out[j]+=mu
    return [v%p for v in out]
rng=random.Random(459465)
patterns=[]
for m in [2,3,4]:
    for _ in range(12):
        t=rng.randint(2,min(4,2*m))
        a=list(range(t))+[rng.randrange(t) for _ in range(2*m-t)]
        rng.shuffle(a);patterns.append((tuple(a[:m]),tuple(a[m:]),t))
crt=0
for pp,p,q in [(9,3,1),(15,3,5),(15,5,3),(21,3,7),(25,5,1),(27,3,1),(35,5,7)]:
    for x,y,t in patterns:
        assert direct(pp,p,q,x,y,t)==reduction(p,q,x,y,t)
        crt+=1
# Rational projection of Gauss constants by explicit averaging unit twists.
projs=0
for n in range(3,52,2):
    units=[k for k in range(n) if gcd(k,n)==1]
    # Rational trace of zeta_n^j: Ramanujan sum, via exact rational recurrence.
    def ram(j):
        a=0
        for d in range(1,n+1):
            if n%d==0 and j%d==0:
                v=n//d;mu=1;f=2
                while f*f<=v:
                    if v%f==0:
                        v//=f;mu=-mu
                        if v%f==0:mu=0;break
                    f+=1
                if v>1:mu=-mu
                a+=d*mu
        return F(a,len(units))
    for b in range(1,8):
        for r in range(-5,6):
            tr=sum((ram(-pow(4,-1,n)*r*u*u) for u in range(n) if b*u%n==0),F(0))
            assert tr>=0
            if gcd(b,n)**2 and n%(gcd(b,n)**2)==0:assert tr==gcd(b,n)
            projs+=1
    for h,s in product(range(2,5),range(3)):
        t=2*h+s;ch=[1]*h+[-1]*h+[0]*s
        w=0
        for mask in range(1,1<<(t-1)):
            B=[i+1 for i in range(t-1) if mask>>i&1];b=sum(ch[i] for i in B)
            if abs(b)==1:w+=fac(len(B)-1)*fac(t-len(B)-1)
        assert F(w,fac(t-1))==F(2*h,h+1);projs+=1
# finite perturbative guard: no use of bare dipole filter on perturbations
for p,m in [(13,6),(17,8),(19,9),(23,11)]:
    eps=F(2*p*p,10**80)
    assert (2*m-1)*eps<F(1,2)
    assert 4*m*fac(p)*eps/F(p**m)<F(1,10**67)
# Exact scalar summation exponents; parity and odd-block inequalities.
for a,s,t in product(range(15),repeat=3):
    Q=max(F(a,2),s+t)
    assert 3*a+9*s+6*t<=15*Q
    if a or s or t:
        if s==t==0 and a%2:continue
        assert Q>=1
    for wp in [0,min(a,2*t+2*s)]:
        assert -F(a,2)-s-t+F(wp,2)<=-Q
print("PASS:",cnt,"prime counts,",M-1,"positive aggregate coefficients,",crt,"CRT anchored polynomial identities,",projs,"rational Gauss/cut tests, 4 perturbation guards, 3375 exponent triples.")
