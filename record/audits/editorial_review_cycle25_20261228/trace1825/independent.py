from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random
R=Random(251825)
C={}
def req(n,x):
 if not x:raise RuntimeError(n)
 C[n]=C.get(n,0)+1
# Exact upper special scale in the actual tower, avoid float sqrt2:
# 3-2sqrt2 < 1/5 and sqrt2 < 3/2, strict inequalities by squaring.
req('sqrt bound lower',F(7,5)**2<2)
req('sqrt bound upper',F(3,2)**2>2)
for n in range(51,110):
 N=41**n; x=F(N,10**80);a=2048*x;J=(64*x).__ceil__()
 req('literal no-wrap bound',24*a+9*J<N)
 req('literal stable strict margin',a/5+16*J<a)
 req('literal unstable strict margin',(a+16*J)/5<a)
def dot(x,y):return sum((a*b for a,b in zip(x,y)),F(0))
def mm(A,B):return tuple(tuple(dot(row,col) for col in zip(*B)) for row in A)
def plus(A,B):return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def sc(a,A):return tuple(tuple(a*x for x in row) for row in A)
def eye(d):return tuple(tuple(F(i==j) for j in range(d)) for i in range(d))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def outer(v):return tuple(tuple(a*b for b in v) for a in v)
def mv(A,v):return tuple(dot(r,v) for r in A)
def n2(v):return dot(v,v)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def inside(k,a):
 x,y=k;return abs(x)<=a and y*y<=2*(a-abs(x))**2
