"""Independent anti-periodic pulse reconstruction; finite geometry and actual FM001 matrices.

Physical full products are high-precision first-order evaluations with a stated,
negligible Duhamel remainder at the literal coupling, not arbitrary synthetic steps.
"""
from fractions import Fraction as F
import mpmath as mp
from collections import Counter
import json,itertools,random,math
C=Counter(); negative=Counter();rng=random.Random(277407);mp.mp.dps=145
def ck(k,t,n=1):
 if not t:raise ArithmeticError(k)
 C[k]+=n
def no(k,t):
 if not t:raise ArithmeticError('adverse:'+k)
 negative[k]+=1
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
def inv(A):
 (a,b),(c,d)=A;n=a*d-b*c
 return ((F(d,n),F(-b,n)),(F(-c,n),F(a,n)))
I=((1,0),(0,1));L=((3,-4),(-2,3));B=((3,-2),(-4,3));Z=((-1,0),(0,1));P=((0,1),(1,0));H=((3,2),(4,3))
ck('two literal coordinate dictionaries',mul(Z,B)==mul(H,Z) and mul(L,P)==mul(P,B),2)
def pw(A,n):
 V=I
 if n<0:A=inv(A);n=-n
 while n:
  if n&1:V=mul(V,A)
  n//=2;A=mul(A,A)
 return V
def addI(A):
 (a,b),(c,d)=A;return ((a+1,b),(c,d+1))
