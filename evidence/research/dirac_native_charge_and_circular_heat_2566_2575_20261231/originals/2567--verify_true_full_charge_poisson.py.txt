#!/usr/bin/env python3
"""Independent finite coefficient census for complete mixed integer winding words, explicit off-diagonal phase negatives, and actual small-catalog uniqueness on exponentially large fixed hyperbolic quotients."""
import numpy as np,itertools as it,math,json
from fractions import Fraction as Q
from collections import Counter
cc=Counter();mx={};T=(3,2,4,3);I=(1,0,0,1)
def ck(x,k):
 if not x:raise AssertionError(k)
 cc[k]+=1
def near(x,y,k,tol=4e-9):
 e=float(np.max(abs(np.asarray(x)-np.asarray(y))));mx[k]=max(mx.get(k,0),e);ck(e<tol*(1+np.max(abs(np.asarray(y)))),k)
def Mx(M,x):return M[0]*x[0]+M[1]*x[1],M[2]*x[0]+M[3]*x[1]
def MM(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def powm(A,h):
 R=I
 while h:
  if h%2:R=MM(R,A)
  A=MM(A,A);h//=2
 return R
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def neg(x):return -x[0],-x[1]
def sg(x,y):return x[0]*y[1]-x[1]*y[0]
def clf(m):
 A=tuple(I[i]-powm(T,m)[i] for i in range(4));den=A[0]*A[3]-A[1]*A[2];adj=(A[3],-A[1],-A[2],A[0]);mod=abs(den)
 def key(x):a,b=Mx(adj,x);return a%mod,b%mod
 return den,adj,key
# Sparse analytically transparent one-shore polynomial test; 2 entirely independent summations.
D={(0,0):1+.04j,(1,0):.08+.02j,(0,1):-.032+.048j};rng=np.random.default_rng(6252565)
def path(m,ls):
 x=(0,0);arg=0;c=1
 for d in ls:
  x=Mx(T,x);arg+=sg(d,x);x=add(x,d);c*=D[d]
 return x,c,arg
for m in (1,2,3,4):
 n=7;den,adj,key=clf(m);N=abs(den);w=[]
 for ls in it.product(D,repeat=m):
  x,c,arg=path(m,ls);w.append((ls,x,c*np.exp(-1j*np.pi*((arg)%(2*n))/n)))
 A={};phase={};direct={}
 # Direct closed two-shore complex matrix word sum; keep the FULL right net charge.
 for l,x,c in w:
  for t,y,b in w:
   z=Mx(adj,sub(x,y))
   if z[0]%den or z[1]%den:continue
   v=(z[0]//den,z[1]//den);v0=v;f=1+0j
   for a,b0 in zip(l,t):
    g=Mx(T,v);f*=D[a]*D[b0].conjugate()*np.exp(-1j*np.pi*((sg(a,g)+sg(add(a,g),neg(b0)))%(2*n))/n);v=add(g,sub(a,b0))
   ck(v==v0 and key(x)==key(y),'true-two-shore-whole-quotient-charge-rebase')
   z1=key(y);direct[z1]=direct.get(z1,0)+f
   # Direct up-to-global scalar ratio from pure W_x vs W_y closed integer pairing.
   p0=(Mx(adj,sub(x,y))[0]//den,Mx(adj,sub(x,y))[1]//den);g=Mx(powm(T,m),p0)
   frac=np.exp(-1j*np.pi*((sg(x,g)+sg(add(x,g),neg(y)))%(2*n))/n)
   near(c*b.conjugate()*frac,f,'full-metaplectic-word-charges-with-Weyl-twisted-phase')
 for ls,x,c in w:
  k=key(x)
  if k not in A:A[k]=0j;phase[k]=x
  y=phase[k];zz=Mx(adj,sub(x,y));p0=(zz[0]//den,zz[1]//den);g=Mx(powm(T,m),p0);frac=np.exp(-1j*np.pi*((sg(x,g)+sg(add(x,g),neg(y)))%(2*n))/n)
  A[k]+=c*frac
 for k,a in A.items():near(direct[k],abs(a)**2,'entire-full-original-chirp-removed-power-nonnegative-and-coherent')
 neq=0
 for _ in range(35):
  u=(int(rng.integers(N)),int(rng.integers(N)));v=(u[0]*adj[0]+u[1]*adj[2],u[0]*adj[1]+u[1]*adj[3]);v=(v[0]%N,v[1]%N)
  fx=lambda x:np.exp((-2j*np.pi/N)*((x[0]*v[0]+x[1]*v[1])%N))
  actual=sum(c0*fx(phase[k]) for k,c0 in direct.items());expected=sum(abs(c)**2*fx(phase[k]) for k,c in A.items())
  near(actual,expected,'all-nonradical-displacements-have-correct-DECHIRPED-overlap')
  if abs(actual-sum(direct.values()))>.00001:neq+=1
 if neq:cc['wrongly-frozen-nonradical-character-witnesses']+=neq
# Direct group compound Poisson law versus Fourier characteristic and its dominant coherent jump.
n=41;X,Y=np.meshgrid(np.arange(n),np.arange(n),indexing='ij')
for mu in (.09,.6,1.3,3.8):
 p=np.zeros((n,n));p[0,0]=1;mu0=p.copy();one=.4*np.roll(p,1,axis=0)+.4*np.roll(p,-1,axis=0)+.1*np.roll(p,4,axis=1)+.1*np.roll(p,-4,axis=1)
 for k in range(1,40):
  mu0=.4*np.roll(mu0,1,axis=0)+.4*np.roll(mu0,-1,axis=0)+.1*np.roll(mu0,4,axis=1)+.1*np.roll(mu0,-4,axis=1)
  p+=mu0*mu**k/math.factorial(k)
 p*=math.exp(-mu);pp=np.fft.fft2(p);near(pp,np.exp(mu*(np.fft.fft2(one)-1)),'whole-output-Poisson-character-series-no-sup-times-cardinality')
 ck(p.min()>-1e-14 and abs(p.sum()-1)<2e-15,'full-characteristic-Wiener-norm-one')
# Actual raw T-orbit representatives, all alternative one/two-date spellings on a long fixed toral quotient.
raw=[(x,y) for x in range(-9,10) for y in (-1,0,1) if (y!=0 and x in [0,1,-1,6,-6,7,-7,8,-8]) or (y==0 and x in [-9,-8,-7,-6,-5,-2,-1,1,2,5,6,7,8,9])]
raw=set(raw);reps=[]
for v in sorted(raw):
 if any(Mx(powm(T,k),v)==u or Mx(powm(T,k),u)==v for u in reps for k in range(7)):continue
 reps.append(v)
ck(len(reps)==30,'actual-coherent-raw-integer-orbits')
m=127;den,adj,key=clf(m);N=abs(den);xs=[(j,d,key(Mx(powm(T,j),d))) for j in range(m) for d in reps];inv={x:(j,d) for j,d,x in xs}
ck(len(inv)==m*len(reps),'no-finite-catalog-alias-on-any-single-true-charge')
for trial in range(60):
 j=int(rng.integers(m));k=(j+int(rng.integers(54,73)))%m;d=reps[int(rng.integers(len(reps)))];c=reps[int(rng.integers(len(reps)))];xx=key(add(Mx(powm(T,j),d),Mx(powm(T,k),c)))
 ck(xx not in inv and xx!=(0,0),'separated-two-charge-cannot-be-one-or-zero')
 out=[]
 for a,b,y in xs:
  k2=inv.get(((xx[0]-y[0])%N,(xx[1]-y[1])%N))
  if k2 is not None:out.append(frozenset([(a,b),k2]))
 ck(len(out)==2 and all(r==frozenset([(j,d),(k,c)]) for r in out),'actual-whole-catalog-two-date-unique-vs-all-3810-alternatives')
for j,d,x in xs[::45]:
 ck(key(add(Mx(powm(T,j),d),Mx(powm(T,j),neg(d))))==(0,0),'wrong-unique-without-separated-dates-negative')
# Huber/TV finite literal bound direction; conservative ln(100(2+mu)) using integer bitlength.
nu=Q(6603300-112,4000**2)
for n,goal in [(33,Q(3,10**21)),(34,Q(6,10**15)),(35,Q(15,10**9)),(36,Q(41,1000))]:
 N=41**n;b=Q(N**3,10**160);s=Q(N,10**80);m0=Q(5*N,4);mu=Q(7,4)*nu*b;t=Q(1280000)*Q(7,4)*b*s
 a=100*(2+mu);log_upper=max(1,(a.numerator//a.denominator+1).bit_length());k3=1+7*mu+6*mu**2+mu**3;k4=1+15*mu+25*mu**2+10*mu**3+mu**4
 fail=4*((2*log_upper+2)*k3+2*k4/(2+mu))/m0
 eps=Q(1,10**100);ck(t<Q(1,20) and (t/(1-t)+2*eps)/(2*(1-eps))+fail<goal,'all-original-four-complete-TV-endpoints-no-exponentials-count-amplification')
print(json.dumps(dict(source='6abe5f998712e5de5a18158d1284f127fcc8cc18573b92a16169a74d89c5e968',checks=dict(cc),total=sum(cc.values()),status='PASS',max_error=mx),indent=2,sort_keys=True))
