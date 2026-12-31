from fractions import Fraction as F
import math,json
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
r={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
coef={}
for k in range(-9,10):
 v=(100*r.get(k,0)+2000*(abs(k)==7)-400*(k==0),-5*(r.get(k-1,0)-r.get(k+1,0)))
 if v!=(0,0):coef[0,k]=v
for a in [1,-1]:
 for k,v in r.items():coef[a,k]=(-3*v,-4*a*v)
assert len(coef)==32
l1=sum(abs(u)+abs(v) for u,v in coef.values())
assert l1==4744 and l1<8000
def matmul(A,B,N):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
def powmat(A,m,N):
 R=((1,0),(0,1))
 while m:
  if m&1:R=matmul(R,A,N)
  A=matmul(A,A,N);m//=2
 return R
def mv(A,v,N):return tuple(sum(A[i][k]*v[k] for k in range(2))%N for i in range(2))
S=((3,4),(2,3));ID=((1,0),(0,1))
orders=0
for n in range(1,31):
 N=41**n; T=5*N//41
 assert powmat(S,T,N)==ID
 for v in coef:
  vv=tuple(x%N for x in v)
  assert mv(powmat(S,T//5,N),vv,N)!=vv
  if n>1:assert mv(powmat(S,T//41,N),vv,N)!=vv
  orders+=1
finite=[]
for n in range(1,31):
 N=41**n;T=5*N//41;a=F(N*N,10**80);delta=F(N,10**80)
 H=(F(T)/(1+a)).__floor__()
 s=math.isqrt(H); Sceil=s+(s*s<H)
 assert H>=1 and s>=1
 err=T*(2*delta/s+16*delta*delta*Sceil)
 if n<=29:assert err<F(1,500)
 else:assert err>1
 finite.append(dict(n=n,H=str(H),error_upper=float(err)))
# Actual finite matrix formula copied from the independently maintained TRACE1973 replay.
def native(N):
 A=np.zeros((N,N),complex);M=np.zeros((N,N),complex);i8=pow(8,-1,N)
 def rel(t):return (1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
 for x in range(N):
  t=x/N
  A[x,x]+=np.cos(14*np.pi*t)+rel(t)/10+rel(t)*np.sin(2*np.pi*t)/100-0.1
  off=(-3-4j)*.001*rel(t+.5+1/(2*N))
  A[x,(x+1)%N]+=off;A[(x+1)%N,x]+=off.conjugate()
  for y in range(N):M[x,y]=np.exp(2j*np.pi*((-i8*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
 return A,M
N=41;T=5;A,M=native(N)
assert abs(np.trace(np.linalg.matrix_power(M,T))/N)>1-1e-12
rng=np.random.default_rng(1081);matrix=0; ratio=0
norm2=lambda X:np.linalg.norm(X,'fro')/np.sqrt(N)
for H in range(1,T+1):
 AH=np.zeros_like(A);BH=np.zeros_like(A);cur=A.copy()
 for j in range(H):
  AH+=cur/H;BH+=(H-1-j)*cur/H;cur=M@cur@M.conj().T
 assert norm2(A-AH-BH+M@BH@M.conj().T)<1e-10
 for delta in [.0001,.001,-.017,.09,.3]:
  UP=expm(-1j*delta*BH)@expm(1j*delta*A)@M@expm(1j*delta*BH)
  bound=2*abs(delta)/np.sqrt(H)+16*delta*delta*np.sqrt(H)
  assert norm2(UP-M)<=bound+1e-10
  assert abs(np.trace(np.linalg.matrix_power(UP,T))/N)>=1-T*bound-1e-10
  matrix+=1
  # Pair comparison at same unitary left multiplier, positive root ratio.
  v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
  V=np.eye(N)+(np.exp(1j*rng.uniform(-np.pi,np.pi))-1)*np.outer(v,v.conj())
  a,b=.3,1.3;Cq,Aq=np.exp(-(b-a)/N),np.exp(-(b+a)/N)
  z=np.exp(2j*np.pi*np.arange(2048)/2048)
  def Z(X):
   vals=np.linalg.eigvals(X);w=vals[:,None]*z[None,:]
   return np.mean(np.exp(-2*a+2*np.sum(np.log(abs(1-Cq*w))-np.log(abs(1-Aq*w)),axis=0)))
  diff=abs(Z(V@UP)-Z(V@M))
  assert diff<=np.log((b+a)/(b-a))*N*bound+1e-10
  ratio+=1
# Exact-shaped modulated Fourier projection on arbitrary origin-only spectra.
fourier=0;maxerr=0
for _ in range(100):
 N=int(rng.integers(3,60));m=int(rng.integers(1,2*N));h=float(rng.uniform(.4,2))
 LL=float(rng.uniform(.1,10));M=max(m+3,int(np.ceil(15*N/h)))
 eig=np.exp(1j*rng.uniform(-np.pi,np.pi,N));ks=np.arange(-M,M+1)
 coeff=np.array([np.sum(eig**k)/N*np.exp(-h*abs(k)/N) for k in ks])
 kernel=np.exp(1j*np.pi*(ks-m)*LL/N)*np.sinc((ks-m)*LL/N)
 X=np.arange(2*M+3)/(2*M+3)
 Y=np.exp(2j*np.pi*np.outer(X,ks))@(coeff*kernel)
 got=np.mean(Y*np.exp(-2j*np.pi*m*X))
 ref=np.mean(eig**m)*np.exp(-h*m/N)
 err=abs(got-ref);assert err<2e-12
 maxerr=max(maxerr,err);fourier+=1
# Exact positive single-scalar separation from convex lower and CUE variance upper.
alpha=F(5,41);h=1/alpha;d=F(1,10);cr=F(499,500)
assert d+2+2*F(22,7)*alpha+2*d*alpha<3
gap=d*d/F(8)*(cr*cr/F(27)-2/(h*h))
assert gap==F(81070681,9077400000000) and gap>F(1,120000)
conv=0
for _ in range(500):
 x=np.exp(rng.uniform(-8,8,50))
 w=rng.dirichlet(np.ones(50));x=x/(w@x)
 dd=float(rng.uniform(.01,2));E=w@np.exp(-dd*x);meanabs=w@abs(x-1)
 lower=np.exp(-dd)+dd*dd*np.exp(-dd)*meanabs*meanabs/8
 upper=np.exp(-dd)+dd*dd/2*(w@((x-1)**2))
 assert E>=lower-1e-12 and E<=upper+1e-12
 conv+=1
# Direct unheated bare finite scalar at fixed probe (independent of Haar formula).
N=41;_,M=native(N);vals=np.linalg.eigvals(M)
z=np.exp(2j*np.pi*np.arange(8192)/8192);Cq,Aq=np.exp(-float(h)/N),np.exp(-float(h+d)/N)
W=vals[:,None]*z[None,:]
Zbare=float(np.mean(np.exp(-float(d)+2*np.sum(np.log(abs(1-Cq*W))-np.log(abs(1-Aq*W)),axis=0))))
Zcue=float(np.exp(-float(d))*(1+(Aq-Cq)**2*(1-Cq**(2*N))/((1-Aq*Aq)*(1-Cq*Cq))))
assert Zbare-Zcue>float(gap)
# Reuse maintained native higher-level antecedents, independently replay scalar arithmetic.
N30=41**30;T30=5*N30//41;s30=F(N30,10**80);x30=2**20;L30=(F(x30)/s30).__floor__()
sqrtL=math.isqrt(L30)+(math.isqrt(L30)**2<L30);A=F(1151,1000)
assert L30<=T30 and L30*L30>N30 and L30*10**10<N30
block=A*s30*sqrtL+A*A*s30*s30*L30/2+(1+A*s30*L30)*(8*s30*s30*L30+2*s30**3*L30**2)
first30=(T30+L30)*block/L30
assert first30<F(24,1000)
lower30=1-first30**2/2
N31=41**31;b31=F(N31**3,10**160)*A*A*612**2/(4*F(9,10)**2)
assert b31<F(15,1000000)
Lbad31=2*F(15,1000000)*249*F(5,41)
lower31=1-(2*F(22,7)/1600)**2/2-2*Lbad31
assert lower31>F(99666,100000)
N32=41**32;b32=F(N32**3,10**160)*A*A*149**2/(4*F(999,1000)**2)
assert b32<F(5,100)
Lbad32=F(40,41)*(F(1,10)+F(1,40))+F(1,N32);assert Lbad32<F(122,1000)
lower32=1-2*F(122,1000)-(F(44,7)/200)**2/2
assert lower32==F(185099,245000) and lower32>F(1511,2000)
lower33=1-F(751,10000) # exact TRACE825 input
assert lower33==F(9249,10000)
cstar=F(1511,2000);assert min(lower30,lower31,lower32,lower33,cr)>cstar
assert d+2+2*F(22,7)*alpha+2*d*alpha<F(29,10)
assert F(11,4)**3/F(11,10)==F(605,32)
gap_all=d*d/F(8)*(cstar*cstar*F(32,605)-2/(h*h))
gap_33=d*d/F(8)*(lower33*lower33/F(21)-2/(h*h))
assert gap_all==F(56676401,101700500000000) and gap_all>F(1,2000000)
assert gap_33==F(12933155227,941360000000000) and gap_33>F(1,75000)
print(json.dumps(dict(raw_gaussian_l1=l1,exact_bare_orders=orders,literal_direct_levels=29,worst_literal_error=max(x['error_upper'] for x in finite[:-1]),first_unproved_simple_bound=finite[-1],native_small_matrix_tests=matrix,flow_ratio_coupling=ratio,modulated_projection=fourier,max_projection_error=maxerr,convex_remainder=conv,exact_scalar_gap_direct=str(gap),actual_bare_N41_scalar_gap=Zbare-Zcue,imported_native_return_levels=[30,31,32,33],first30_chord_bound=float(first30),first31_trace_lower=float(lower31),first32_trace_lower=str(lower32),first33_trace_lower=str(lower33),exact_scalar_gap_all33=str(gap_all),exact_scalar_gap_33=str(gap_33),pass_all=True),indent=2))
