#!/usr/bin/env python3
"""Actual 32-letter Weyl finite section, all two-sided raw orbits, nonnormal Riesz return, true chronology phases on complete small hyperbolic quotients, exhaustive cyclic connected-error expansions and directed literal errors. Neither the matrix truncation nor probability controls assert the infinite-operator theorem."""
import numpy as np,scipy.linalg as la,itertools as it,math,json
from fractions import Fraction as Q
from collections import Counter,defaultdict
cc=Counter();mx={};rng=np.random.default_rng(6252568)
def ck(x,key):
 if not x:raise AssertionError(key)
 cc[key]+=1
def near(x,y,key,eps=1e-9):
 er=float(np.max(abs(np.asarray(x)-np.asarray(y))));mx[key]=max(mx.get(key,0),er)
 ck(er<eps*(1+np.max(abs(np.asarray(y)))),key)
def T(v):x,y=v;return 3*x+2*y,4*x+3*y
def Ti(v):x,y=v;return 3*x-2*y,-4*x+3*y
def sg(x,y):return x[0]*y[1]-x[1]*y[0]
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def neg(x):return -x[0],-x[1]
def r(v):return abs(v[0])+abs(v[1])/np.sqrt(2)
def weight(v):x,y=v;return np.exp((abs(x-y/np.sqrt(2))-abs(x+y/np.sqrt(2)))/16)
R={0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2};a={}
for x,y in it.product(range(-9,10),(-1,0,1)):
 if not y:r0=2000*(abs(x)==7)+100*R.get(x,0)-400*(x==0);i=5*(R.get(x+1,0)-R.get(x-1,0))
 else:r0=-3*R.get(x,0);i=-4*y*R.get(x,0)
 if r0 or i:a[x,y]=complex(r0,i)/4000
def orbit(d):
 u=v=d;o={d}
 for j in range(8):
  u=T(u);v=Ti(v);o.update((u,v))
 return frozenset(o & a.keys())
types={orbit(d) for d in a};nu=sum(abs(sum(a[d] for d in O))**2 for O in types)
ck(len(a)==32 and len(types)==30 and abs(nu-(6603300-112)/4000**2)<1e-14,'all-actual-raw-orbits-coherent-not-incoherent')
basis=[(0,0)]+[v for v in it.product(range(-9,10),range(-14,15)) if v!=(0,0) and r(v)<=9.01]
idx={v:i for i,v in enumerate(basis)};w=np.array([weight(v) for v in basis]);n=len(w)
S=np.zeros((n,n),complex)
for v,i in idx.items():
 t=T(v)
 if t in idx:S[idx[t],i]=w[idx[t]]/w[i]
def mark(d,side):
 X=np.zeros_like(S)
 for v,i in idx.items():
  t=add(v,d)
  if t in idx:X[idx[t],i]=np.exp(1j*side*np.pi*sg(d,v)/41)
 return X
A=sum(z*mark(d,+1) for d,z in a.items());near(A,A.conj().T,'actual-compressed-plane-Weyl-Hermitian-A')
aw,av=la.eigh(A);rm={d:w[:,None]*mark(neg(d),-1)/w[None,:] for d in a}
svals=[.002,-.002,1e-4,-1e-4,1e-5,-1e-5,.001j,.001+.001j]
other={}
for s in svals:
 F=w[:,None]*((av*np.exp(1j*s*aw))@av.conj().T)/w[None,:]@S
 vals,lv,rv=la.eig(F,left=True,right=True);i=int(np.argmin(abs(vals-1)));z=vals[i]
 u=rv[:,i];v=lv[:,i];P=np.outer(u,v.conj())/np.vdot(v,u)
 M={d:np.trace(P@X) for d,X in rm.items()}
 near(F@P,z*P,'genuine-nonnormal-Riesz-eigenright');near(P@F,z*P,'genuine-nonnormal-Riesz-eigenleft');near(P@P,P,'genuine-nonnormal-idempotent')
 ck(la.svdvals(P)[0]<2 and max(abs(np.delete(vals,i)))<.9,'actual-finite-gap-sector-and-nonorthogonal-projection-norm')
 H={}
 for g in [1,2,4,8,13,22,31]:
  H[g]=np.linalg.matrix_power(F/z,g)
  ew=la.svdvals(H[g]-P).sum()
  ck(ew<200000*(18/19)**g,'weighted-complex-power-trace-ideal-Schatten-1')
 for d,Md in M.items():
  ao=sum(a[x] for x in orbit(d))
  ck(abs(Md-1j*s*ao)<496000*abs(s)**2,'actual-true-one-mark-complex-Cauchy')
 for k in (1,2,3):
  D=[((7,0),(-7,0),(7,0))[i] for i in range(k)]
  for gs in it.product([13,22],repeat=k):
   W=np.eye(n,dtype=complex)
   for d,g in zip(D,gs):W=rm[d]@H[g]@W
   c=np.trace(W);pp=np.prod([M[d] for d in D])
   ck(abs(c/pp-1)<.01,'true-multimark-relative-complex-before-Weyl-rephasing')
   if abs(c-abs(pp))>abs(pp)*.1:cc['false-replacing-resolvent-weights-by-absolute-values']+=1
 other[s]=(z,M)
