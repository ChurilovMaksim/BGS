"""Finite controls only. Physical phase convention: W(l,k)=(-1)^(lk) T(l,k)."""
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import product,combinations
import math,cmath,json,random
import numpy as np
import scipy.linalg as la
from sympy import Matrix
checks=Counter(); negs=[]
def ck(cond,c):
 if not cond: raise AssertionError(c)
 checks[c]+=1
def ac(x,y):return (x[0]+y[0],x[1]+y[1])
def cm(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
D=defaultdict(lambda:(F(0),F(0)))
def ins(k,l,r=0,i=0): D[k,l]=ac(D[k,l],(F(r),F(i)))
r=defaultdict(F)
for i,a in ((0,F(1)),(-7,F(-1,2)),(7,F(-1,2))):
 for j,b in ((0,F(1)),(-1,F(1,2)),(1,F(1,2))):r[i+j]+=a*b
ins(-7,0,F(1,2));ins(7,0,F(1,2));ins(0,0,F(-1,10))
for j,x in r.items():
 ins(j,0,x/10);ins(j+1,0,0,-x/200);ins(j-1,0,0,x/200)
 for l in (-1,1):ins(j,l,x*((-1) if j%2 else 1)*F(-3,1000),x*((-1) if j%2 else 1)*F(-4*l,1000))
D={k:v for k,v in D.items() if v!=(0,0)};ck(len(D)==32 and (0,0) not in D,'32 centered modes')
def T(u):return 3*u[0]+2*u[1],4*u[0]+3*u[1]
V=sum(a*a+b*b for a,b in D.values()); lag=[]
for u,x in D.items():
 v=u
 for d in range(1,15):
  v=T(v);w=(-v[0],-v[1]);
  if w in D:lag.append((d,u,w)); V+=2*cm(x,D[w])[0]
ck(V>F(2,5),'positive variance'); ck(all(d==1 for d,_,_ in lag),'actual orbit lag');
T0=Matrix([[3,2],[4,3]]);I=Matrix.eye(2); rr=random.Random(301762)
def dh(n,h):
 if h%5:return 1
 j=1;h//=5
 while j<n and not h%41:j+=1;h//=41
 return 41**j
def pmat(T,h,N):
 s=I;k=T%N
 while h:
  if h%2:s=s*k%N
  k=k*k%N;h//=2
 return s
for n in range(1,6):
 N=41**n
 for h in list(range(1,36))+[5*(41**j)*a for j in range(n) for a in range(1,8)]+[rr.randrange(1,2*N) for _ in range(55)]:
  P=pmat(T0,h,N);d=dh(n,h);ck(math.gcd(int((P+I).det()),N)==1,'anti invertible');ck(math.gcd(N,*(int(c) for c in P*P-I))==d,'Gauss depth')
 for u in D:
  v=Matrix(u);P0=5*41**(n-1);ck((pmat(T0,P0,N)*v-v)%N==Matrix([0,0]),'orbit closes');ck((pmat(T0,P0//5,N)*v-v)%N!=Matrix([0,0]),'period 5 factor');
  if n>1:ck((pmat(T0,P0//41,N)*v-v)%N!=Matrix([0,0]),'full 41-adic depth')
# Fractional conjugation kernel on *all* Weyls and actual return-support cardinality.
N=41;j=np.arange(N);x,y=np.meshgrid(j,j,indexing='ij');M=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
def W(l,k):
 B=np.zeros((N,N),complex);B[j,(j+l)%N]=np.exp((2j*np.pi/N)*((k*(2*j+l))%(2*N))/2);return B
ck(np.max(np.abs(M@M.conj().T-np.eye(N)))<1e-12,'unitary')
for u in D:
 k,l=u;v=T(u);ck(np.max(np.abs(M@W(l,k)@M.conj().T-W(v[1],v[0])))<1e-11,'actual midpoint Egorov')
for h in (1,3,5,7,10):
 B=np.linalg.matrix_power(M,2*h);d=dh(1,h)
 for k in range(N):
  for l in range(N):
   z=sum(B[(j+l)%N,j]*np.exp((2j*np.pi/N)*((k*(2*j+l))%(2*N))/2));ck(abs(abs(z)-(d if k%d==0 and l%d==0 else 0))<1e-10,'bare signed Gauss support')
# Same-grid anti division and comparison of genuine two-time folded Fourier lift with the unfurled kernel.
Tt=np.array(T0.T).astype(np.int64); actual=[]
for h in (1,2,3,5):
 L=T0**h+I;den=int(L.det());adj=L.adjugate();U=(T0.T**h+I).adjugate();
 vecs={(int(v[0])%den,int(v[1])%den) for i in range(-4,5) for j0 in range(-3,4) for v in [U*Matrix([i,j0])]} 
 for vx,vy in sorted(vecs)[::max(1,len(vecs)//5)][:6]:
  X=np.array([vx,vy]);Q=np.eye(N,dtype=complex);R=Q.copy();p=X.copy();cur={u:u for u in D};ss=.211/np.sqrt(h)
  for t in range(2*h):
   A=np.zeros_like(Q);AA=np.zeros_like(Q)
   for (k,l),c in D.items():
    z=complex(*map(float,c));z1=z*cmath.exp(2j*np.pi*(int((k*p[0]+l*p[1])%den))/den);A+=z1*W(l,k);k1,l1=cur[k,l];z2=z*cmath.exp(2j*np.pi*((k1*vx+l1*vy)%den)/den);AA+=z2*W(l1,k1);cur[k,l]=T(cur[k,l]);
   ck(np.max(np.abs(AA-AA.conj().T))<1e-11,'true kick Hermitian');Q=Q@la.expm(1j*ss*A)@M;R=R@la.expm(1j*ss*AA);p=(Tt@p)%den
  BB=np.linalg.matrix_power(M,2*h);ck(np.max(np.abs(Q-R@BB))<1e-10,'unchanged chronological comb product'); actual.append([h,round(abs(np.trace(Q))**2,9)])
 # even 2- and 4-letter alias flags in the static quotient, independent brute sample.
 for _ in range(300):
  v=Matrix([0,0]);a=Matrix([0,0]);b=Matrix([0,0]);
  for ij in range(4):
   u=Matrix(rr.choice(list(D)));t=rr.randrange(2*h);v+=T0**t*u
   if t<h:a+=T0**t*u
   else:b+=T0**(t-h)*u
  ck((adj*v)%den==(adj*(a-b))%den,'true anti folded sign')
  if (adj*(a+b))%den!=(adj*v)%den and 'wrong periodic sign' not in negs:negs.append('wrong periodic sign')
# Exact 41-adic canonical weights and nonempty strict tent.
ww=lambda u:16*max(F(0),1-4*abs(2*u-F(3,2)))**2
partial=sum(F(1,41**(2*k))*sum(ww(F(5*j,41**(k+1))) for j in range(max(1,5*41**(k+1)//40),7*41**(k+1)//40+1) if k==0 or j%41) for k in range(3));ck(partial>0,'nonzero full band arithmetic signal');
ck(len(negs)==1,'false sign rejected');ck(np.max(abs(W(1,1)-(-W(1,1))))>1,'dropped half-phase rejected');ck(abs(np.trace(M@M))**2<2 and dh(1,5)**2==1681,'constant-depth surrogate rejected')
print(json.dumps({'checks':dict(checks),'total':sum(checks.values()),'native_variance':str(V),'lag1_ordered_matches':len(lag),'partial_bare_canonical_k012':str(partial),'finite_physical_anti_examples':actual,'negative_controls':negs+['midpoint sign','constant Gauss depth'],'scope':'finite arithmetic, gate and comb controls, not proof of asymptotic'},sort_keys=True,indent=2))
