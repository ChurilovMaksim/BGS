#!/usr/bin/env python3
"""Independent exact tests of TRACE1876--1879 algebra/finite interfaces, not native limits."""
from fractions import Fraction as Q
from collections import Counter,defaultdict,deque
from itertools import product,combinations,permutations
from random import Random
from math import gcd, factorial
import argparse,json
p=argparse.ArgumentParser()
for k in ('wrong-fold','wrong-floor','wrong-mean','wrong-lacunary','wrong-kernel','wrong-wick'):p.add_argument('--'+k,action='store_true')
a=p.parse_args();checks=Counter()
def ck(t,k):
 if not t:raise ArithmeticError(k)
 checks[k]+=1
A=(3,-4,-2,3);I=(1,0,0,1)
def mm(A,B):return tuple(sum(A[2*i+s]*B[2*s+j] for s in range(2)) for i in range(2) for j in range(2))
def mv(A,x):return A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1]
def power(A,m):
 B=I
 for _ in range(m):B=mm(A,B)
 return B
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mod(a,n):return tuple(x%n for x in a)
def det(A):return A[0]*A[3]-A[1]*A[2]
def adj(A):return A[3],-A[1],-A[2],A[0]
def group(A,m):
 H=sub(power(A,m),I);D=abs(det(H));C=adj(H);gs=[mod((C[0],C[2]),D),mod((C[1],C[3]),D)];z={(0,0)};q=deque(z)
 while q:
  u=q.popleft()
  for v in gs:
   x=mod(add(u,v),D)
   if x not in z:z.add(x);q.append(x)
 ck(len(z)==D,'periodic lattice cardinality')
 return D,z
