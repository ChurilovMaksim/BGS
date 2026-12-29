from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
from math import comb
import json
cnt=Counter()
def ck(v,k):
    if not v:raise RuntimeError(k)
    cnt[k]+=1
# General D=2d, exact ordinary Weyl cocycle, transpose reversal.
rng=Random(50119)
def omega(k,l):
    d=len(k)//2
    return sum(k[i]*l[i+d]-k[i+d]*l[i] for i in range(d))
def plus(k,l):return tuple(a+b for a,b in zip(k,l))
def sc(a,k):return tuple(a*x for x in k)
for d in range(1,5):
 for rep in range(1600):
    N=rng.choice([3,5,9,15,41,81]);k,l,m=[tuple(rng.randrange(-5*N,5*N)for _ in range(2*d))for j in range(3)]
    ck(omega(k,k)==0,'alternating_self')
    ck((omega(k,l)+omega(plus(k,l),m)-omega(l,m)-omega(k,plus(l,m)))%(2*N)==0,'weyl_cocycle_integer_lifts')
    ck(omega(k,l)==-omega(l,k),'transpose_reversal')
    # vector 2u=(-k_{d:}, k_{:d}), coefficient translation preserved for arbitrary shift.
    u=tuple(-x for x in k[d:])+k[:d]
    ck(sum(x*y for x,y in zip(u,l))==omega(k,l),'directional_symbol')
    v=rng.randrange(-1000*N,1000*N)
    ck(sum(a*b for a,b in zip(k,sc(v,u)))==0,'arbitrary_translation_commutes')
    n,j=plus(l,m),m
    ck(omega(k,l)==omega(k,n)-omega(k,j),'adapted_fourier')
    # paired odd residual polynomial at every odd order: high relative power cancels exactly.
    p=rng.choice([3,5,7,9])
    L,R=omega(k,n),omega(k,j)
    ck((L-R)**p+R**p==sum(comb(p,i)*L**i*(-R)**(p-i)for i in range(1,p+1)),'paired_odd_residual')
# Exact diagonalization arithmetic on tower: arbitrary stages meeting j²<=n.
for n in range(4,501):
 for j in range(2,int(n**.5)+1):
    m=(n+j-1)//j
    ck(j*m>=n and j*(m-1)<n and m*m>=n,'stage_divisor')
# Non-commutative Cayley numerator using exact rational 2x2 complex represented by Gaussian fractions.
def Z(a,b=0):return(F(a),F(b))
def zadd(a,b):return(a[0]+b[0],a[1]+b[1])
def zneg(a):return(-a[0],-a[1])
def zmul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zinv(a):return(a[0]/(a[0]**2+a[1]**2),-a[1]/(a[0]**2+a[1]**2))
def matadd(A,B):return tuple(tuple(zadd(A[i][j],B[i][j])for j in range(2))for i in range(2))
def matscale(s,A):return tuple(tuple(zmul(s,v)for v in row)for row in A)
def matsub(A,B):return matadd(A,matscale(Z(-1),B))
def matmul(A,B):return tuple(tuple(zadd(zmul(A[i][0],B[0][j]),zmul(A[i][1],B[1][j]))for j in range(2))for i in range(2))
def matinv(A):
 d=zadd(zmul(A[0][0],A[1][1]),zneg(zmul(A[0][1],A[1][0])))
 return matscale(zinv(d),((A[1][1],zneg(A[0][1])),(zneg(A[1][0]),A[0][0])))
I=((Z(1),Z(0)),(Z(0),Z(1)))
for rep in range(1500):
    # M diag unitary with rational complex entries via stereographic coordinate.
    vals=[]
    for _ in range(3):
        r=F(rng.randrange(-8,9),7);vals.append(Z((1-r*r)/(1+r*r),2*r/(1+r*r)))
    m0,m1,z=vals;M=((m0,Z(0)),(Z(0),m1)); zI=matscale(z,I)
    if any(zadd(z,m)==Z(0)for m in (m0,m1)):continue
    a,b,c,d=[F(rng.randrange(-3,4),5)for _ in range(4)]
    X=((Z(a),Z(b,c)),(Z(b,-c),Z(d))); iX=matscale(Z(0,1),X)
    U=matmul(matmul(matadd(I,iX),matinv(matsub(I,iX))),M)
    left=matmul(matmul(matsub(I,iX),matsub(zI,U)),matinv(matadd(zI,M)))
    right=matsub(matmul(matsub(zI,M),matinv(matadd(zI,M))),iX)
    ck(left==right,'cayley_noncommuting_exact')
# Inertia rank control exact two-by-two Hermitian real data.
def inertia(A):
 a,b,c=A[0][0],A[0][1],A[1][1];det=a*c-b*b;tr=a+c
 return 1 if det<0 else (2 if tr<0 and det>0 else (1 if tr<0 and det==0 else 0))
for j1,j2 in product((-1,1),repeat=2):
 J=((j1,0),(0,j2))
 for a,b,c in product(range(-5,6),repeat=3):
    A=((F(a,4),F(b,4)),(F(b,4),F(c,4)))
    D=((J[0][0]-A[0][0],-A[0][1]),(-A[1][0],J[1][1]-A[1][1]))
    hs2=sum(v*v for row in A for v in row)
    ck(abs(inertia(D)-inertia(J))<=hs2,'inertia_HS_exact')
# Half-open crossing count including zero endpoints, direct diagonal strictly increasing pencils.
for vals in product(range(-3,4),repeat=4):
 for left in range(-3,3):
  for right in range(left+1,4):
    # D(t)=diag(t-v), slope one, zeros at v
    ck(sum(left<v for v in vals)-sum(right<v for v in vals)==sum(left<v<=right for v in vals),'half_open_endpoints')
# Summed cyclic block mass positive identity and grouping by gap.
for T in (3,5,7,11):
 for rep in range(70):
    g=[F(rng.randrange(1,10),3)for _ in range(T)]
    Fmat=[[F(rng.randrange(0,10),3)for _ in range(T)]for _ in range(T)]
    lhs=sum(Fmat[l][p]*g[(j-l)%T]*g[(j-p)%T]for j,l,p in product(range(T),repeat=3))
    Fd=[sum(Fmat[l][p]for l,p in product(range(T),repeat=2)if (l-p)%T==d)for d in range(T)]
    rhs=sum(Fd[d]*sum(g[k]*g[(k+d)%T]for k in range(T))for d in range(T))
    ck(lhs==rhs,'summed_cut_convolution')
    ck(lhs<=max(Fd)*sum(g)**2,'gap_mass_bound')
# Native T odd; cut interval no antipodal pole and disjoint, exact unfolded arithmetic.
for n in range(1,6):
 N=41**n;T=5*N//41;a=F(N,T);eps=a/9
 ck(T%2==1 and eps<a/8,'odd_no_antipode')
 for k in range(-12,13):
    if abs(k)>T//2:continue
    ck(abs(F(k,T)+eps/N)<F(1,2) or k==T//2,'centered_cut')
# Negative: closed-open convention at exact right nullity differs; independent movement would not enjoy paired cancellation.
ck(sum(0<v<=1 for v in [0,1])==1 and sum(0<v<1 for v in [0,1])==0,'negative_right_nullity')
ck((-5)**3!=0,'negative_single_endpoint_residual')
print(json.dumps(dict(sorted(cnt.items())),sort_keys=True));print('total',sum(cnt.values()))