def tc(k):return 3*k[0]+2*k[1],4*k[0]+3*k[1]
def center(k,N):return tuple((u+N//2)%N-N//2 for u in k)
# Matrix-valued blocks with signed noncommuting exact entries; no reliance on scalar cancellation.
Z=sc(0,eye(2))
JUMPS=((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1))
MATS=(((F(1,3),F(1,2)),(F(0),F(-1,7))),
      ((F(0),F(2,3)),(F(-1,3),F(0))),
      ((F(1,5),F(0)),(F(1,2),F(-1,3))),
      ((F(-1,3),F(0)),(F(0),F(1,5))),
      ((F(2,5),F(1,7)),(F(1,3),F(1,3))),
      ((F(1,4),F(1,4)),(F(0),F(1,3))),
      ((F(0),F(1,8)),(F(1,6),F(0))))
req('noncommuting blocks',mm(MATS[0],MATS[1])!=mm(MATS[1],MATS[0]))
for N,a in ((131,4),(211,5)):
 G={(x,y) for x,y in product(range(-2*a,2*a+1),repeat=2) if inside((x,y),a)}
 G2={(x,y) for x,y in product(range(-3*a,3*a+1),repeat=2) if inside((x,y),2*a)}
 for start in G:
  hard={start:eye(2)};soft={start:eye(2)};paths={(start,False):1}
  for t in range(1,8):
   def step(inp,allowed):
    out={}
    for x,v in inp.items():
     u=tc(x)
     for e,A in zip(JUMPS,MATS):
      raw=(u[0]+e[0],u[1]+e[1]);y=center(raw,N)
      if y in allowed:
       req('finite soft lifts exact',raw==y)
       W=F(1) if y in G else F(2+((sum(y)+t)%3),7)
       out[y]=plus(out.get(y,Z),sc(W,mm(A,v)))
    return out
   hard=step(hard,G);soft=step(soft,G2)
   np={}
   for (x,left),ct in paths.items():
    u=tc(x)
    for e in JUMPS:
     raw=(u[0]+e[0],u[1]+e[1]);y=center(raw,N)
     if y in G2:
      key=(y,left or y not in G);np[key]=np.get(key,0)+ct
   paths=np
   req('no returning escaped path',all(y not in G for (y,left),ct in paths.items() if left and ct))
   for y in G:req('matrix endpoint equality',hard.get(y,Z)==soft.get(y,Z))
# Symmetric pair of rational orthonormal frames creates nonorthogonal survivor effect
# with raw algebraic rank twice captured rank; selecting unequal subset S yields
# noncommuting positive M_S, not a diagonal fake signed sandwich.
for d in (4,6,8,10):
 for m in (3,11,29,61):
  c,s=F(m*m-1,m*m+1),F(2*m,m*m+1)
  full=[];d2=d//2
  for sign in (-1,1):
   for i in range(d):
    v=[F(0)]*d;v[i]=c
    v[(i+d2)%d]=sign*s if i<d2 else -sign*s
    full.append((sign,i,tuple(v)))
  I=sc(0,eye(d))
  for _,_,v in full:I=plus(I,sc(F(1,2),outer(v)))
  req('exact product-frame analogue',I==eye(d))
  for k in range(1,d2+1):
   mg=sc(0,eye(d));ms=mg
   for sign,i,v in full:
    if i<k:
     mg=plus(mg,sc(F(1,2),outer(v)))
     if sign==1:ms=plus(ms,sc(F(1,2),outer(v)))
   req('positive effect diagonal',all(mg[i][j]==0 for i,j in product(range(d),repeat=2) if i!=j))
   diag=[mg[i][i] for i in range(d)]; inds=[i for i,k0 in enumerate(diag) if k0>=F(1,2)]
   q=len(inds); req('rank trace cutoff',q==k and q<=2*tr(mg))
   req('overcomplete frame raw rank higher',sum(bool(a) for a in diag)==2*k>q)
   for sign,i,v in full:
    if i<k:
     miss=sum(v[j]**2 for j in range(d) if j not in inds)
     tail=sum((1-diag[j])*v[j]**2 for j in range(d))
     req('spectral middle projection error',miss>0 and miss<=2*tail)
   E=tuple(tuple(F(i==j and i in inds) for j in range(d)) for i in range(d))
   req('noncommuting survivor effect',mm(E,ms)!=mm(ms,E))
# Weighted cyclic shifts are generally nonnormal. Every singular value of
# D^m is absolute product of m consecutive weights, allowing exact wedge tests.
for d in (4,5,6,8,10):
 for case in range(25):
  weights=[F(R.randrange(1,9),10) for i in range(d)]
  weights[R.randrange(d)]=F(1,10**4)
  for m in range(1,7):
   def sigs(t):return sorted((prod(weights[(i+j)%d] for j in range(t)) for i in range(d)),reverse=True)
   lam=sigs(m)
   for q in range(1,d//2+1):
    kappa=lam[q];n=2*q
    req('exterior logarithmic block upper',prod(lam[:n])<=kappa**(n-q))
    for t in (m,2*m+1,3*m,7*m+2):
     ss=sigs(t)
     req('exterior multiplication power bound',ss[n-1]**2<=kappa**(t//m))
     req('exterior product submultiplicativity',prod(ss[:n])<=prod(lam[:n])**(t//m))
    # Cyclic eigenvalues have common modulus (prod weights)^(1/d).
    # For fixed r, the source margin κ<r^(2m) excludes all d eigenvalues
    # if d>2q, verified entirely rational.
    for r in (F(1,3),F(1,2),F(3,4)):
     if d>2*q and kappa<r**(2*m):
      req('fixed radius algebraic upper',prod(weights)<r**d)
# Negative control: nilpotent shift has d−m unit singular values of D^m
# yet no nonzero algebraic eigenvalues (strictly upper triangular).
for d in range(4,15):
 for m in range(1,d):
  shift=[[F(i+1==j) for j in range(d)] for i in range(d)]
  T=eye(d)
  for _ in range(m):T=mm(shift,T)
  gram=mm(tuple(zip(*T)),T)
  req('nilpotent singular lower no eigen lower',sum(gram[i][i] for i in range(d))==d-m and all(T[i][i]==0 for i in range(d)))
# Bootstrap in original stopped coordinates with varying positive rational L
# and quadratic error; exact arithmetic, no classical map simulation.
for h in range(1,7):
 for word in product((F(3,2),F(2),F(7,3)),repeat=h):
  P=prod(word);rho=F(1,32*h)/P
  for coeff in (F(1,2),F(2)):
   d0=rho;prodj=F(1)
   for L in word:
    d0=L*d0+coeff*d0*d0;prodj*=L
    req('stopped physical displacement bootstrap',d0<=2*rho*prodj)
print('PASS independent exact controls',sum(C.values()),C)
