if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Actual weighted integer Weyl matrices on an explicitly labelled finite section, cyclic graph and residual versus complete noncommuting product, full analytic constants and all 13 literal levels. Finite-section tests do not substitute for the infinite-cover trace-class proof."""
from fractions import Fraction as Q
import numpy as np, itertools as it,json,math,io,contextlib,runpy
from collections import Counter
cc=Counter();mx={}
def ck(x,k):
 if not x:raise AssertionError(k)
 cc[k]+=1
def near(x,y,k,tol=4e-10):
 r=float(np.max(abs(np.asarray(x)-np.asarray(y))));mx[k]=max(mx.get(k,0),r);ck(r<tol*(1+np.max(abs(np.asarray(y)))),k)
def T(v):x,y=v;return 3*x+2*y,4*x+3*y
def U(v,q):x,y=v;return (3*x-4*y)%q,(-2*x+3*y)%q
def r(v):return abs(v[0])+abs(v[1])/np.sqrt(2)
def h(v):
 x,y=v;return np.exp((abs(x-y/np.sqrt(2))-abs(x+y/np.sqrt(2)))/16)
def sg(x,y):return x[0]*y[1]-x[1]*y[0]
for v in it.product(range(-26,27),repeat=2):
 if v==(0,0):continue
 d=h(T(v))/h(v);ck(d<.841 and d<=np.exp(-max(map(abs,v))/30)+1e-14,'all-weighted-bare-offvacuum-ratios-and-Schatten-tail')
 if d<.70:cc['inverse-escape-weight-fails-contraction']+=1
R={0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2};a={}
for x,y in it.product(range(-9,10),(-1,0,1)):
 if not y:r0=2000*(abs(x)==7)+100*R.get(x,0)-400*(x==0);i=5*(R.get(x+1,0)-R.get(x-1,0))
 else:r0=-3*R.get(x,0);i=-4*y*R.get(x,0)
 if r0 or i:a[x,y]=complex(r0,i)/4000
P=[(0,0)]+[v for v in it.product(range(-9,10),range(-14,15)) if v!=(0,0) and r(v)<=9.01];idx={v:i for i,v in enumerate(P)};hs=np.array([h(v) for v in P]);k=len(P)
S=np.zeros((k,k),complex)
for z,i in idx.items():
 t=T(z)
 if t in idx:S[idx[t],i]=hs[idx[t]]/hs[i]
def left_right(y,q,side):
 X=np.zeros_like(S)
 for v,c in a.items():
  for j,z in enumerate(P):
   u=(v[0]+z[0],v[1]+z[1])
   if u not in idx:continue
   ph=np.exp((1j*np.pi/q)*sg(v,z)*side);ch=(1 if side==1 else np.exp((2j*np.pi/q)*(v[0]*y[0]+v[1]*y[1])))
   X[idx[u],j]+=c*ph*ch
 near(np.max(abs(X-X.conj().T)),0,'whole-compressed-Hermitian-actual-Weyl-generator')
 return np.linalg.eigh(X)
def expmat(ev,s):
 l,V=ev;X=(V*np.exp(1j*s*l))@V.conj().T;return hs[:,None]*X/hs[None,:]
q=41;left=left_right((0,0),q,1)
def conduct(u,m):
 Y=[]
 for _ in range(m):u=U(u,q);Y.append(u)
 R=[left_right(x,q,-1) for x in Y];Powers={}
 def calc(s):
  if s in Powers:return Powers[s]
  L=expmat(left,s);Fs=[L@expmat(M,-s)@S for M in R];S1=np.eye(k,dtype=complex)
  for F in Fs:S1=F@S1
  w=np.zeros(k-1,dtype=complex)
  def one(F,w):return (F[1:,0]+F[1:,1:]@w)/(F[0,0]+F[0,1:]@w)
  for _ in range(80):
   old=w.copy()
   for F in Fs:w=one(F,w)
   if np.linalg.norm(old-w)<2e-15:break
  start=w.copy();G=np.eye(k-1,dtype=complex);lg=0j
  for F in Fs:
   v=one(F,w);z=F[0,0]+F[0,1:]@w
   K=F[1:,1:]-v[:,None]*F[0,1:][None,:]
   ck(abs(z-1)<.074 and np.linalg.norm(v)<=1,'true-Weyl-finite-graph-invariant-disk')
   G=K@G;lg+=np.log(z);w=v
  near(w,start,'periodic-line-not-arbitrary-initial-graph')
  near(np.trace(S1),np.exp(lg)+np.trace(G),'exact-full-Floquet-cyclic-trace-vs-vacuum-and-stable-blocks')
  ck(abs(np.trace(G))<8000*.92**(m-1),'genuine-full-Schatten-tail-majorant')
  Powers[s]=lg;return lg
 # actual finite-section quadratic rate (all 32 raw frequencies included and any surviving two-date bare segment entirely in section).
 groups={}
 for v in a:
  orbit={v};u1=v
  for _ in range(7):
   u1=T(u1)
   if u1 in a:orbit.add(u1)
  if len(orbit)>1:groups[frozenset(orbit)]=sum(a[x] for x in orbit)
 used=set.union(set(),*(set(t) for t in groups))
 for v in a:
  if v not in used:groups[frozenset([v])]=a[v]
 D=-.5*sum(abs(c)**2*sum(abs(1-np.exp((2j*np.pi/q)*np.dot(next(iter(g)),y)))**2 for y in Y) for g,c in groups.items())
 for s in (.003, .001j,.001+.002j,-.002,1e-4,-1e-4):ck(abs(calc(s)-s*s*D)<=1280000*m*abs(s)**3+1e-12,'finite-complex-cauchy-cubic-all-dates')
 near((calc(1e-4)+calc(-1e-4))/(2e-8),D,'full-analytic-period-second-derivative-noncommuting-finite-section',3e-7)
for u in [(0,0),(1,0),(8,12)]:conduct(u,5)
# Independent high-precision directed n33 nested Faulhaber with analytic interval.
with contextlib.redirect_stdout(io.StringIO()):
 A=runpy.run_path(__file__.replace('verify_exact_weighted_radical.py','directed_weighted_radical_level33.py'))
ck(Q('16.3352308464803835982')<A['y']-A['err'] and A['z']+A['err']<Q('16.3352308464803835984'),'native-complete-n33-both-directed-endpoints')
for n in range(34,46):
 N=41**n;b=Q(N**3,10**160);s=Q(N,10**80)
 ck(s<Q(377,10**10) and b>31911 and Q(3150*n+3,N)<Q(3,10**50),'every-literal-conductor-budget-after-collapse')
 ck(Q(1280000)*s<Q(6603300-112,4*4000**2),'true-approximate-log-remainder-cannot-reverse-sign')
ck(Q(24*10**100)*math.factorial(100)<Q(31911,8)**100,'explicit-directed-literal-uniform-exponential-tail')
ck(4*16*6*Q(41,5)<3150 and 1+8*30*31==7441,'all-conductor-and-full-trace-constants')
print(json.dumps(dict(source='88a31de5e64f1d120c4814b7531f18ce74fed993aaccb612de70a10eed78b48f',status='PASS',checks=dict(cc),total=sum(cc.values()),max_error=mx),indent=2,sort_keys=True))
