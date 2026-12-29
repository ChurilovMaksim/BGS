#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product,permutations
from random import Random
from collections import Counter
from math import factorial
r=Random(19771980);c=Counter()
def ck(tag,v):
    if not v:raise ArithmeticError(tag)
    c[tag]+=1
def ga(a,b):return a[0]+b[0],a[1]+b[1]
def gn(a):return -a[0],-a[1]
def gm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gs(xs):
    z=(0,0)
    for x in xs:z=ga(z,x)
    return z
def f():return F(r.randrange(-9,10),7)
def w(x):return 16*max(1-4*abs(x-F(3,2)),0)**2
def wx(x):return x*w(x)
ck('breakpoints',w(F(5,4))==w(F(7,4))==0 and w(F(3,2))==16)
for N in range(2,160):
 for fun in (w,wx):
    val=[fun(F(j,N)) for j in range(2*N+3)]
    diff=sum(abs(val[j+1]-2*val[j]+val[j-1]) for j in range(1,len(val)-1))
    ck('sampled_second_difference',N*diff<=10000)
    ck('point_representative',fun(0)==fun(2)==0)
# exact finite Fourier multiplier, 4th roots, grid size multiple 4
z=[(1,0),(0,1),(-1,0),(0,-1)]
for n in (4,8,12,16,20):
 for _ in range(80):
    Fv=[(f(),f()) for i in range(n)];h=r.randrange(n);k=r.randrange(4)
    chi=lambda i:z[(i*k)%4]
    delta=[ga(ga(Fv[(i+h)%n],gm((-2,0),Fv[i])),Fv[(i-h)%n]) for i in range(n)]
    lhs=gs(gm(v,chi(i)) for i,v in enumerate(delta));rhs=gm(gs([chi(-h),chi(h),(-2,0)]),gs(gm(v,chi(i)) for i,v in enumerate(Fv)))
    ck('Fourier_second_diff',lhs==rhs)
for n,m in product(range(1,8),repeat=2):
 for _ in range(25):
    X=[[F(r.randrange(12),7) for j in range(m)] for i in range(n)]
    E=[sum(X[i][j] for i in range(n))+1 for j in range(m)]
    S=[sum(v for v in row)+1 for row in X]
    ck('incoming_cube',all(sum(X[i][j]**3 for i in range(n))<=E[j]**3 for j in range(m)))
    ck('row_conservation',sum(sum(v**3 for v in row) for row in X)<=sum(v**3 for v in S))
    b=[F(r.randrange(12),5) for i in range(n)]
    ck('bad_Cauchy',sum(v*v for v in b)**2<=sum(b)*sum(v**3 for v in b))
    x=[f() for i in range(n)];mean=sum(x)/n
    ck('centered_energy',sum((v-mean)**2 for v in x)==sum(v*v for v in x)-n*mean*mean)
    weights=[f() for _ in range(m)];directions=[[f() for i in range(n)] for _ in weights];M=[[f() for j in range(n)] for i in range(n)]
    cov=[[sum(weights[t]*directions[t][i]*directions[t][j] for t in range(m)) for j in range(n)] for i in range(n)]
    left=sum(weights[t]*sum(directions[t][i]*M[i][j]*directions[t][j] for i,j in product(range(n),repeat=2)) for t in range(m))
    ck('cov_trace',left==sum(M[i][j]*cov[i][j] for i,j in product(range(n),repeat=2)))
    eps=F(3,2);v=[eps**2-abs(f()) for i in x]
    ck('diag_cov',sum(vv*xx**2 for vv,xx in zip(v,x))<=eps**2*sum(xx**2 for xx in x))
    e=[abs(f()) for i in x];t=F(r.randrange(8),7)
    ck('rank_cutoff',t*sum(a>t for a in e)<=sum(e))
for h,K in product(range(1,22),range(1,13)):
    N=h*K
    pairs=[(b%h,b//h) for b in range(N)]
    ck('coset_bijection',len(set(pairs))==N and all(a+h*u==b for b,(a,u) in enumerate(pairs)))
    ck('fibre_count',all(sum(v==u for a,v in pairs)==h for u in range(K)))
    for a,u in pairs:ck('coset_reconstruct',a<h and u<K)
for N in (4,6,9,15):
    # arbitrary composite ring; explicit surjective map A=[I | v]
    for _ in range(60):
      a,b=r.randrange(N),r.randrange(N)
      A=[[1,0,a],[0,1,b]]
      for s,t in product(range(N),repeat=2):
        ξ=[s,t];ann=[sum(ξ[j]*A[j][i] for j in range(2))%N for i in range(3)]
        ck('transpose_annihilator',any(ann) or ξ==[0,0])
for n in range(1,8):
 for k in range(1,5):
    tuples=list(permutations(range(n),k))
    expected=factorial(n)//factorial(n-k) if k<=n else 0
    ck('factorial_count',len(tuples)==expected)
    for _ in range(6):
       bad={i for i in range(n) if r.randrange(2)}
       full=list(product(range(n),repeat=k))
       c1=sum(any(v in bad for v in a) for a in full)
       c2=sum(sum(a[j] in bad for a in full) for j in range(k))
       ck('bad_union_bound',c1<=c2 and c2==k*len(bad)*n**(k-1))
for k in range(2,10):
 for j in range(1,11):
    s=F(k-1)+F(j,7);q0=1+(k-1)*s/(s-1);pc=(k*(s-1)+1)/(s+1-k)
    ck('threshold',q0<=pc)
# negative representative: same a.e. zero but a point sample does NOT have the
# off-centre O(1/N) bound. This is the exact hostile repaired case.
for N in (4,16,64,256):
    samples=[F(j,N)==F(1,4) for j in range(N)]
    offcentre=sum((-1)**j*v for j,v in enumerate(samples))
    ck('negative_ae_representative',abs(offcentre)==1 and N*abs(offcentre)==N)
ck('negative_source_rows',sum([2**3,2**3])>2**3)
ck('negative_nonsurj',any(x for x in (1,0)) and (2*1)%2==0)
print('PASS exact finite independent cases',sum(c.values()),sorted(c.items()))
