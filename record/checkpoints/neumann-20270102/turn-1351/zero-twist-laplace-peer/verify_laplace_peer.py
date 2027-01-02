"""Tie-aware schedule intersections and rational exact bilateral transform/adverse parity tests. Seam profiles are synthetic finite inputs solely to the transform algebra."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib,itertools,random,math,json
C=Counter(); A=Counter(); rgen=random.Random(92146)
def ck(s,t,n=1):
 if not t:raise RuntimeError(s)
 C[s]+=n
def wit(s,t):A[s]+=int(t)
f=Path('jan2-signed-residual/native_zero_twist_half_front_positive_laplace_certificate.md');sha='907d3fe2d38258e9b9052fbe0c40cddef6560a00a911f903b58a2ba4208b5419';ck('exact manuscript',hashlib.sha256(f.read_bytes()).hexdigest()==sha)
# True physical date conventions of the source theorem, computed independently as explicit half-open edge sets.
for N in (41,1681,68921):
 for m in set([(5*N+3)//4+((5*N+3)//4)%2,(3*N//2)-(3*N//2)%2,(7*N//4)-(7*N//4)%2]):
  ck('true host clock',m%2==0 and 5*N<=4*m<=7*N);k=m//2
  for d,r in itertools.product(range(1,min(11,max(2,m//100))),range(1,min(13,max(2,m//100)))):
   m1,m2=k+r,m-k+r-d;ck('distinct offsets and no lost shared source dates',d%m!=0 and r<=m2 and k+r<=m)
   dates=range(k,k+r);count=0
   for t in dates:
    ck('named edge is actually in both positive-shore flags with different target labels',0<=t%m<m1 and 0<=(t-k)%m<m2 and t%m!=(k+d+(t-k))%m);count+=1
   ck('usable lower overlap threshold',count==r and count>=r//2);wit('using target starts on both shores drops a true source edge', r>0 and (k-(k+d))%m>=m2)
# Exact rational finite profiles; real and imaginary components from independent seeded integers.
def constructs(dic):
 # h(n) sum of hinges over complex profile; pair before taking the real part explicitly.
 A0={};A1={}
 for d,pr in dic.items():
  for r,(x,y) in pr.items():
   for s,(z,w) in pr.items():
    n=r+s-d;A0[n]=A0.get(n,0)+x*z+y*w;A1[n]=A1.get(n,0)+y*z-x*w
 ck('full Hermitian sum exactly real at each w',all(x==0 for x in A1.values()));return A0
def h(A,n):return sum(max(0,w-n+1)*v for w,v in A.items())
def bilateral(A,q):
 lo=min(A)-2;hi=max(A)+2;x=1/q;co=sum(A.values());finite=sum(q**n*h(A,n) for n in range(lo,hi+1));tail=q**lo*(h(A,lo)*x/(1-x)+co*x/(1-x)**2);return finite+tail
for imax in range(1,9):
 for case in range(12):
  dic={j:{r:(rgen.randrange(-6,7),rgen.randrange(-6,7)) for r in range(-imax,imax+1)} for j in range(1,1+min(5,imax))};A0=constructs(dic)
  for n in range(min(A0)-2,max(A0)+3):
   ck('true discrete second difference selects w=n, not n+1',h(A0,n)-2*h(A0,n+1)+h(A0,n+2)==A0.get(n,0));wit('pointwise hinge can have either sign',h(A0,n)<0)
  for q in (F(6,5),F(4,3),F(3,2),F(7,4)):
   def rhs(q):return sum(q**(-d)*(sum(x*q**r for r,(x,y) in pr.items())**2+sum(y*q**r for r,(x,y) in pr.items())**2) for d,pr in dic.items())
   for z in (q,-q):ck('full signed bilateral transform with exact infinite linear tail',(1-1/z)**2*bilateral(A0,z)==rhs(z));
   ck('complete real transform nonnegative',rhs(q)>=0)
   # Measure only truncated raw thresholds: the negative infinite tail cannot be silently ignored.
   finite=sum(q**n*h(A0,n) for n in range(min(A0),max(A0)+1));wit('dropping entire negative-side continuation changes transform',finite!=bilateral(A0,q))
# At q, cause exact null and exhibit negative even-only or odd-only with integer profiles.
for q in (F(6,5),F(3,2),F(8,7),F(9,8)):
 for d in range(1,7):
  dic={d:{0:(-q.numerator,0),1:(q.denominator,0)}};A0=constructs(dic);H=bilateral(A0,q);Hm=bilateral(A0,-q);ck('one real sampling parameter can miss a nontrivial entire profile',H==0 and max(abs(h(A0,n)) for n in A0)>0);ck('extra real sampling point detects it',bilateral(A0,q+F(1,11))>0);even=(H+Hm)/2;odd=(H-Hm)/2;ck('one parity produces strictly negative result',even<0 if d%2 else odd<0);wit('even parity alone can reverse sign',even<0);wit('odd parity alone can reverse sign',odd<0)
# Neglect of positive-r tail would invalidate a polynomial conditioned line-of-observation bound. A single high r pair has hinge growing only linearly at the origin yet exponential q^w transform.
for r in (16,32,64,128):
 d=1;q=F(5,4);A0=constructs({d:{r:(1,0)}});ck('uncontrolled outer mode is exponentially amplified',(1-1/q)**2*bilateral(A0,q)==q**(2*r-d));wit('bare finite-box polynomial coefficient cap insufficient',q**(2*r-d)>r**3)
for s,v in A.items():ck('adverse active '+s,v>0)
print(json.dumps({'canonical':sha,'total':sum(C.values()),'checks':dict(C),'adverse':dict(A),'scope':'Physical calendar bookkeeping at three small true levels and exact integer/rational harmonic algebra; synthetic profiles only for component checks. Does not determine any physical a_N,d(r), asymptotic E_N or original J2.'},sort_keys=True,indent=2))
