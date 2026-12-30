"""Finite peer check of b225/c3d. Exact two-coordinate raw geometry and affine torsors; no unknown group or parameter as input."""
from collections import Counter
import json,itertools,random,math
from fractions import Fraction as F
C=Counter();rng=random.Random(412046)
def ck(k,p,n=1):
 if not p:raise AssertionError(k)
 C[k]+=n
raw=[(s*x,0) for x in (1,2,5,6,7,8,9) for s in (-1,1)]+[(x,y) for y in (-1,1) for x in (-8,-7,-6,-1,0,1,6,7,8)]
def t(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
def ti(v):return(3*v[0]-2*v[1],-4*v[0]+3*v[1])
def red(v,n):return (v[0]%n,v[1]%n)
def dotdet(u,v):return u[0]*v[1]-u[1]*v[0]
def detB(v):return 2*v[0]**2-v[1]**2
def mat(A,B):a,b,c,d=A;e,f,g,h=B;return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def pw(A,n):
 ans=(1,0,0,1)
 while n:
  if n&1:ans=mat(ans,A)
  n//=2;A=mat(A,A)
 return ans
def mv(A,u):a,b,c,d=A;x,y=u;return(a*x+b*y,c*x+d*y)
def inv(A):a,b,c,d=A;D=a*d-b*c;return(F(d,D),F(-b,D),F(-c,D),F(a,D))
T=(3,2,4,3);L=(3,-4,-2,3);I=(1,0,0,1)
def minus(u,v):return tuple(a-b for a,b in zip(u,v))
def plus(u,v):return tuple(a+b for a,b in zip(u,v))
def scale(a,v):return tuple(a*x for x in v)
def j(v):return(-v[1],v[0])
def mod1(x):return x%1
pairs=[]
for d in raw:
 ck('all-true-dictionary-invariant-nonzero-unit-norm',0<abs(detB(d))<=162 and detB(d)%41 and detB(t(d))==detB(d))
 u=d
 for k in range(5):
  for e in raw:
   if red(u,41)==red(e,41) and detB(d)==detB(e):pairs.append((d,e,k))
  u=t(u)
special=[((-1,-1),(-1,1),4),((-1,1),(-1,-1),1),((1,-1),(1,1),1),((1,1),(1,-1),4)]
ck('full-36-triples-not-a-compare-with-different-norm',set(pairs)==set(special+[(d,d,0) for d in raw]),36)
for d,e,k in pairs:
 ck('each-dictionary-orbit-match-is-literal-integral',e==(d if k==0 else t(d) if k==1 else ti(d)))
# Explicit all centered six-state orbit witnesses on a full finite torus. This checks dynamics duration, not a cryptographic order-finding routine.
for N in (3,5,9,17,41,83):
 B=2*math.ceil(math.log(10*N,5))+3
 for i in range(-N//2+1,(N+1)//2):
  for l in range(-N//2+1,(N+1)//2):
   if i==0 and l==0:continue
   v=(i,l);found=False
   for jj in range(B):
    if max(min(x%N,(-x)%N) for x in v)*16>=N:found=True;break
    v=red(t(v),N)
   ck('positive-grid-flight-witness-in-the-entire-known-finite-square',found)
# Direct determinant polarization at actual forcing and every representative of the finite radical for a small native clock.
for m,n in ((2,1),(3,1),(4,1),(5,1),(6,2)):
 N=41**n;lm=pw(L,m);tm=pw(T,m);li=inv(lm);A=minus(lm,I);Ai=inv(A);B=minus(I,lm);Bi=inv(B);Tinv=inv(minus(I,tm))
 words=([[(0,(1,0)),(1,(0,1))],[(0,(0,1)),(0,(0,-1))]] if m!=5 else [[(0,(0,1)),(0,(0,-1))],[(0,(1,-1)),(1,(-1,-1))],[(0,(6,0))]])
 for ev in words:
  f=(0,0)
  for g,d in ev:f=plus(f,mv(pw(T,m-1-g),d))
  a=j(f);y=mv(Tinv,f);jj=j(y);ck('exact-symplectic-transformed-periodic-forced-lift',jj==mv(Bi,a))
  if n==1: hh=[(x,z) for x in range(N) for z in range(N) if red(minus(mv(tm,(x,z)),f),(N))==red((x,z),N)]
  else: hh=[(x,z) for x in range(11) for z in range(11) if red(minus(mv(tm,(x,z)),f),N)==(x,z)]
  if not hh:continue
  # The torus fiber and all fixed-plane test roots are exact fractions. Sample all lifts in <=41 cases, else a full stride subset.
  for h in hh[::max(1,len(hh)//31)]:
   v=scale(F(1,N),j(plus(y,h)));ck('periodic-reconstruction-from-admissible-carrier',all(x.denominator==1 for x in minus(mv(lm,v),v)))
   for z in ((1,0),(0,1),(2,-3),(-7,1)):
    X=mv(Ai,z);a1=N*dotdet(z,v);a2=dotdet(X,mv(li,a));ck('true-weyl-translation-versus-bare-polarization-on-return-roots',mod1(a1)==mod1(a2))
# Exact fixed-characteristic quadratic identity at arbitrary exponents, including colliding and repeated authentic letters.
# Represent the doubled real eigenforms by Q[sqrt2] as integer pairs. Rational 2 denominators cancel homogeneously.
def U(x):return(2*x[0],x[1])
def ac(v):return(v[0],-v[1])
def am(x,y):return(x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def lpow(s):return (pw(T,abs(s))[0],(1 if s>=0 else -1)*pw(T,abs(s))[1])
def normA(x):return am(x,ac(x))
for _ in range(5400):
 d,e,f=(rng.choice(raw) for k in range(3));u,v,w=map(U,(d,e,f));h=rng.randrange(18);z=lpow(h)
 P2=am(ac(u),v);P1=minus(plus(normA(u),normA(v)),normA(w));P0=am(u,ac(v));P=plus(plus(am(P2,am(z,z)),am(P1,z)),P0)
 ref=am(z,minus(normA(plus(u,am(z,v))),normA(w)))
 ck('full-moving-three-letter-eliminated-polynomial-independent-norm',P==ref and normA(P0)[0]%41 and normA(P2)[0]%41)
# Search a small explicit calendar only, deliberately retaining false modular coincidences at level one.
vals=Counter()
for n in (1,2,3):
 N=41**n;idx={red(d,N):d for d in raw}
 for x,y in itertools.product(raw,repeat=2):
  a=x
  for i in range(8):
   b=y
   for j0 in range(8):
    u=minus((0,0),plus(a,b));z=idx.get(red(u,N))
    if z is not None:vals['all']+=1;vals['nonliteral']+=int(u!=z)
    b=t(b)
   a=t(a)
 if n==1:ck('finite-mod41-counterexamples-must-not-be-asserted-already-erased',vals['nonliteral']>0)
# Cyclic number-of-surviving-clusters threshold incl boundary 5/7 and first failure 6/8.
for minsz,k in [(3,5),(4,7),(3,6),(4,8)]:
 mx=0
 for bits in itertools.product((0,1),repeat=k-1):
  sizes=[1]
  for b in bits:
   if b:sizes.append(1)
   else:sizes[-1]+=1
  mx=max(mx,sum(q>=minsz for q in sizes))
 ck('all-occupied-calendar-compositions-and-first-endpoint-failure',mx==k//minsz)
print(json.dumps({'counts':C,'total':sum(C.values()),'native_triple_small_calendar_tallies':vals,'seed':412046,'boundary':'fixed arithmetic, actual torus and true source interfaces; no finite numerical verification of Yu asymptotic or true large-m affinity'},sort_keys=True,indent=2))
