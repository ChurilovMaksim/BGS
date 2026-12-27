if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product,combinations
from math import gcd,lcm,isqrt,factorial,comb
def mm(a,b):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def mmod(a,p):return tuple(tuple(x%p for x in row) for row in a)
S=((3,4),(2,3));C=((3,2),(4,3));I=((1,0),(0,1))
def order(N):
 a=I;r=0
 while True:
  r+=1;a=mmod(mm(a,S),N)
  if a==I:return r
def rcoef(k):return {0:F(1),1:F(1,2),7:F(-1,2),6:F(-1,4),8:F(-1,4)}.get(abs(k),F(0))
def coeff(k,l):
 if l==0:return (rcoef(k)/10+F(abs(k)==7,2)-F(k==0,10),-(rcoef(k-1)-rcoef(k+1))/200)
 return (rcoef(k)*F(-3,1000),rcoef(k)*F(-4*l,1000))
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def norm(a):return sum(x*x for x in a)
modes={(k,l):coeff(k,l) for k in range(-9,10) for l in (-1,0,1) if coeff(k,l)!=(0,0)}
assert len(modes)==32
sigma=sum(norm(x) for x in modes.values());assert sigma==F(66033,160000)
B=sum(F(isqrt(v.numerator*v.denominator)+1,v.denominator) for v in map(norm,modes.values()))
assert B==F(184981,160000)
# Exact uniform overlap scan from independent Fourier coefficient formula.
u,v=1,0;cnt=0
for n in range(1,42):
 u,v=u+2*v,u+v
 if n<5 or n%2==0:continue
 mp=I
 for r in range(1,n):
  mp=mmod(mm(mp,C),u)
  total=(F(0),F(0));hits=0
  for z,cz in modes.items():
   wz=tuple(-sum(x*y for x,y in zip(row,z))%u for row in mp)
   for w,cw in modes.items():
    if tuple(x%u for x in w)==wz:total=add(total,cmul(cw,cz));hits+=1
  expected=F(-7,2000000) if r in (1,n-1) else F(0)
  assert total==(expected,0)
  assert hits==(2 if r in (1,n-1) else 0)
  cnt+=1
print("exact Pell overlap lags",cnt)
# Exact symplectic annihilator and trace closure preimage phase checks,
# independent finite group character sums via residue orthogonality.
cnt=0
for N in range(3,32,2):
 G=list(product(range(N),repeat=2));A=I
 for m in range(1,9):
  A=mmod(mm(A,S),N)
  def act(w):return tuple(sum(x*y for x,y in zip(row,w))%N for row in A)
  def sub(w,z):return tuple((x-y)%N for x,y in zip(w,z))
  def omega(w,z):return (w[0]*z[1]-w[1]*z[0])%N
  K=[w for w in G if act(w)==w]
  image=defaultdict(set)
  for w in G:image[sub(w,act(w))].add(omega(w,act(w))*pow(2,-1,N)%N)
  assert all(len(v)==1 for v in image.values())
  orth={v for v in G if all(omega(v,k)==0 for k in K)}
  assert set(image)==orth and len(K)*len(orth)==N*N
  cnt+=1
print("exact modular trace-closure annihilator and phase checks",cnt)
# Fold exact symbol and symmetry defect; displacement (ell,k) converted
# using frequency-first C and reflection for momentum reversal.
def fold(entries,N):
 out=defaultdict(lambda:(F(0),F(0)))
 for v,c in entries:out[tuple(x%N for x in v)]=add(out[tuple(x%N for x in v)],c)
 return {k:v for k,v in out.items() if v!=(0,0)}
def dist(a,b):
 return sum(norm(add(a.get(k,(0,0)),tuple(-x for x in b.get(k,(0,0))))) for k in a.keys()|b.keys())
for N in range(3,102,2):
 f=fold(modes.items(),N)
 parity=fold((((-k,-l),c) for (k,l),c in modes.items()),N)
 # position conjugation T(a,b)->T(a,-b), coefficient conjugated
 conj=fold((((-k,l),(c[0],-c[1])) for (k,l),c in modes.items()),N)
 rev=fold((((3*k-2*l,-4*k+3*l),c) for (k,l),c in modes.items()),N)
 pdef=dist(f,parity);rdef=dist(conj,rev)
 assert (pdef==0)==(rdef==0)==(N==7)
 if N==7:assert f=={(0,0):(F(9,10),0)}
 if N>=19:assert pdef==F(663,1000000)
 if N>=79:assert rdef==F(66031,80000)
for p,m,target in [(3,4,F(-1184949,80000)),(5,6,F(-79239,1280)),(7,3,F(-181251,160000)),(41,5,F(-111001473,32000))]:
 assert order(p)==m
 z=sum(norm(c) for v,c in modes.items() if all(x%p==0 for x in v))
 assert -m*(sigma-z)*p*p==target
print("symbol folds, symmetry defects, revival coefficients",50,4)
# Exact phasor moments and complete quartic Bessel-exponential differences
def sums(A,B,p):return Counter(((a[0]+b[0])%p,(a[1]+b[1])%p) for a in A for b in B)
def neg(A,p):return [((-a)%p,(-b)%p) for a,b in A]
def inner(A,B):return sum(x*B[k] for k,x in A.items())
for p in (5,7,11,31,41,47):
 m=order(p);A=I;rows=[]
 for j in range(m):rows.append(A[0]);A=mmod(mm(A,S),p)
 assert len(set(rows))==m
 T={k:[((k*a)%p,(k*b)%p) for a,b in rows] for k in range(1,10) if k%p and (k,0) in modes}
 def q4(k,l):
  a,b=T[k],T[l]
  return sum(v*v for v in sums(a,b,p).values())
 def pair(k,l):
  a,b=T[k],T[l]
  return sum(x==y for x in a for y in b),sum(x==y for x in a for y in neg(b,p))
 excess=q4(1,1)-(2*m*m-m);same,opposite=pair(1,1)
 d4=F(excess-m+opposite**2,2)*norm(modes[1,0])**2
 full=sum(F(q4(k,k)-2*m*m+pair(k,k)[1]**2,2)*norm(modes[k,0])**2 for k in T)
 for k,l in combinations(T,2):
  same,opp=pair(k,l)
  full+=2*norm(modes[k,0])*norm(modes[l,0])*(q4(k,l)-m*m+same**2+opp**2)
 print("quartic p,m,excess,E(V^2),single c4 factor,full gap",p,m,excess,opposite,F(excess-m+opposite**2,2),full)
 if p==7:assert excess==0 and opposite==0 and d4<0
