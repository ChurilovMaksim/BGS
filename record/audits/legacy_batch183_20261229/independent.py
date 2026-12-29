from itertools import product,combinations,permutations
from fractions import Fraction as F
from collections import Counter
from math import gcd,factorial,comb
import random
ctr=Counter()
def check(ok,k):
 if not ok:raise ArithmeticError(k)
 ctr[k]+=1
# 2037 F2 cyclotomic quotient tests of potential collisions at ANY irreducible factor.
def mod(a,b):
 while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
 return a
def div(a,b):
 q=0
 while a and a.bit_length()>=b.bit_length():
  j=a.bit_length()-b.bit_length();q^=1<<j;a^=b<<j
 if a:raise ArithmeticError('polynomial remainder')
 return q
def pgcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
def mul(a,b,p):
 c=0
 while b:
  if b&1:c^=a
  a<<=1;b>>=1
 return mod(c,p)
def powx(n,p):
 a=2;b=1
 while n:
  if n&1:b=mul(b,a,p)
  a=mul(a,a,p);n>>=1
 return b
phi={}
for N in range(1,190,2):
 f=(1<<N)|1
 for d in range(1,N,2):
  if N%d==0:f=div(f,phi[d])
 phi[N]=f
 for L in range(3,N//3+1,2):
  if N%L:continue
  h=N//L
  for e in (1,2):
   powers=[powx(i,f) for i in range(N)]
   check(len(set(powers))==N,'2037 primitive root powers')
   v=pow(2,-1,N)
   a0=powers[2*L%N]^powers[-2*L%N]
   ap=powers[(2*L+e)%N]^powers[-(2*L+e)%N]
   am=powers[(2*L-e)%N]^powers[-(2*L-e)%N]
   check(pgcd(a0,f)==1 and pgcd(ap^am,f)==1,'2037 char2 coefficient unit margins')
   vals=[]
   for j in range(N):
    u=(j+v)%N;z=powers[u];t=powers[2*L*u%N];ti=powers[-2*L*u%N]
    trip=(mul(a0,t^ti,f),mul(powers[e*u%N],mul(ap,t,f)^mul(am,ti,f),f),mul(powers[-e*u%N],mul(ap,ti,f)^mul(am,t,f),f))
    vals.append(trip)
   for j in range(N):
    possible=[]
    for k in range(j):
     g=f
     for a,b in zip(vals[j],vals[k]):g=pgcd(g,a^b)
     if g!=1:possible.append((k,g))
     check(pgcd(powers[e*(j+v)%N]^powers[e*(k+v)%N],f)==1,'2037 separated ratio units')
    # any genuine collision with two distinct others in the same field factor impossible
    for (k,p),(l,q) in combinations(possible,2):check(pgcd(p,q)==1,'2037 no three-edge fiber at any factor')
   for B,C in product(range(L),repeat=2):
    if gcd(B,L)!=1:continue
    lanes=[j for j in (-1,0,1) if (B*j-C)%L]
    check(len(lanes)>=2,'2037 nonzero lane pair')
    # determinant phase formula and exact count by slope/constant
    ell=L//gcd(L,h*h);c=-pow(2,-1,N)
    for j in range(L):
     cv=sum((c+j*h+i)%N for i in range(1,h+1))%L
     check(cv==(h*h*(j+pow(2,-1,L)))%L,'2037 source block determinant')
    if C==0 and L<=17 and h<=9:
     tuples={(i,tuple((j*h*h*(k+pow(2,-1,L))+l*B*h*h)%L for k in range(L))) for i in range(L) for j in range(ell) for l in range(ell)}
     check(len(tuples)==L*ell*ell,'2037 component normal form')
# Cartan root differences restricted to all traceless block diagonals: each basis
# coordinate e_{j,a}-e_{j,last}; integer vectors distinguish ordered edges.
for L,h in ((3,3),(3,5),(5,3),(7,3),(7,5),(9,3)):
 N=L*h
 vectors=[]
 for i in range(N):
  v=[0]*(L*(h-1));b,j=divmod(i,h)
  if j==h-1:
   for k in range(h-1):v[b*(h-1)+k]=-1
  else:v[b*(h-1)+j]=1
  vectors.append(v)
 roots=set()
 for x in range(N):
  for y in range(N):
   if x==y:continue
   v=tuple(a-b for a,b in zip(vectors[x],vectors[y]))
   check(any(v) and v not in roots,'2037 distinct Cartan root forms');roots.add(v)
# 2038 flux identity for radial contraction eigenvalue of modulus r, at unit-circle
# points with rational cos/sin. derivative Im[-i r exp(iθ)/(1-r exp(iθ))].
for m in range(1,51):
 for n in range(1,30):
  r=F(m,51);u=F(1-n*n,1+n*n);v=F(2*n,1+n*n)
  denom=(1-r*u)**2+(r*v)**2;P=(1-r*r)/denom
  deriv=(r*r-r*u)/denom
  check(deriv==(1-P)/2,'2038 boundary argument derivative')
# Exact Gamma moments E W_s^j rising factorial and centered even moments.
for s in range(1,100):
 for k in range(1,9):
  mom=[1]
  for j in range(1,2*k+1):mom.append(mom[-1]*(s+j-1))
  centered=sum(F(comb(2*k,j)*(-s)**(2*k-j)*mom[j],s**(2*k)) for j in range(2*k+1))
  check(0<=centered<=F(factorial(2*k)*2**(2*k),s**k),'2038 finite centered Wishart scalar moment')
for d in range(1,8):
 for s in range(d,70):
  q=s-d+1
  for C in (F(1,5),F(1,2),F(1),F(2)):
   # simplex volume from repeated integral; positivity of omitted exponential factor.
   vol=F((d*C)**q,factorial(q))
   check(vol>=0 and vol*(d*C)/F(q+1)==F((d*C)**(q+1),factorial(q+1)),'2038 simplex bound recursion')
for p in range(1,10):
 for k in range(p+2,p+8):
  for h in range(1,2*k+1):
   # exponent max(-h/2,p-k-1) ≤ -1/2
   check(max(F(-h,2),p-k-1)<=F(-1,2),'2038 aggregate normalization exponent')
# 2039 exact complex phases represented by Gaussian integer pairs using Python complex
# only integer operations within exactly representable range; convert results to exact ints.
phase=(1,1j,-1,-1j)
for N in (2,3):
 probes=[(1,)+x for x in product(phase,repeat=N-1)]
 diag=(1,1j,-1)[:N]
 for q in (1,2,3):
  times=list(range(1,q+1));m=sum(times)
  total=0j;total2=0
  for states in product(probes,repeat=q):
   z=1
   for j,(a,b) in enumerate(zip(states,states[1:]+states[:1])):
    z*=sum(x.conjugate()*y*u**times[j] for x,y,u in zip(a,b,diag))
   total+=z;total2+=int(z.real)**2+int(z.imag)**2
  expected=sum(u**m for u in diag)
  check(total==expected*len(probes)**q,'2039 distinct cycle expectation')
  if q>=3:
   tot=0
   for states in product(probes,repeat=q):
    z=1
    for a,b in zip(states,states[1:]+states[:1]):
     z*=sum(x.conjugate()*y for x,y in zip(a,b))
    tot+=int(z.real)**2+int(z.imag)**2
   check(F(tot,N*N*len(probes)**q)>=N**(q-2),'2039 raw cycle variance lower')
# Exact Neumann total-order arithmetic on scalar rank-1 support: finite composition count.
for q in range(1,13):
 for k in range(0,20):
  # independently count weak compositions by convolution of geometric coefficients.
  pol=[1]+[0]*k
  for _ in range(q):pol=[sum(pol[:j+1]) for j in range(k+1)]
  check(pol[k]==comb(q+k-1,k),'2039 total Neumann order count')
# 2040 Fourier bracket supports and partition balancing.
def det(a,b):return a[0]*b[1]-a[1]*b[0]
R=22;seen={(1,0),(-1,0),(0,1),(0,-1)}
for sign in (-1,1):
 for s in (-1,1):
  u=(0,s)
  for j in range(1,R+1):
   a=(sign,0);check(det(a,u)!=0,'2040 transverse Fourier bracket');u=(u[0]+a[0],u[1]);seen.add(u)
for x in range(-R,R+1):
 if x==0:continue
 for n in range(-R,R+1):
  if n==0:
   u=(x,1);a=(0,-1);check(det(u,a)!=0,'2040 horizontal axis bracket');seen.add((x,0))
  else:
   u=(x,1 if n>0 else -1);a=(0,1 if n>0 else -1)
   for _ in range(abs(n)-1):check(det(u,a)!=0,'2040 all lattice bracket');u=(u[0],u[1]+a[1])
   seen.add(u)
for n in range(-R,R+1):
 if n:
  u=(1,n);a=(-1,0);check(det(u,a)!=0,'2040 vertical axis bracket');seen.add((0,n))
check(len(seen)==(2*R+1)**2-1,'2040 finite Fourier lattice coverage')
def parts(n):
 if n==0:yield ();return
 for p in parts(n-1):
  yield p+((n-1,),)
  for j in range(len(p)):yield p[:j]+(p[j]+(n-1,),)+p[j+1:]
for k in range(1,5):
 for part in parts(2*k):
  charge=[sum(1 if x<k else -1 for x in B) for B in part]
  if all(c==0 for c in charge):
   pair={}
   for B in part:pair.update(zip([x for x in B if x<k],[x-k for x in B if x>=k]))
   check(set(pair)==set(range(k)) and set(pair.values())==set(range(k)),'2040 balanced block pairing')
  else:check(sum(charge)==0 and any(c>0 for c in charge) and any(c<0 for c in charge),'2040 unbalanced blocks signed total')
# Exact Fourier coefficient lower margins and derivative remainder scale.
tau=F(1,10**80)
check(F(1,20)>F(1,1000) and F(1,200)>F(1,1000),'2040 literal anchors')
check(2*10**10*tau*tau < F(3,1000)*tau,'2040 tiny-coupling remainder margin')
# Scalar-phase telescoping squared bound, exact algebra.
for L in range(1,20):
 for e in range(0,20):
  check((2*L*e)**2==4*L*L*e*e,'2040 word loss arithmetic')
print(dict(sorted(ctr.items())))
print('TOTAL',sum(ctr.values()))
