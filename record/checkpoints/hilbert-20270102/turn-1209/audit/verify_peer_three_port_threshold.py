"""Independent finite adverse replay of 747c1bde, no external data."""
import numpy as np,itertools as it,math,json
from fractions import Fraction as F
from collections import Counter
if not __debug__: raise RuntimeError('fail closed')
c=Counter(); ex={}
def ck(s,t):
 if not t:raise ArithmeticError(s)
 c[s]+=1
def w(t): return max(0,4-16*abs(t-F(3,2)))**2
T=5;N=41; pi22=F(22,7);ks=range(11,15);weights=[w(F(5*k,41)) for k in ks]; h=F(15,41)
ck('four_weights',weights==[F(x,1681) for x in (3600,19600,11664,784)])
for r,b in [(0,F(8,3)),(1,F(1185,100)),(2,F(538,100))]:
 ck('arbitrary_rank_floor',sum(weights)*(1-F(10*r,41)-F(8492,10**6))**2>b)
ep=sum(z*((1-2*h)**2+h*(1-h)*(pi22*(F(2*k,25)-1))**2) for z,k in zip(weights,ks))
ck('twist_onsite_four_floor',ep<F(1681,1000))
off=F(41,5)*F(8,3)/40+F(16,1680)+F(8,3*1681)+F(16,1681**2)
ck('off_nonmultiples',off<F(558,1000) and ep+off<F(9,4))
for n in range(1,33):
 N=41**n; T=5*N//41
 ck('all_cycle_dimensions',sum(8*T//41**l for l in range(n))+1==N)
 W=F(965,10**7) if n==32 else F(5,41)*F(39,10**6)
 ck('telescope_literal_tower',2*pi22*14*W<=F(8492,10**6))
 if n<=24:ck('true_norm_displacement',F(16,10)*N*N/F(2*314,100*10**0)/10**80<F(67,100000))
 if n>1:
  for j in range(1,n):ck('nested_nonmultiple_trace',1+sum(8*T//41**l for l in range(j,n))==N//41**j)
rng=np.random.default_rng(746681)
N=41; T=5; M=np.zeros((N,N),complex)
for c0 in range(8):
 for j in range(5):M[5*c0+(j+1)%5,5*c0+j]=1
M[-1,-1]=1;fm=np.arange(52,72);wa=np.array([float(w(F(int(m),N))) for m in fm])
def traces(U):
 z=np.linalg.eigvals(U)
 return (z[:,None]**fm).mean(axis=0)
Q,_=np.linalg.qr(rng.normal(size=M.shape)+1j*rng.normal(size=M.shape))
tilde=Q@M@Q.conj().T
for r in (1,2,3):
 for u in range(20):
  V=np.linalg.qr(rng.normal(size=(N,r))+1j*rng.normal(size=(N,r)))[0]
  P=V@V.conj().T;W=np.eye(N)+V@np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi,r))-1)@V.conj().T
  B=np.concatenate([np.linalg.matrix_power(tilde,k)@V for k in range(T)],axis=1)
  g,ss,vt=np.linalg.svd(B,full_matrices=True);D=g[:,(ss>1e-10).sum():];Pr=D@D.conj().T
  ck('true_conjugated_dark_subspaces',len(D.T)>=N-r*T and np.linalg.norm(Pr@tilde-tilde@Pr)<1e-12 and np.linalg.norm((W-np.eye(N))@Pr)<1e-12)
  uu=traces(W@tilde)
  for k in ks:
   ck('arbitrary_port_at_four_real_times',abs(uu[k*T-fm[0]])>1-2*r*T/N-1e-11)
  if r<=2:ck('entire_weighted_time_band',(wa@abs(uu)**2)>float(sum(weights)*(1-F(10*r,41))**2)-1e-10)
eta=np.exp(2j*np.pi/25)
for v in [0,.25,.5,.75,1.]:
 W=np.eye(N,dtype=complex);ix=np.array([0,5,10]);W[ix,ix]=np.exp(2j*np.pi*v/25)
 tr=traces(W@M);expected=np.array([(1-h)+float(h)*np.exp(2j*np.pi*(m/T)*v/25) if m%T==0 else 1/N for m in fm],complex)
 ck('literal_primitive_cycle_twist',np.max(abs(tr-expected))<1e-12)
 ex[str(v)]=round(float(wa@abs(tr)**2),12)
ck('endpoints',ex['0']>8/3 and ex['1.0']<2.239)
for N in (41,121,1681,3403):
 for L in (1,5,8,19,30,119):
  if L>N:continue
  fm=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)
  wa=np.sqrt([float(w(F(int(m),N))) for m in fm]);p=np.arange(L);x=2*np.pi*p/L
  for eps in (.0001,.001,.1):
   d=rng.uniform(-eps,eps,L)
   c0=(np.exp(1j*x[:,None]*fm) * np.expm1((2j*np.pi/N)*np.outer(d,fm))).sum(axis=0)/N
   bound=4*L/N*math.sqrt(N/(2*L)+2)*math.expm1(7*np.pi/2*eps)
   ck('all_mode_dft_perturbed_clocks',np.linalg.norm(wa*c0)<bound+1e-12)
print(json.dumps(dict(total=sum(c.values()),checks=dict(c),actual41_bare_twist_path=ex),sort_keys=True,indent=2))