def fr(a):return mp.mpf(a.numerator)/int(a.denominator) if isinstance(a,F) else mp.mpf(a)
def mod1(a):return abs(a-round(a))
lam=3+2*mp.sqrt(2); lam0=lam**-1
for h in range(2,70):
 Bp=pw(B,h);den=addI(Bp);DD=inv(den)
 for d in [(1,-2),(-3,4),(2,0),(0,0)]:
  b=mv(DD,d)
  ck('true actual wind and closing deck',mv(den,b)==d)
  for c in set([0,h//2,h-1]):
   x=mv(pw(B,-c),b)
   ck('shift localized exactly at selected centre with equivariant signed winding',mv(pw(B,c),x)==b and all(t.denominator==1 for t in mv(den,x)))
   for t in range(-h,2*h+1):
    y=mv(pw(B,c+t),x);z=mv(pw(B,c+t+h),x)
    ck('true anti-periodicity over cyclic seams',all((a+v).denominator==1 for a,v in zip(y,z)))
    k=min((t%h),(-t%h));ck('uniform geometric envelope actual anti-centres',max(map(fr,map(mod1,y)))<4*(1+max(map(abs,d)))*lam**(-k)+mp.mpf('1e-100'))
tau=mp.mpf('1e-80');jj=mp.j
def e(x):return mp.exp(2*mp.pi*jj*x)
def rr(x):return (1-mp.cos(14*mp.pi*x))*(1+mp.cos(2*mp.pi*x))
def matA(n,x):
 a,b=map(fr,x); a=mp.fmod(a,n);b=mp.fmod(b,n);A=mp.matrix(n)
 for j in range(n):
  t=(j+a)/n;r=rr(t)
  A[j,j]=mp.cos(14*mp.pi*t)+r/10+r*mp.sin(2*mp.pi*t)/100-mp.mpf('.1')
  for l in [-1,1]:
   A[j,(j+l)%n]+=rr(t+mp.mpf(l)/(2*n)+mp.mpf('.5'))*(-3-4*l*jj)*e(l*b/n)/1000
 return A
def bare(n):
 r=pow(8,-1,n)
 return mp.matrix([[e(mp.mpf((-r*(3*j*j-2*j*k+3*k*k))%n)/n)/mp.sqrt(n) for k in range(n)] for j in range(n)])
def G(n,z):
 a,b=map(int,z);U=mp.matrix(n)
 for j in range(n):U[j,(j+a)%n]=e(mp.mpf((-b*(2*j+a))%(2*n))/(2*n))
 return U
def fn(A):return max(abs(q) for q in A)
def project(A,B):
 t=sum(mp.conj(a)*b for a,b in zip(A,B))
 if abs(t)<mp.mpf('1e-65'):return mp.mpf(1)
 return fn(B-(t/abs(t))*A)
def conv(x):return tuple(fr(v) for v in x)
def mm(A,z):return tuple(sum(fr(a)*v for a,v in zip(row,z)) for row in A)
def path(n,M,x,r):
 if r<0:return path(n,M,mm(pw(L,r),x),-r).H
 V=mp.eye(n)
 for _ in range(r):
  x=mm(L,x);U=(mp.eye(n)+jj*n*tau*matA(n,x))*M;V=U*V
 return V
# Principal physical N=41 too: on every sparse coefficient of the genuine symbol,
# directly test real centre covariance, incl. opposite sign in its shift modulation.
for n in [3,5,41]:
 M=bare(n);z=(3,-2);z2=mv(L,z);G0=G(n,z);G1=G(n,z2)
 ck('ordinary metaplectic deck exactly including both signs',fn(M*G0*M.H-G1)<mp.mpf('1e-111'),n*n)
 x=conv((F(1,7),F(-3,11))); A=matA(n,x);Az=matA(n,plus(x,z))
 ck('true FM001 fixed-symbol Hermiticity and Weyl center covariance',fn(A-A.H)<mp.mpf('1e-114') and fn(G0*A*G0.H-Az)<mp.mpf('1e-114'),n*n)
 no('ignoring real deck is detected',fn(A-Az)>mp.mpf('.01'))
 ck('fixed-symbol high-precision one-step remainder',mp.mpf('0.5')*(3*n*tau)**2*mp.exp(3*n*tau)<mp.mpf('1e-154') and max(sum(abs(A[j,k]) for k in range(n)) for j in range(n))<3)
# Contrasting the physical two-half word (raw baseline change) with fixed-background
# transported infinite holonomies truncated along stable and unstable leaves.
def hol(n,M,x,d,J):
 ld=mv(L,d);s=tuple((lam*fr(k)-fr(u))/(lam-lam0) for k,u in zip(d,ld));u=minus(s,d)
 S=path(n,M,x,J).H*path(n,M,plus(x,s),J)
 T=path(n,M,x,-J).H*path(n,M,plus(x,u),-J)
 return S*G(n,d)*T.H
def run(n,h,centers,labels,J):
 M=bare(n); Lh=pw(L,h);w=(3,-2);x0=mv(inv(addI(Lh)),w);x1=x0
 # Use the actual frontier endpoint flat identification, not a closed matrix
 # from the geographically same torus point in a different integer gauge.
 # At the origin date (before each centre) use the stable small backward
 # representative b_h-d; at other charts it is the actual deck G that differs.
 wrong_lift=x0
 for c,d in zip(centers,labels):
  bh=mv(inv(addI(Lh)),d)
  wrong_lift=plus(wrong_lift,mv(pw(L,-c),bh))
  x1=plus(x1,mv(pw(L,-c),minus(bh,d)))
 def deck(x):
  d=minus(mv(pw(L,2*h),x),x)
  if any(k.denominator!=1 for k in d):raise ValueError(d)
  return d
 def Xat(t,x):return conv(mv(pw(L,t),x))
 def direct(x):return G(n,tuple(-a for a in deck(x)))*path(n,M,conv(x),2*h)
 target=direct(x1);anch=G(n,tuple(-a for a in deck(x0)));cmap=dict(zip(centers,labels));Y=mp.eye(n);bad=mp.eye(n);nosign=mp.eye(n)
 for k in range(2*h):
  X=Xat(k,x0);U=path(n,M,X,1);y=cmap.get(k%h)
  if y is None:Y=U*Y;bad=U*bad;nosign=U*nosign
  else:
   v=tuple((-1 if k>=h else 1)*a for a in y);T=hol(n,M,X,v,J);Y=U*T*Y;bad=T*U*bad;nosign=U*hol(n,M,X,y,J)*nosign if k>=h else U*T*nosign
 Y=anch*Y;bad=anch*bad;nosign=anch*nosign
 d0=project(target,Y);b1=project(target,bad);b2=project(target,nosign)
 mindist=min(min(c,h-c) for c in centers)
 # deliberately coarse uniform envelope; adjacent centers are many stable lengths apart.
 bound=tau*2000*h*max(1,max(max(map(abs,k)) for k in labels))*(lam**(-min(J,mindist))+lam**(2*J-h))
 if not d0<=bound+mp.mpf('1e-125'):raise ArithmeticError(('literal physical two-half error',float(d0),float(bound),n,h))
 ck('literal physical two-half full propagator after joint pulse and true closing deck',d0<=bound+mp.mpf('1e-125'))
 ck('unitary literal fixed coupling resolved far above high-precision remainder',project(path(n,M,conv(x0),1),M)>mp.mpf('1e-82') and fn(target.H*target-mp.eye(n))<mp.mpf('1e-120'))
 return {'n':n,'h':h,'dates':centers,'projective_error':float(d0),'literal_bound':float(bound),'wrong_raw_endpoint_identification':float(project(direct(wrong_lift),Y)),'wrong_order':float(b1),'wrong_opposite':float(b2)}
# Direct compressed scalar/traceless swapped supertrace on literal opposite-base
# halves, rather than inferring it from a norm bound on the unpaired return.
for n,h in [(3,6),(3,7),(5,5)]:
 w=(3,-2);wf=tuple(-a for a in w);base=mv(inv(addI(pw(L,h))),w);x=conv(base);M=bare(n)
 A=G(n,wf)*path(n,M,x,h);B2=G(n,w)*path(n,M,tuple(-v for v in x),h)
 d=minus(mv(pw(L,2*h),base),base);V=G(n,tuple(-v for v in d))*path(n,M,x,2*h)
 ck('direct two-half genuine projective deck closure agrees',project(V,B2*A)<mp.mpf('1e-115'))
 E=[]
 for i in range(n):
  for j in range(n):
   if i!=j:
    m=mp.matrix(n);m[i,j]=1;E.append(m)
 for k in range(1,n):
  m=mp.matrix(n)
  for z in range(k):m[z,z]=1/mp.sqrt(k*(k+1))
  m[k,k]=-k/mp.sqrt(k*(k+1));E.append(m)
 def adj0(U):
  cols=[U*f*U.H for f in E];return mp.matrix([[sum(mp.conj(a)*b for a,b in zip(f,col)) for col in cols] for f in E])
 AA=adj0(A);BB=adj0(B2);t=sum(AA[i,j]*BB[j,i] for i in range(n*n-1) for j in range(n*n-1))
 v=abs(sum(V[i,i] for i in range(n)))**2
 ck('opposite actual HS traceless swap restores exactly one scalar',abs(t+1-v)<mp.mpf('1e-115'),(n*n-1)**2)
 no('dropping scalar in literal swapped characteristic is detected',abs(t-v)>mp.mpf('.99'))
r=[run(3,30,[8,22],[(1,0),(2,-1)],6),run(5,32,[7,23],[(-2,1),(1,2)],6),run(3,33,[8,24],[(0,1),(2,1)],6)]
no('uncorrected endpoint gauge is visible',any(q['wrong_raw_endpoint_identification']>1e-9 for q in r))
no('omitted opposite sign is visible on actual return',any(q['wrong_opposite']>max(50*q['literal_bound'],1e-9) for q in r))
no('placing holonomy after rather than before kick is visible',any(q['wrong_order']>max(50*q['literal_bound'],1e-9) for q in r))
print(json.dumps(dict(checks=dict(C),count=sum(C.values()),adverse=dict(negative),physical=r,scope='Actual small odd-level FM001 two-half products at literal coupling by first-order exponential with global Taylor error <1e-150; N=41 deck/one-step, 68 integer anti-clock geometries. Not evidence of asymptotic or a four-leg gap.'),indent=2,sort_keys=True))
