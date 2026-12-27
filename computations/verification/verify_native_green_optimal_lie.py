"""Finite exact-geometry + floating point controls. Scientific claims in the proof, not inferred from examples."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from random import Random
from math import sin,pi,log
import numpy as np
rng=Random(17041)
def digits(x):
 c0,c1=2,6; coins=[1]
 while c1<=abs(x):
  coins.append(c1); c0,c1=c1,6*c1-c0
 p=abs(x); ds=[]
 for c in reversed(coins):
  d,p=divmod(p,c); assert 0<=d<=5; ds.append(d*(1 if x>=0 else -1))
 assert p==0
 return ds[::-1]
def matmul(A,B):return tuple(tuple(sum(A[r][t]*B[t][s] for t in (0,1)) for s in (0,1)) for r in (0,1))
A=((3,2),(4,3)); Ai=((3,-2),(-4,3)); I=((1,0),(0,1))
pos=[I]; neg=[I]
for j in range(1,100): pos.append(matmul(pos[-1],A)); neg.append(matmul(neg[-1],Ai))
def rec(ds,i):
 v=[0,0]
 for j,d in enumerate(ds):
  for r in (0,1):v[r]+=d*(pos[j][r][i]+(neg[j][r][i] if j else 0))
 return tuple(v)
count=0; maxj=0; maxratio=0.
for n in range(1,20):
 N=41**n; h=N//2
 xs=list(range(-h,h+1)) if n<=2 else [rng.randint(-h,h) for _ in range(90)]+[-h,-h+1,0,h-1,h]
 for x in xs:
  ds=digits(x);maxj=max(maxj,len(ds)-1);assert rec(ds,0)==(x,0) and rec(ds,1)==(0,x)
  for i in (0,1):
   cost=sum(abs(d)*(max(abs(pos[j][r][i]) for r in (0,1))+(max(abs(neg[j][r][i]) for r in (0,1)) if j else 0)) for j,d in enumerate(ds))
   maxratio=max(maxratio,cost/N)
  count+=1
print('integer digit realizations: %d scalars, both axes, n=1..19; max date=%d, max sum(norm terms)/N=%.6f'%(count,maxj,maxratio))
def canon(N,t):
 h=N//2
 return (0,t) if t<=h else (1+(t-h-1)//N,(t-h-1)%N)
def makeW(N,pairs):
 m=N*N; cap=(m-1)//2; idx=rng.sample(range(1,cap+1),pairs)
 xs=[canon(N,t) for t in idx]; signed=xs+[((-x)%N,(-y)%N) for x,y in xs]
 arr=np.array(signed,dtype=np.int64); mask=np.zeros((N,N));mask[arr[:,0],arr[:,1]]=1
 assert len(set(signed))==2*pairs
 ft=np.fft.fft2(mask).ravel()/len(signed)
 return arr,float(abs(ft[1:]).max())
def phase_distance_one(N,z,w):return np.abs((w[:,0]*z[1]-w[:,1]*z[0]+N//2)%N-N//2)
for N,pairs,tests in [(41,780,2000),(1681,24000,300)]:
 W,bias=makeW(N,pairs)
 assert bias<1/32
 worst=1.
 for _ in range(tests):
  t=[divmod(rng.randrange(1,N*N),N) for j in range(3)]
  mask=np.logical_and.reduce([phase_distance_one(N,z,W)*40>=N for z in t])
  worst=min(worst,float(mask.mean()))
 assert worst>1-3*(1+3/32)/(4*np.cos(np.pi/10)**2)
 print('N=%d; distinct panel=%d; all %d nontrivial Fourier biases max %.8f; min good fraction over %d triples %.7f'%(N,len(W),N*N-1,bias,tests,worst))
N=7;m=N*N;eps=1/32; inv2=pow(2,-1,N)
def T(v):
 x,y=v
 out=np.zeros((N,N),complex)
 for j in range(N):out[(j+x)%N,j]=np.exp(2j*pi*((inv2*x*y+y*j)%N)/N)
 return out
vs=list(product(range(N), repeat=2));ids=np.eye(N);Ts={v:T(v) for v in vs}
f=np.array([rng.random()+1j*rng.random() for v in vs]).reshape(N,N)
X=sum(f[v]*np.kron(Ts[v],Ts[v].conj().T) for v in vs)
worst=0.;neutral=np.zeros((m,m))
for v in vs[1:]:
 J=np.kron(Ts[v],ids)+np.kron(ids,Ts[v]);Y=J@X-X@J
 LHS=np.vdot(Y,Y).real/(N*N);rhs=0.
 for i,a in enumerate(vs):
  b=((a[0]+v[0])%N,(a[1]+v[1])%N);j=b[0]*N+b[1]
  mu=4*sin(pi*((v[0]*a[1]-v[1]*a[0])%N)/N)**2
  rhs+=mu*abs(f[b]-f[a])**2
  neutral[i,i]+=mu/(m-1);neutral[j,j]+=mu/(m-1);neutral[i,j]-=mu/(m-1);neutral[j,i]-=mu/(m-1)
 worst=max(worst,abs(rhs-LHS))
ev=np.linalg.eigvalsh(neutral);assert all(abs(ev[:2])<1e-10) and ev[2]>0.1 and worst<2e-11
print('explicit Weyls at toy N=7: all 48 commutator identities abs err %.3g; neutral eigenvalues 0,0,%.8f,...'%(worst,ev[2]))
def ge(k):return abs(k[0])<=4 and k[1]*k[1]<=2*(4-abs(k[0]))**2
G=[k for k in product(range(-6,7),repeat=2) if ge(k)]
jumps=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
def step(k,h):return 3*k[0]+2*k[1]+h[0],4*k[0]+3*k[1]+h[1]
badalias=0
for k in G:
 for target in G:
  for h in jumps:
   u=step(k,h)
   badalias+=u!=target and all((u[i]-target[i])%41==0 for i in (0,1))
ret=0;escaped=0
for a in G:
 for hs in product(jumps,repeat=5):
  k=a;inside=True
  for h in hs:k=step(k,h);inside=inside and ge(k)
  if ge(k):ret+=1;escaped+=not inside
assert (len(G),badalias,ret,escaped)==(47,0,9,0)
print('green mask: vertices=%d, ordered alias checks=%d with %d defects; %d paths, returns=%d reentries=%d'%(len(G),len(G)**2*5,badalias,len(G)*5**5,ret,escaped))