# Independent rational enclosure of the pure Abel statistic using exact kernel
# sizes, divisor expansion, and e^z Taylor interval. No float thresholds.
def kernel(A,N):
 b=[[(A[i][j]-int(i==j))%N for j in range(2)] for i in range(2)]
 g=gcd(*[x for row in b for x in row])
 if not g:return N*N
 det=abs(b[0][0]*b[1][1]-b[0][1]*b[1][0])
 return gcd(g,N)*gcd(det//g,N)
high=low=0
for N in range(3,302,2):
 t=order(N);divs=[d for d in range(1,t+1) if t%d==0];A=I;vals={}
 for d in range(1,t+1):
  A=mmod(mm(A,S),N)
  if d in divs:vals[d]=kernel(A,N)
 coeffs={}
 for d in divs:
  coeffs[d]=F(vals[d],N*N)-sum(v for e,v in coeffs.items() if d%e==0)
  assert coeffs[d]>=0
 lo=hi=F(0)
 for d,k in coeffs.items():
  z=F(2*d,N);p=sum(z**j/factorial(j) for j in range(25))
  assert z<26
  q=p+(z**25/factorial(25))/(1-z/26)
  lo+=k/(q-1);hi+=k/(p-1)
 assert lo>F(3,4) or hi<F(5,7),(N,lo,hi)
 high+=lo>F(3,4);low+=hi<F(5,7)
print("pure Abel rigorous rational interval moduli, high/low",high,low)
# Explicit tail and kick constants independently recomputed.
def Rlo(z):
 return 1/(sum(z**j/factorial(j) for j in range(4))+(z**4/24)/(1-z/5)-1)
def upper(p,q,x,replace=False):
 k=lambda r:F(r*(r+1),r*r+r+1)
 return (1+F(1,p))*(1+F(1,q))/x-F(1,2)+x*k(p)*(1 if replace else k(q))/12
cases=[(3,5,F(8,5),F(499,806)),(3,13,F(56,39),F(8705,14274)),(5,13,F(84,65),F(2283,3782)),(11,13,F(168,143),F(1383,2318)),(23,37,F(836,851),F(11512715,17117562))]
for p,q,x,target in cases:assert upper(p,q,x)==target<F(5,7)
for p,tp,q0 in [(3,4,23),(5,6,19),(11,12,17),(13,14,17),(19,20,23),(23,22,50)]:
 for q in range(q0,q0+500):
  assert upper(p,q,F(tp*(q-1),p*q),True)<F(5,7)
for q in range(13,40):
 alpha=F(6*(q+1),7*q);g=F(2*(q+1),7*q)
 val=(1-F(1,q*q))*(F(48,49)*Rlo(alpha)+F(1,49)*Rlo(g))+F(1,q*q)*(F(48,49)*Rlo(alpha/q)+F(1,49)*Rlo(g/q))
 assert val>F(82,105)
assert F(48,49)*Rlo(F(12,13))+F(1,49)*Rlo(F(12,91))>F(82,105)
assert F(383,441)*Rlo(F(8,7))+F(1,49)*Rlo(F(8,49))+F(1,9)*Rlo(F(2,7))>F(82,105)
assert F(24,25)*Rlo(F(56,65))+F(1,25)*Rlo(F(56,325))>F(82,105)
def defect(s):return B*s**4/(2*(s-2)*(10**80-B*s))
assert defect(2*10**26)<Rlo(F(81,100))-F(3,4)
print("ceiling majorants, inert rows and kick endpoint exact",5,3000,27)
# Direct occupation sums with cyclotomic reduction incl composite N.
import sympy as sp
x=sp.Symbol('x');cnt=0
for N in (3,5,7,9,11,15):
 for m in range(1,5):
  counts=defaultdict(Counter)
  for word in product(range(N),repeat=m):
   occ=tuple(sorted(word))
   ph=sum((-pow(8,-1,N)*(3*a*a-2*a*b+3*b*b)) for a,b in zip(word,word[1:]+word[:1]))%N
   counts[occ][ph]+=1
  c=Counter()
  for bucket in counts.values():
   for a,va in bucket.items():
    for b,vb in bucket.items():c[(a-b)%N]+=va*vb
  pol=sp.rem(sum(v*x**k for k,v in c.items()),sp.cyclotomic_poly(N,x),x)
  if m<=3:
   target=[None,N,N*(2*N-1),N*(6*N*N-9*N+4)][m]
   assert pol==target
  assert all(kernel(A,N)>=1 for A in [S])
  cnt+=1
print("exact occupation polynomial evaluations",cnt)
# Kloosterman fourth moment count without numerical phases.
for p in (3,5,7,11,13,17,19,31,41,47):
 a=Counter(((x+y)%p,(pow(x,-1,p)+pow(y,-1,p))%p) for x in range(1,p) for y in range(1,p))
 assert sum(v*v for v in a.values())==3*(p-1)*(p-2)
print("exact Kloosterman quadruple censuses",10)