for d in a:
 q=(other[1e-5][1][d]-other[-1e-5][1][d])/(2e-5);ao=sum(a[x] for x in orbit(d))
 near(q,1j*ao,'both-sided-finite-projector-derivative-on-all-32-native-letters',1e-7)
 if abs(q-1j*a[d])>1e-5:cc['actual-wrong-one-orbit-member-only-negatives']+=1
q=(np.log(other[1e-4][0])+np.log(other[-1e-4][0]))/2e-8
near(q,-nu/2,'native-vacuum-eigenlog-full-orbit-summed-coefficient',1e-5)
# Independent direct two-shore sweep versus a chosen bare reference on each complete charge class.
q=7
for m in [2,3,4,5]:
 def tm(x):
  for _ in range(m):x=T(x)
  return x
 a1,a2=tm((1,0));b1,b2=tm((0,1));M=(1-a1,-b1,-a2,1-b2);det=M[0]*M[3]-M[1]*M[2];mod=abs(det)
 def adj(x):return M[3]*x[0]-M[1]*x[1],-M[2]*x[0]+M[0]*x[1]
 def key(x):y=adj(x);return y[0]%mod,y[1]%mod
 def cis(t):return np.exp(-1j*np.pi*(t%(2*q))/q)
 letters=[(0,0),(7,0),(1,1),(-1,-1),(8,0)]
 def propagate(L):
  v=(0,0);u=0
  for d in L:v=T(v);u+=sg(d,v);v=add(d,v)
  return v,u
 C=defaultdict(list)
 for L in it.product(letters,repeat=m):
  x,t=propagate(L);C[key(x)].append((L,x,t))
 def direct(l,r):
  z=adj(sub(l[1],r[1]));v=(z[0]//det,z[1]//det);v0=v;p=0
  for d,e in zip(l[0],r[0]):
   u=T(v);p+=sg(d,u)+sg(add(d,u),neg(e));v=add(u,sub(d,e))
  ck(v==v0,'whole-integer-periodic-reference-charge-cocycle')
  return cis(p)
 def canonical(l,r):
  z=adj(sub(l[1],r[1]));v=(z[0]//det,z[1]//det);u=tm(v)
  return cis(l[2]-r[2]+sg(l[1],u)+sg(add(l[1],u),neg(r[1])))
 for v,words in C.items():
  W=words[:5];refs=W[:2];w0=W[0];b=np.array([(1+.002j*(i+1))/(i+1) for i in range(len(W))])
  amps=np.array([canonical(l,w0) for l in W]);c=b@amps
  for ref in refs:
   qL=canonical(ref,w0);mixed=sum(b[i]*direct(l,ref) for i,l in enumerate(W))
   near(qL*mixed,c,'true-complex-one-mark-reference-phase-not-free-scalar')
   if abs(mixed-c)>1e-4:cc['false-common-qL-one-on-all-bare-reference-words']+=1
# Exact cyclic rank-one connected expansion versus unrestricted complex nonnormal matrices.
for k in range(1,9):
 for trial in range(6):
  def rand(*shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
  u=rand(3);v=rand(3);v=v/np.conjugate(np.vdot(v,u));P=np.outer(u,v.conj());R=[rand(3,3) for _ in range(k)]
  mu=[np.vdot(v,r@u) for r in R];E=[rand(3,3)*.0004 for _ in R];sn=[la.svdvals(x)[0] for x in E];Rn=[la.svdvals(x)[0] for x in R]
  def trprod(Ts):
   x=np.eye(3,dtype=complex)
   for t in Ts:x=x@t
   return np.trace(x)
  tot=0j
  for mask in range(1<<k):
   maskf=[bool(mask&(1<<i)) for i in range(k)];t=trprod([R[i]@(E[i] if maskf[i] else P) for i in range(k)]);tot+=t
   touch={i for i in range(k) if maskf[i] or maskf[(i-1)%k]}
   if mask not in (0,(1<<k)-1):
    runs=sum(maskf[i] and not maskf[(i-1)%k] for i in range(k));ck(len(touch)==sum(maskf)+runs,'exact-cyclic-run-endpoints-equals-removed-mark-count')
    bd=np.prod([abs(mu[i]) if i not in touch else Rn[i] for i in range(k)])*(la.svdvals(P)[0]**runs)*np.prod([sn[i] for i in range(k) if maskf[i]])
    ck(abs(t)<bd*(1+1e-11),'component-by-component-rank-one-absolute-bound-not-exponential-in-all-marks')
   elif not mask:near(t,np.prod(mu),'fully-factored-complex-rank-one-mark-phase')
  near(tot,trprod([R[i]@(P+E[i]) for i in range(k)]),'exhaustive-connected-cyclic-multimark-reassembly')
# Directed rational finite state error, upper bounds use convenient separate worst-case denominators.
nu=Q(6603300-112,4000**2)
def sqrtup(q,dec=100):
 d=10**dec
 return Q(math.isqrt((q*d*d).numerator//(q*d*d).denominator)+1,d)
for n,tv,goal in [(33,Q(3,10**21),Q(2,10**10)),(34,Q(6,10**15),Q(3,10**7)),(35,Q(15,10**9),Q(5,10**4))]:
 N=41**n;s=Q(N,10**80);m0=Q(5*N,4);m1=Q(7*N,4);mu=nu*m1*s*s;K=math.ceil(6*mu+160);G=4000*(K+1)*160+1
 ck(N*s>=1 and 2*K*(2*160+2)<m0 and G<m0,'literal-original-gaps-individual-no-alias-and-count-horizon')
 v=832000*m1*s**3+2*10**9*K*s;d=v/(1-v)+2*Q(1,N**5)
 p=2*Q(46,100)**121+Q(K*K*(2*G+1),m0)
 err=d+sqrtup((1+Q(1,10**100))*(p+tv))+p+Q(1,10**100)
 ck(err<goal,'directed-rational-33-35-state-and-all-basis-TV')
for n,tv,goal in [(37,Q(24,10**13),Q(23,10**7)),(38,Q(61,10**7),Q(36,10**4))]:
 N=41**n;s=Q(N,10**80);m0=Q(5*N,4);m1=Q(7*N,4);mu=nu*m1*s*s
 # Bound mu^2/m using the SAME actual m, not the mismatched worst endpoints.
 ps=2*Q(46,100)**121+Q(2*12801+1,2)*nu**2*m1*s**4
 d=Q(3*10**14,N)/(1-Q(3*10**14,N))+Q(1,10**100)
 ck(m0>36*math.ceil(6*mu+160) and s*496000*8000<1,'fixed-weight-literal-count-separation-and-positive-mark')
 ck(sqrtup(2*tv+ps)+2*d+ps<goal,'directed-rational-37-38-connected-dressed-complex-state')
print(json.dumps(dict(source='bf7af11784092e17ba653aa506eafaedd375194168b084315eb5353b132f64f1',companion='ad76275f1419abcffc64dbc7c29005c9b295a3d5ef1026234c5a7ad6e24280d3',status='PASS',checks=dict(cc),total=sum(cc.values()),max_error=mx),indent=2,sort_keys=True))
