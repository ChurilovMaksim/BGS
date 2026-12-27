if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product,combinations
from collections import Counter
from math import gcd,comb
from fractions import Fraction as F

def prime(p):return p>1 and all(p%i for i in range(2,int(p**.5)+1))
def gen(p,k):
    return next(x for x in range(2,p) if pow(x,k,p)==1)
def cyc_trace(h,a,p):return (pow(h,a,p)+pow(h,-a,p))%p
def cay(h,p):return (h+1)*pow(h-1,-1,p)%p
# exact weighted-word relation counts and finite polynomial norm support, independent all tuple enumeration
import sympy as S
z=S.Symbol('z')
for k,p in [(3,7),(5,11),(5,31),(7,29),(7,43),(11,23)]:
    h=gen(p,k); n=k-1
    for word in [(1,), (1,1),(1,1,2),(1,1,1,1)]:
        r=len(word); B=Z=0; orbits=Counter()
        for a in product(range(1,k),repeat=r):
            w=Counter()
            for v,t in zip(a,word):w[min(v,k-v)]+=t if v<=k//2 else -t
            bal=not any(w.values()); rel=sum(t*cay(pow(h,v,p),p) for v,t in zip(a,word))%p==0
            B+=bal;Z+=rel
            assert not bal or rel
            if rel and not bal:
                orbits[tuple(v*pow(a[0],-1,k)%k for v in a)]+=1
        for a,num in orbits.items():
            f=sum(t*(z**v+1)*S.prod(z**u-1 for j,u in enumerate(a) if j!=i) for i,(t,v) in enumerate(zip(word,a)))
            R=int(S.resultant(S.cyclotomic_poly(k,z),f,z))
            assert R and R%p**num==0 and R%k**(r-1)==0
        assert Z>=B
        if word==(1,1,1,1):assert B==3*n*(n-1)
print('CAYLEY006 weighted relation/norm budget controls PASS')
# direct rows vs affine trace-set equation, every r, every conjugate h.
for k,p in [(3,7),(5,11),(7,29),(11,23),(13,53),(17,103),(23,47),(23,139)]:
    base=gen(p,k)
    for i in range(1,k):
        h=pow(base,i,p)
        H=set(pow(h,j,p) for j in range(k)); rows={u:set() for u in H-{1}}
        for x,y in product(H-{1},repeat=2):
            u=x*y%p
            if u!=1:rows[u].add((cay(x,p)+cay(y,p))%p)
        # row index r represents product h^(2r), parameter may be transformed reciprocally; invert map to t.
        tau=cyc_trace(h,1,p); Xs={cyc_trace(h,a,p) for a in range(k)}-{tau}
        for r in range(2,k):
            alpha=(pow(h,r,p)-pow(h,-r,p))*pow(h-pow(h,-1,p),-1,p)%p
            beta=-2*(pow(h,r-1,p)-pow(h,1-r,p))*pow(h-pow(h,-1,p),-1,p)%p
            Ys={cyc_trace(h,a,p) for a in range(k)}-{cyc_trace(h,r,p)}
            assert sum((alpha*X+beta)%p in Ys for X in Xs)==len(rows[h*h%p]&rows[pow(h,2*r,p)])
print('CAYLEY007 direct affine row intersection all embeddings PASS')
# exact parity of all integer multiplicity configurations in small q,N; prove balanced + exceptional as in paper.
def comps(n,q):
    if q==1:yield (n,);return
    for a in range(n+1):
        for b in comps(n-a,q-1):yield (a,)+b
count=0
for q in (3,5,7):
 for n in range(3,18,2):
    if (n*n+q-1)%q:continue
    for ms in comps(n,q):
        if sum(x*x for x in ms)!=(n*n+q-1)//q:continue
        assert n%q in (1,q-1)
        c=1 if n%q==1 else -1; k=(n-c)//q
        assert sorted(ms)==sorted([k+c]+[k]*(q-1))
        for b in range(q):
            if all(x%2==int(j==b) for j,x in enumerate(ms)):
                assert ms[b]==k+c
                count+=1
print('CAYLEY010 exact parity histograms',count,'PASS')
# independent Pell recurrence and collision dictionary, with K prime > 3 controls
def pell(k):
    N,F=1,0
    for _ in range(k):N,F=N+2*F,N+F
    return N,F
def advance(v,N):return ((3*v[0]+2*v[1])%N,(4*v[0]+3*v[1])%N)
def orbit(v,N,k):
    a=[]
    for _ in range(k):a.append(v);v=advance(v,N)
    assert v==a[0]
    return a
def add(v,w,e,f,N):return tuple((e*x+f*y)%N for x,y in zip(v,w))
for k in (11,13,17,19,23,31,47,101):
    N,F=pell(k); assert N*N-2*F*F==-1
    A=orbit((1,0),N,k); U=orbit((2,4),N,k); Z=orbit((4,4),N,k)
    one=Counter(add(A[t],A[s],e,f,N) for t,s in combinations(range(k),2) for e,f in product((-1,1),repeat=2))
    assert len(one)==2*k*(k-1) and max(one.values())==1 and (0,0) not in one
    two=Counter(add(a[t],b[s],e,f,N) for t,s in combinations(range(k),2) for a,b in product((U,Z),repeat=2) for e,f in product((-1,1),repeat=2))
    assert Counter(two.values())=={1:8*k*(k-2),2:4*k} and (0,0) not in two
    for j in range(k):
       jp=(j+1)%k
       assert add(Z[jp],U[jp],1,-1,N)==add(Z[j],U[j],1,1,N)
    cs=[k-1-2*j for j in range(k)]
    assert [(cs[j]-cs[(j-1)%k]) for j in range(k)]==[2*k-2]+[-2]*(k-1)
print('FLOW022–024 exact Pell two-species collision/weight controls PASS')
# magnetic affine histogram: independent action of each monomial on positions,
# compare recursive word formula for full parity-projected trace exponents.
for p,k in [(7,3),(11,5),(13,3)]:
    h=gen(p,k); H=[pow(h,i,p) for i in range(k)]; half=pow(2,-1,p)
    for m in range(1,5):
      for word in product(list(product((-1,1),H)),repeat=m):
        g=1;a=b=c=0
        for e,l in word:
            c=(c+e*(a*g-b*pow(g,-1,p))*half)%p
            a=(a+e*pow(g,-1,p))%p;b=(b+e*g)%p;g=g*l%p
        for parity in (1,-1):
            D=[0]*p
            for x in range(p):
                y=x; phase=0
                for e,l in reversed(word):
                    y=y*l%p;y=(y+e)%p
                    phase=(phase+e*(y-e*half))%p
                if parity*y%p==x:D[phase]+=1
            G=parity*g%p;aa=parity*a%p;bb=parity*b%p;R=[0]*p
            if G==1:
                if bb==0:
                    for x in range(p):R[(c+aa*x)%p]+=1
            else:R[(c+aa*bb*(1+G)*half*pow(1-G,-1,p))%p]+=1
            assert D==R
print('CAYLEY009 independent affine word histograms PASS')