def center(x,D):return tuple(t-D if 2*t>=D else t for t in x)
def word(A,x,D,m):
 out=[]
 for j in range(m):
  y=mod(mv(A,x),D);n=sub(center(y,D),mv(A,center(x,D)));ck(all(t%D==0 for t in n),'integer seam word');out.append(tuple(t//D for t in n));x=y
 return tuple(out)
def fold(A,x,D,m,g):
 y=(0,0)
 for j in range(0,m,g):y=mod(add(y,mv(power(A,j),x)),D)
 return y
def rank(cols):
 # integer scalar columns in 2-dimensional codomain
 if all(x==(0,0) for x in cols):return 0
 return 2 if any(x[0]*y[1]!=x[1]*y[0] for x,y in combinations(cols,2)) else 1
rng=Random(18761879)
# Exact kernel/image equality and folded rank count: three cat varieties incl reversing negative eigenvalues.
for AA in (A,(2,1,1,1),(-2,-1,-1,-1)):
 for m in range(1,5):
  D,S=group(AA,m);words={x:word(AA,x,D,m) for x in sorted(S)}
  ck(len(set(words.values()))==len(S),'cyclic word uniqueness')
  masks={x:sum(1<<j for j,n in enumerate(w) if n!=(0,0)) for x,w in words.items()}
  data={E:[x for x in S if not masks[x]&~E] for E in range(1<<m)}
  ck(data[0]==[(0,0)],'zero support has only zero')
  for g in range(1,m+1):
   if m%g:continue
   P={x:fold(AA,x,D,m,g) for x in S}
   if a.wrong_fold:P[(0,0)]=(1%D,0)
   Gg={x for x in S if mod(mv(power(AA,g),x),D)==x}
   ck(set(P.values())==Gg,'fold surjectivity onto divisor fixed group')
   kernel={x for x in S if P[x]==(0,0)}
   ck(all(mod(mv(power(AA,g),z),D)==z for z in P.values()),'fold in smaller group')
   for j in range(1,m):
    if gcd(j,m)!=g:continue
    image={mod(mv(sub(power(AA,j),I),x),D) for x in S}
    ck(image==kernel,'image equals folded kernel')
   for E,F in product(range(1<<m),repeat=2):
    ce,cf=Counter(P[x] for x in data[E]),Counter(P[y] for y in data[F])
    exact=sum(n*cf[x] for x,n in ce.items());ck(exact>=1,'homogeneous fiber nonempty')
    foldbits={j%g for j in range(m) if (E|F)>>j&1}
    d=E.bit_count()+F.bit_count()-len(foldbits)
    ck(d>=0,'rank loss nonnegative')
    if E==F==(1<<m)-1:ck(exact*len(Gg)==D*D,'full support exact pair count')
    if E==F==0:ck(exact==1,'empty support pair count')
   # Exact rank schedule arithmetic with three columns, and invariance by simultaneous rotation.
   M=[(1,0),(1,1),(0,2)]
   for _ in range(36):
    es=[rng.randrange(1<<m) for j in M]
    active=[{t%g for t in range(m) if E>>t&1} for E in es]
    ranks=sum(rank([c for c,act in zip(M,active) if j in act]) for j in range(g))
    D0=sum(E.bit_count() for E in es)-ranks;ck(D0>=0,'multicolumn folded rank loss nonnegative')
    rs=[((E<<1)|(E>>(m-1)))&((1<<m)-1) for E in es]
    act2=[{t%g for t in range(m) if E>>t&1} for E in rs]
    ck(ranks==sum(rank([c for c,act in zip(M,act2) if j in act]) for j in range(g)),'folded rank rotation invariant')
# Counterexample to subtracting arbitrary centered support sets:
# actual m=2, denominator 32, E={edge0}; the difference gains edge1.
D,S=group(A,2);x=(24,8);y=(8,24);z=mod(sub(x,y),D)
ck(x in S and y in S and z in S,'seam counterexample actual points')
ck(word(A,x,D,2)[1]==(0,0) and word(A,y,D,2)[1]==(0,0) and word(A,z,D,2)[1]!=(0,0),'arbitrary support subtraction fails at seam')
# Two nontrivial disjoint small-packet families at m=6; verify literal
# small endpoint lifts, injective packet sums and support-stable differences.
D,S=group(A,6);rho=Q(1,10);W=[]
for E in ({0,1,2},{4,5}):
 need={t for j in range(6) if j not in E for t in (j,(j+1)%6)}
 mats={t:power(A,t) for t in need};X=[]
 for x in sorted(S):
  if all(max(abs(v) for v in center(mod(mv(P,x),D),D))<=rho*D for t,P in mats.items()):
   wd=word(A,x,D,6)
   if all(wd[j]==(0,0) for j in range(6) if j not in E):X.append(x)
 W.append(X)
ck([len(x) for x in W]==[13,3],'actual nontrivial small packet family sizes')
Y={mod(add(x,y),D) for x,y in product(*W)}
ck(len(Y)==39,'small packet injectivity')
for x,y in product(Y,repeat=2):
 z=mod(sub(x,y),D)
 ck(word(A,z,D,6)[3]==(0,0),'small packet difference retains complement')
# Actual-weight assignment lemma finite algebra: rational axis
# quadrature variant of the continuous phase/sign selection.
for _ in range(40):
 J=[rng.sample(range(3),rng.randrange(1,4)) for j in range(5)]
 weights=[(rng.randrange(-6,7),rng.randrange(-6,7)) for j in J]
 v=0
 for signs in product((-1,1),repeat=3):
  for axis in ((1,0),(-1,0),(0,1),(0,-1)):
   score=[max(signs[l]*(z[0]*axis[0]+z[1]*axis[1]) for l in ls) for z,ls in zip(weights,J)]
   v+=sum(score)
 expected=sum((1-Q(2,2**len(ls)))*Q(abs(z[0])+abs(z[1]),2) for z,ls in zip(weights,J))
 ck(Q(v,32)==expected,'finite sign assignment exact average')
 ck(expected>=sum(Q(abs(z[0])+abs(z[1]),4) for z,ls in zip(weights,J) if len(ls)>=2),'assignment lower from multi-label weights')
# Repeated schedules, multi-arc obstruction exact count exponents and example.
for k in (2,3,5,7):
 for g in (11,23,41,89):
  m=k*g
  for u in range(1,g):
   E={v*g+j for v in range(k) for j in range(u)}
   ck(len(E)==k*u and len({j%g for j in E})==u,'repeated schedule folded size')
   ck(g+2*len(E)-len({j%g for j in E})==g+(2*k-1)*u,'distinct-label exponent identity')
for pp in (101,127,257,1009):
 m=2*pp; E=set(range(int(Q('.22')*m)))|set(range(int(Q('.30')*m),int(Q('.52')*m)))
 ck(abs(Q(len(E),m)-Q('.44'))<=Q(3,m),'example active size')
 f={j%pp for j in E};ck(abs(Q(len(f),m)-Q('.42'))<=Q(4,m),'example folded size')
 ck(Q(pp+2*len(E)-len(f),m)<=Q('.96')+Q(10,m),'example folded incidence cap')
# Exact interval floor counts and common-uniform occupancy, including wraps.
def fl(q):return q.numerator//q.denominator
def frac(q):return q-fl(q)
for _ in range(380):
 pairs=[]
 for j in range(rng.randrange(1,6)):
  x=Q(rng.randrange(-40,40),13);y=x+Q(rng.randrange(0,45),13);pairs.append((x,y))
 cuts={Q(0),Q(1)}
 for x,y in pairs:cuts.update((frac(-x),frac(-y)))
 cuts=sorted(cuts);expected=[Q(0)]*len(pairs);void=Q(0)
 for lo,hi in zip(cuts,cuts[1:]):
  u=(lo+hi)/2;cs=[fl(y+u)-fl(x+u) for x,y in pairs]
  ck(all(z>=0 for z in cs),'floor nonnegative count')
  for j,z in enumerate(cs):expected[j]+=(hi-lo)*z
  if not any(cs):void+=hi-lo
 for j,(x,y) in enumerate(pairs):ck(expected[j]==y-x,'exact floor mean length')
 # Independent union coverage via fractional arcs, sweeping endpoints directly.
 arcs=[]
 for x,y in pairs:
  if y-x>=1:arcs=[(Q(0),Q(1))];break
  if x==y:continue
  l=frac(x);r=l+y-x
  if r<=1:arcs.append((l,r))
  else:arcs.extend([(l,Q(1)),(Q(0),r-1)])
 events=sorted({Q(0),Q(1)}|{t for a,b in arcs for t in (a,b)})
 union=sum(hi-lo for lo,hi in zip(events,events[1:]) if any(l<(lo+hi)/2<r for l,r in arcs))
 if a.wrong_floor:union+=Q(1,99)
 ck(void==1-union,'shared-uniform union void')
# Exact H2 canonical modulus from Bernoulli quadratic (periodic displacement)
# and nonnegative phase Hölder arc relation, no singular-output weak law inferred.
for n in range(2,80):
 for j in range(n+1):
  d=Q(j,n);B=lambda x: x*x-x+Q(1,6)
  ck(2*(B(Q(0))-B(d))==2*d*(1-d),'Bernoulli two-pin distance')
# Exact finite coefficient enclosures for a nontrivial Blaschke return map
# B=z(z-c)/(1-cz), c=1/4. On |z|=2, |B|<=9; Cauchy bounds the
# discarded Gram tail by 9^(k+j) * sum_{m>D}4^(-m).
D=56;c=Q(1,4)
b=[Q(0)]*(D+1)
b[1]=-c
for m in range(2,D+1):b[m]=(1-c*c)*c**(m-2)
powb={0:[Q(1)]+[Q(0)]*D}
for k in range(1,7):powb[k]=[sum(powb[k-1][j]*b[m-j] for j in range(m+1)) for m in range(D+1)]
for j,k in product(range(1,7),repeat=2):
 inner=sum(x*y for x,y in zip(powb[j],powb[k]))
 bound=Q(9**(j+k),3*4**D)
 ck(abs(inner-int(j==k))<=bound,'nontrivial Blaschke H2 Gram rigorous tail')
# Exact Gaussian-rational form of the Haar-port endpoint denominator:
# divide Q_t(lambda) by D(lambda) and compare directly with exponential CF.
def C(x,y=0): return Q(x),Q(y)
def ca(x,y):return add(x,y)
def cs(x,y):return sub(x,y)
def cm(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def cd(x,y):
 d=y[0]**2+y[1]**2;z=cm(x,(y[0],-y[1]));return z[0]/d,z[1]/d
def cprod(xs):
 z=C(1)
 for x in xs:z=cm(z,x)
 return z
def circle(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
units=[circle(Q(j,3)) for j in range(-9,10)]
for _ in range(80):
 points=rng.sample(units,9);lam=points[:5];rho=points[5:];ts=[Q(rng.randrange(-8,9),7) for _ in rho];h=Q(rng.randrange(-7,8),6);N=len(lam)
 num=C(1);den=C(1)
 for l in lam:
  dif=[cs(r,l) for r in rho];Dval=cprod(dif)
  Qval=cm(C(1,h*sum(ts)/N),Dval)
  for j,r in enumerate(rho):
   Qval=ca(Qval,cm(C(ts[j]/N),cm(ca(r,l),cprod(dif[:j]+dif[j+1:]))))
  cot=[cm(C(0,1),cd(ca(r,l),cs(r,l))) for r in rho]
  ck(all(v[1]==0 for v in cot),'cotangent rational reality')
  exact=C(1,-sum(t*(v[0]-h) for t,v in zip(ts,cot))/N)
  ck(cd(Qval,Dval)==exact and exact[0]==1,'Haar-port endpoint ratio exact')
  num=cm(num,Dval);den=cm(den,Qval)
 cf=cd(num,den)
 ck(cf[0]**2+cf[1]**2<=1,'endpoint CF modulus')
# Explicit even-clock annealed counterexample via exact polynomial multiplication.
def pm(A,B):
 out=[Q(0)]*(len(A)+len(B)-1)
 for i,a in enumerate(A):
  for j,b in enumerate(B):out[i+j]+=a*b
 return out
def padd(A,B):
 out=[Q(0)]*max(len(A),len(B))
 for j,c in enumerate(A):out[j]+=c
 for j,c in enumerate(B):out[j]+=c
 return out
for r in (Q(j,40) for j in range(41)):
 u=[r,-r];s=padd(pm(pm(u,u),u),[0,3*r,-3*r]);mean=4*sum(v*v for v in s)
 target=8*r**6+72*r*r*(1-r*r)**2
 if a.wrong_mean:target+=1
 ck(mean==target,'annealed counterexample exact mean')
 ck(sum(s)==0,'exact unperturbed pin zero')
# 1878 integral centralizer and reflection grid, rational rank, lacunary zero-word guards.
for b,c,d,e in product(range(-4,5),repeat=4):
 B=(b,c,d,e)
 comm=mm(A,B)==mm(B,A)
 ck(comm==(b==e and c==2*d),'centralizer block exact shape')
 if comm and B!=(0,0,0,0):ck(det(B)!=0,'nonzero commuting block full rank')
for k in range(1,9):
 D,S=group(A,1);ck(S=={(0,0),(D//2,0),(0,D//2),(D//2,D//2)},'reflection fixed translation group')
 # identity stabilizer from 7t1,2t1,t2 all integral on finite meshes
 for u,v in product(range(k),repeat=2):
  if 7*u%k==0 and 2*u%k==0 and v%k==0:ck(u==v==0,'native Fourier anchors kill translation')
# degree-five explicit alias zero polynomial, exact product zero-frequency coefficient.
for w in product(range(-4,5),repeat=4):
 x=(0,0)
 for j,d in enumerate(w):x=add(x,mv(power((3,-2,-4,3),j),(d,0)))
 ck(x!=(0,0) or not any(w),'degree-four no alias')
Adual=(3,-2,-4,3);tot=Q(0);nz=0
for w in product((0,-1,1,-5,5),repeat=4):
 x=(0,0)
 for j,d in enumerate(w):x=add(x,mv(power(Adual,j),(d,0)))
 if x==(0,0):
  nz+=int(any(w));tot*=1
  z=Q(1)
  for d in w:z*=Q(1,8) if d else 1
  tot+=z
if a.wrong_lacunary:tot+=1
ck(nz==2 and tot==Q(2049,2048),'degree-five alias exact integral')
# 1879 positive two-radius Poisson kernel, rational algebra in cosh(s),cos(phi)
for c in (Q(j,10) for j in range(11,25)):
 for z in (Q(j,20) for j in range(-20,21)):
  left=2/(c-z)-2*c/(2*c*c-1-z)
  right=2*(c-1)*(c+1+z)/((c-z)*(2*c*c-1-z))
  if a.wrong_kernel:right+=1
  ck(left==right and right>0,'exact positive two-radius factor')
# Square h_m^2=(2r^m-r^{2m})^2 and exact log endpoint kernel coefficients.
for r in (Q(1,4),Q(1,2),Q(3,4),Q(9,10)):
 for m in range(1,80):
  h=2*r**m-r**(2*m)
  ck(0<h<=1 and h*h==4*r**(2*m)-4*r**(3*m)+r**(4*m),'two-radius square log weights')
# Möbius injectivity finite toy orbit block: exact integer weights with negative signs.
def parts(n):
 if n==0:yield []
 else:
  for p in parts(n-1):
   yield [s[:] for s in p]+[[n-1]]
   for j in range(len(p)):
    q=[s[:] for s in p];q[j].append(n-1);yield q
for n in range(1,6):
 for trial in range(22):
  W=[[rng.randrange(-3,4) for _ in range(5)] for j in range(n)]
  direct=sum(__import__('math').prod(W[j][i] for j,i in enumerate(labels)) for labels in permutations(range(5),n))
  mob=0
  for blocks in parts(n):
   v=1
   for B in blocks:
    v*=(-1)**(len(B)-1)*factorial(len(B)-1)*sum(__import__('math').prod(W[j][i] for j in B) for i in range(5))
   mob+=v
  if a.wrong_wick:mob+=1
  ck(mob==direct,'exact factorial distinct-label partition identity')
# Regulator prefactor without floating pi: 4 log(pi)-4 log(2pi/3)+log(pi/2).
ck((Q(3,2)**4)/2==Q(81,32),'thin slit prefactor rational multiplier')
print(json.dumps({'status':'pass','counts':dict(sorted(checks.items())),'total':sum(checks.values()),'scope':'exact finite constituents; no native asymptotic or physical W6 phase simulation'},sort_keys=True))
