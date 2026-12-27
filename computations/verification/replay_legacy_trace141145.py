if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from itertools import permutations,product
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial

def rank(A,p):
    A=[list(map(lambda x:x%p,row)) for row in A]; n=len(A); r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,n) if A[i][j]),None)
        if i is None: continue
        A[i],A[r]=A[r],A[i]; v=pow(A[r][j],-1,p)
        A[r]=[(x*v)%p for x in A[r]]
        for i in range(r+1,n):
            q=A[i][j]
            if q:A[i]=[(x-q*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==n:break
    return r

def parts(n):
    def rec(a):
        if len(a)==n:
            yield a;return
        for v in range(max(a)+2):yield from rec(a+(v,))
    yield from rec((0,))
def phase(w):return sum(x*y for x,y in zip(w,w[1:]+w[:1]))
def wgt(a):
    r=F(1)
    for v in Counter(a).values():r*=weights[v]
    return r
weights={}
for n in range(1,6):
    weights[n]=F(1,factorial(n))-sum(wgt(a) for a in parts(n) if len(set(a))>1)
assert list(weights.values())==[F(1),F(-1,2),F(2,3),F(-11,8),F(19,5)]
print('partition cumulants',weights)
# verify row signatures B=0 for disjoint-cycle block arrangements
checks=0
for m,k in [(2,1),(3,1),(4,1),(5,1),(3,2),(2,3)]:
    n=m*k; pred=[m*(j//m)+(j-1)%m for j in range(n)]
    ps=list(permutations(range(n)))
    for p in [3,5,7,11]:
        for lam in range(1,p-1):
            def row(i,j):
                a=[0]*n;a[i]=1;a[j]=(-lam)%p;return tuple(a)
            right=Counter(tuple(row(t[j],pred[t[j]]) for j in range(n)) for t in ps)
            cnt=sum(right[tuple(row(s[j],s[pred[j]]) for j in range(n))] for s in ps)
            assert cnt==factorial(k)*m**k,(p,lam,m,k,cnt)
            checks+=1
print('block cycle signature controls',checks)
# Q rank and reflection row distinctness for arbitrary IID law
def mm(a,b,p):return [[sum(x*y for x,y in zip(row,col))%p for col in zip(*b)] for row in a]
def tr(a):return list(map(list,zip(*a)))
checks=0
for m in [3,4,5,6]:
 for p in [3,5,7,11,13]:
  for lam in range(1,p-1):
   if pow(lam,m,p)==1:continue
   A=[[((i==j)-lam*(j==(i-1)%m))%p for j in range(m)] for i in range(m)]
   inv=[[pow(lam,(i-j)%m,p)*pow((1-pow(lam,m,p))%p,-1,p)%p for j in range(m)] for i in range(m)]
   assert mm(A,inv,p)==[[int(i==j) for j in range(m)] for i in range(m)]
   for perm in permutations(range(m)):
    L=mm(inv,[A[i] for i in perm],p)
    Q=mm(tr(L),L,p); R=rank([[(Q[i][j]-(i==j))%p for j in range(m)] for i in range(m)],p)
    dif=[(perm[(i+1)%m]-perm[i])%m for i in range(m)]
    rot=all(d==1 for d in dif); ref=all(d==m-1 for d in dif)
    assert (R==0)==(rot or ref)
    assert R!=1
    if ref:assert all(sum(v!=0 for v in row)>1 for row in L)
    checks+=1
print('crossover matrix cases',checks)
# Direct occupation bucket vs unrestricted lattice polynomial at composite and prime odd N
# cyclic ring Q[zeta]/(zeta^N-1) equality is exact prior to root evaluation
checks=0
for N,m in [(3,2),(3,3),(3,4),(5,3),(5,4),(7,3),(7,4),(9,3),(11,3),(13,3),(13,4)]:
    c=pow(4,-1,N); buckets=defaultdict(Counter)
    for x in product(range(N),repeat=m):buckets[tuple(sorted(x))][c*phase(x)%N]+=1
    direct=[0]*N
    for bucket in buckets.values():
        for a,u in bucket.items():
            for b,v in bucket.items():direct[(a-b)%N]+=u*v
    expanded=[F(0)]*N
    for a in parts(m):
        w=wgt(a)
        for s in permutations(range(m)):
            b=tuple(a[j] for j in s)
            for z in product(range(N),repeat=max(a)+1):
                x=tuple(z[i] for i in a);y=tuple(z[i] for i in b)
                expanded[(c*(phase(x)-phase(y)))%N]+=w
    assert expanded==direct,(N,m)
    checks+=1
    if (N,m)==(13,4):
        # sum a_l zeta^l for p=13, with nonzero quadratic residue buckets
        sq={i*i%N for i in range(1,N)}
        def gauss(c):
            d=[direct[pow(c,-1,N)*i%N] for i in range(N)]
            a={d[i] for i in sq};b={d[i] for i in range(1,N) if i not in sq}
            assert len(a)==len(b)==1
            a=a.pop();b=b.pop()
            return F(d[0],N**m)-F(a+b,2*N**m),F(a-b,2*N**m)
        assert gauss(1)==(F(14033,2197),F(8,2197))
        assert gauss(2)==(F(14033,2197),F(-8,2197))
        print('p13 m4 exact square classes',gauss(1),gauss(2))
print('exact occupation-inversion polynomials',checks)
def edges(a):return Counter(tuple(sorted((i,j))) for i,j in zip(a,a[1:]+a[:1]))
def mat(E,n):return [[E.get(tuple(sorted((i,j))),0) * (2 if i==j else 1) for j in range(n)] for i in range(n)]
checks=0
for m in range(4,10):
 C=edges(tuple(range(m))); counts=Counter()
 for tail in permutations(range(1,m)):
    if tail[0]>tail[-1]:continue
    H=edges((0,)+tail); D=C.copy();D.subtract(H)
    A=mat(D,m);r=rank(A,1000003)
    if r<=3:assert r in [0,2]
    if r==2:
        removed=sum((C-H).values());assert removed in [2,4]
        counts[removed]+=1
    checks+=1
 assert counts[2]==m*(m-3)//2 and counts[4]==max(0,m*(m-5)//2)
 print('rank2 cycle counts',m,dict(counts))
print('Hamiltonian cycles',checks)
checks=0
for m in range(3,10):
 for g in range(1,m):
    a=tuple(0 if j==g else j for j in range(m));C=edges(a)
    n=sum(edges(y)==C for y in set(permutations(a)))
    assert n==m*(1 if g<3 else 2)*(1 if m-g<3 else 2)
    checks+=1
print('figure eight exact words',checks)
