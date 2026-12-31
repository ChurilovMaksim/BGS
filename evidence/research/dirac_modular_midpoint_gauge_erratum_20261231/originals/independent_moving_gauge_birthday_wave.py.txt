#!/usr/bin/env python3
"""Independent moving-weight Weyl finite-section replay and exact coefficient/Poisson/endpoint arithmetic for 5b6a8a3d; no imports from article verifiers."""
import numpy as np,scipy.linalg as la,math,json,itertools
from fractions import Fraction as Q
from collections import Counter
cc=Counter();mx={};rng=np.random.default_rng(62525691)
def ck(x,n):
 if not x:raise AssertionError(n)
 cc[n]+=1
def near(x,y,n,e=1e-9):
 er=float(np.max(abs(np.asarray(x)-np.asarray(y))));mx[n]=max(er,mx.get(n,0));ck(er<e,n)
S0={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1};A={}
for x,y in itertools.product(range(-9,10),(-1,0,1)):
 if y:r,i=-3*S0.get(x,0),-4*y*S0.get(x,0)
 else:r,i=2000*(abs(x)==7)+100*S0.get(x,0)-400*(x==0),5*(S0.get(x+1,0)-S0.get(x-1,0))
 if r or i:A[x,y]=(r+1j*i)/4000
def T(x):a,b=x;return 3*a+2*b,4*a+3*b
def I(x):a,b=x;return 3*a-2*b,-4*a+3*b
def ad(x,y):return x[0]+y[0],x[1]+y[1]
def su(x,y):return x[0]-y[0],x[1]-y[1]
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def neg(x):return -x[0],-x[1]
P=[(0,0)]+[z for z in itertools.product(range(-10,11),range(-16,17)) if z!=(0,0) and abs(z[0])+abs(z[1])/2**.5<=9.02];idx={v:i for i,v in enumerate(P)};n=len(P)
S=np.zeros((n,n),complex)
for z,i in idx.items():
 if T(z) in idx:S[idx[T(z)],i]=1
def W(d,side):
 X=np.zeros_like(S)
 for z,i in idx.items():
  b=ad(d,z)
  if b in idx:X[idx[b],i]=np.exp(1j*side*np.pi*det(d,z)/41)
 return X
left=sum(a*W(d,+1) for d,a in A.items());right={d:W(neg(d),-1) for d in A}
h=np.array([abs(x-y/np.sqrt(2))-abs(x+y/np.sqrt(2)) for x,y in P]);P0=np.zeros_like(S);P0[0,0]=1
# Exact degree two of all one-reference coefficient products, independently sum unrestricted pair census.
mass=Counter();orbit={}
for d,a in A.items():
 o={d};u=v=d;t=round(4000*(abs(a.real)+abs(a.imag)));mass[d]+=t
 for s in range(55):u=T(u);v=I(v);mass[u]+=t;mass[v]+=t;o.update([u,v])
 orbit[d]=sum(A[k] for k in o if k in A)
Qs=[S*0+np.eye(n),S*0,S*0];F=[S,(1j*left)@S,(-.5*left@left)@S]
for j in range(21):Qs=[sum(F[u]@Qs[k-u] for u in range(k+1)) for k in range(3)]
for d in A:
 M=sum(v*mass.get(su(d,x),0) for x,v in mass.items())/32000000
 near(np.trace(right[d]@Qs[1]),1j*orbit[d],'true-first-coefficient-two-sided-integer-orbits')
 ck(abs(np.trace(right[d]@Qs[2]))<=M+1e-12,'independent-genuine-second-degree-raw-pair-cap')
 cg=Q(round(4000*abs(orbit[d].real)),4000)**2+Q(round(4000*abs(orbit[d].imag)),4000)**2
 ck(cg>=Q(1,800**2),'actual-all-32-nonzero-leading-magnitudes')
for t in (1e-16,1e-19,1e-25):
 g=-math.log(t)/24
 weights=[]
 for a in (1/16,g):
  H=np.exp(a*h);LH=(H[:,None]/H[None,:])*left;SH=(H[:,None]/H[None,:])*S;WH={d:(H[:,None]/H[None,:])*x for d,x in right.items()};F=la.expm(1j*t*LH)@SH
  if a==g:
   ck(la.svdvals(SH-P0)[0]<=t**(2**.5/12)*(1+1e-12),'moving-complementary-bare-singular-norm-true-power')
   ck(la.svdvals(F-P0)[0]<2*t**.11 and la.svdvals(F).sum()<7442,'actual-moving-physical-operator-and-ideal')
   for d,X in WH.items():ck(la.norm(X,np.inf)<=t**(-.75)*(1+1e-10),'all-actual-moving-reference-costs')
  D={}
  for k in (3,6,13,28):
   Y=np.linalg.matrix_power(F,k);D[k,'z']=np.trace(Y)
   for d,X in WH.items():D[k,d]=np.trace(X@Y)/t
  if a==g:
   for key in D:near(D[key],weights[0][key],'two-unbounded-weight-representations-same-finite-trace-and-reference',2e-10)
   for d in A:near(D[28,d],1j*orbit[d],'true-return-ratio-detects-unchanged-mark-on-infinitesimal-kick',2e-10)
  weights.append(D)
# Exact real/complex Poisson product moment, compare with full enumeration and wrong deterministic mark phases.
for j in range(48):
 mus=rng.uniform(.01,2.1,3);r=1+.1*(rng.normal(size=3)+1j*rng.normal(size=3));E=np.exp(np.dot(mus,r-1));V=np.expm1(np.dot(mus,abs(r-1)**2));EA=1+0j;EB=1.
 for m,z in zip(mus,r):
  w=np.exp(-m);s1=0j;s2=0.
  for k in range(36):
   s1+=w*z**k;s2+=w*abs(z)**(2*k);w*=m/(k+1)
  EA*=s1;EB*=s2
 near(EA,E,'full-complex-Poisson-product-mean-is-the-global-phase');near(EB/(abs(EA)**2)-1,V,'actual-normalized-product-L2')
 if abs((EA/abs(EA))-1)>.02:cc['false-dropping-complete-complex-global-phase']+=1
def up(x):
 d=10**100;t=x*d*d;return Q(math.isqrt(t.numerator//t.denominator)+1,d)
nu=Q(6603300-112,4000**2)
for n,goal in ((37,Q(16,10**7)),(38,Q(16,10**5)),(39,Q(22,1000))):
 N=41**n;t=Q(N,10**80);m=Q(7*N,4);d=m*t**4;e=Q(1,10**85)
 D=Q(552,1000)*d+Q(16,100)*200**5*d*t+e;delta=D/(2*(1-D)*(1-e))+2*e+up(Q(131,10000)*d)
 p=Q(401,2)*nu**2*d;v=Q(474,10**5)*d;V=v/(1-v);a=m*t**9/(1-m*t**9)
 err=up((p+delta)/(1-p-delta))+2*(up(V)+a*up(1+V))/(1-p)
 ck(err<goal,'independent-outward-rational-true-37-38-39-complete-state-budgets')
print(json.dumps(dict(source='5b6a8a3d344be5c06aff201da3c2f80ff9c1943880277f6d6b5bb4485f73bbb9',status='PASS',checks=dict(cc),total=sum(cc.values()),max_error=mx),indent=2,sort_keys=True))
