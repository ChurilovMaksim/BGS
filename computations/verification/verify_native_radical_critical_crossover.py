if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""True raw 32-mode field, full closed-integer second derivatives including cyclic return, true finite Weyl impulse, entire small radical group, and exact tent tail."""
from fractions import Fraction as Q
import numpy as np, itertools as it, math,json
from collections import Counter
cc=Counter();mx={};T=(3,2,4,3);U=(3,-4,-2,3);I=(1,0,0,1)
def ck(x,k):
 if not x:raise AssertionError(k)
 cc[k]+=1
def near(x,y,k,tol=4e-10):
 r=float(abs(x-y));mx[k]=max(mx.get(k,0),r);ck(r<tol*(1+abs(y)),k)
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
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def mod(x,q):return tuple(j%q for j in x)
R={0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2};a={}
for x,y in it.product(range(-9,10),(-1,0,1)):
 if not y:r=2000*(abs(x)==7)+100*R.get(x,0)-400*(x==0);i=5*(R.get(x+1,0)-R.get(x-1,0))
 else:r=-3*R.get(x,0);i=-4*y*R.get(x,0)
 if r or i:a[x,y]=complex(r,i)/4000
ck(len(a)==32 and all(a[-x,-y]==c.conjugate() for (x,y),c in a.items()),'actual-centered-Hermitian-32-raw-coefficients')
# All orbit coincidences are exhausted by at most ±7 steps: rank-9 diamond => five suffices.
groups={}
for x,c in a.items():
 orbit=frozenset(v for v in a if any(Mx(powm(T,k),x)==v or Mx(powm(T,k),v)==x for k in range(8)))
 groups[orbit]=sum(a[v] for v in orbit)
nu=sum(abs(c)**2 for c in groups.values());near(nu,Q(6603300-112,4000**2),'actual-native-both-signed-one-lag-alignment')
def e(y,q):return np.exp((2j*np.pi/q)*(y%q))
def traj(x,q,m):
 Y=[]
 for _ in range(m):x=mod(Mx(U,x),q);Y.append(x)
 return Y
def closings(m):
 powers=[powm(T,h) for h in range(m+1)];A=tuple(I[i]-powers[m][i] for i in range(4));den=A[0]*A[3]-A[1]*A[2];adj=(A[3],-A[1],-A[2],A[0]);ls={}
 for h in range(1,m):
  K=[]
  for b in a:
   v=Mx(powers[m-h],b)
   for d in a:
    w=Mx(adj,add(v,d))
    if w[0]%den or w[1]%den:continue
    u=(w[0]//den,w[1]//den);p=sub(u,d);r=Mx(powers[h],u)
    ck(u==add(Mx(powers[m-h],add(r,b)),d),'exact-entire-two-impulse-cyclic-integer-flight')
    K.append((d,b,p,r))
  ls[h]=K
 return ls
def direct_second(Y,q,ls,N):
 m=len(Y)
 ph=[{v:e(dot(v,y),q) for v in a} for y in Y]
 # direct noncommuting two-sided finite group derivatives, including cyclic alias across endpoint.
 z=sum(-.5*sum(abs(c)**2*abs(1-p[v])**2 for v,c in a.items()) for p in ph)
 cross=0j
 for j in range(m):
  for k in range(j+1,m):
   for d,b,p,r in ls[k-j]:
    f=np.exp(1j*np.pi*((det(d,p))%(2*N))/N);g=np.exp(1j*np.pi*((det(b,r))%(2*N))/N)
    cross-=a[d]*a[b]*(f-ph[j][d]*f.conj())*(g-ph[k][b]*g.conj())
 return z+cross
def eff(Y,q):
 return -sum(abs(c)**2*sum(abs(1-e(dot(next(iter(orb)),y),q))**2 for y in Y) for orb,c in groups.items())/2
for q,ms in [(41,(20,25,30,35)),(1681,(205,))]:
 P=5*q//41
 for m in ms:
  ls=closings(m)
  ck(sum(map(len,ls.values()))==4,'only-four-oriented-signed-integer-orbit-rails-in-entire-period')
  for x in [(0,0),(1,0),(0,1),(2,5),(11,12),(30,33),(37,17)]+([(41,0),(0,41),(137,1235)] if q>41 else []):
   Y=traj(x,q,m);ck(Y[-1]==x,'true-torsion-date-calendar-closes')
   z=direct_second(Y,q,ls,q)
   near(z,eff(Y,q),'whole-original-twisted-Weyl-period-second-coefficient-vs-positive-orbit-action')
   if x!=(0,0) and abs(z)>1e-4:cc['wrongly-frozen-untranslated-kick-negatives']+=1
   for v in a:
    for j in (0,m//2,m-2):ck(dot(Mx(T,v),Y[j+1])%q==dot(v,Y[j])%q,'later-character-relative-chronology')
 # direct character-space average (entire dual q-plane for q=41, exact orbit counting for 1681).
 for orb in groups:
  v=next(iter(orb));v0=v;path=[]
  for j in range(P):
   path.append(mod(v,q));v=mod(Mx(T,v),q)
  ck(mod(v0,q)==v and len(set(path))==P,'full-actual-dual-orbit-period-orthogonality')
  if q==41:
   grid=np.arange(q*q);xx=grid//q;yy=grid%q
   h=sum(np.exp((2j*np.pi/q)*((xx*l+yy*k)%q)) for l,k in path)/P
   near(np.mean(abs(h)**2),1/P,'complete-radical-dual-plane-empirical-variance')
   ck(abs(h[0]-1)<2e-15 and max(abs(h))>.99 and np.std(abs(h))>.02,'exceptional-zero-and-short-orbit-negative-control')
# Full actual physical one-site impulse in noncommutative Weyl matrix, not a phase character average.
N=41;j=np.arange(N);I0=np.eye(N)
def we(v):
 x,y=v;return e(0,N)*np.exp(1j*np.pi*x*y/N)*np.roll(I0,x,axis=0)@np.diag(np.exp(2j*np.pi*y*j/N))
W={v:we(v) for v in a};A=sum(a[v]*W[v] for v in a)
def spec(H):return np.linalg.eigh(H)
def expU(E,s):
 h,R=E;return (R*np.exp(1j*s*h))@R.conj().T
EA=spec(A)
for u in [(0,0),(1,0),(2,6),(31,17),(15,15),(9,2)]:
 Au=sum(a[v]*e(dot(v,u),N)*W[v] for v in a);Eu=spec(Au);q2=-.5*np.trace((A-Au)@(A-Au)).real/N
 for s in (.05,.02,.01):
  z=np.trace(expU(EA,s)@expU(Eu,-s))/N
  ck(abs(z-(1+s*s*q2))<s**3,'true-finite-quadratic-one-impulse-complex-unitary-absolute-remainder')
  near(q2,-.5*sum(abs(c)**2*abs(1-e(dot(v,u),N))**2 for v,c in a.items()),'finite-Weyl-chronology-one-site-no-spurious-scalar')
def w(t):return max(Q(0),4-16*abs(t-Q(3,2)))**2
def bare(q):
 z=Q(0)
 for l,h,c in [(q//4,3*q//10,Q(5,4)),(3*q//10,7*q//20,Q(7,4))]:
  s1=(h*(h+1)-l*(l+1))//2;s2=(h*(h+1)*(2*h+1)-l*(l+1)*(2*l+1))//6
  z+=256*(Q(25,q*q)*s2-2*c*Q(5,q)*s1+c*c*(h-l))
 return z
# Exact stable polynomial q^2 W = cubic in q for q=1 mod20; interpolate and cross-check many levels.
def interp(X,Y):
 co=[Q(0)]*4
 for k,x in enumerate(X):
  h=[Y[k]]
  for n,a0 in enumerate(X):
   if k==n:continue
   b=[Q(0)]*(len(h)+1)
   for i,z in enumerate(h):b[i]-=Q(a0,x-a0)*z;b[i+1]+=Q(1,x-a0)*z
   h=b
  co=[u+v for u,v in zip(co,h)]
 return co
X=[41**n for n in range(1,5)];co=interp(X,[q*q*bare(q) for q in X])
for n in range(1,33):
 q=41**n;ck(sum(co[k]*q**k for k in range(4))==q*q*bare(q),'complete-41-tower-geometric-tent-rational')
 if n<4:ck(bare(q)==sum((w(Q(5*k,q)) for k in range(q//4,7*q//20+2)),Q(0)),'explicit-arithmetic-slice-full-clock-sum')
s0=(1-Q(1,41)**2)*sum(co[k]*Q(41)**(k-2)/(1-Q(41)**(k-4)) for k in range(4))
ck(s0==Q(157511996,7245215),'closed-infinite-positive-profile-zero-intensity-value')
bs=[]
for b in (0,.5,1,2,5,10,15):
 z=0
 for h in range(3):
  q=41**(h+1);k=np.arange(q//4,7*q//20+2)
  if h:k=k[k%41!=0]
  t=5*k/q;z+=sum(np.maximum(0,4-16*abs(t-1.5))**2*np.exp(-nu*b*t))/41**(2*h)
 bs.append(z)
ck(all(x>y for x,y in zip(bs,bs[1:])) and bs[-1]<.005,'true-weight-nontrivial-strict-positive-crossover')
print(json.dumps(dict(source='358497db1bc99e0c7e3f81264ecbffac63c9c78a11b978fb3da0bdaace9352b1',status='PASS',checks=dict(cc),total=sum(cc.values()),max_error=mx,finite_slice_profile=bs),indent=2,sort_keys=True))
