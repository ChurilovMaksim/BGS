"""Replays both true native finite rank thresholds and adverse local moves."""
import json, math, itertools as it
import numpy as np
from scipy.linalg import block_diag,expm
from scipy.optimize import brentq
from fractions import Fraction as F
def w(t):return max(0,4-16*abs(t-F(3,2)))**2
def wt(t):return np.maximum(0,(4-16*abs(t-1.5)))**2
N=41; x=np.arange(N); roots=np.exp(2j*np.pi*x/N); I=np.eye(N)
M=roots[(-pow(8,-1,N)*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))%N]/np.sqrt(N)
co=lambda j,z:np.cos(2*np.pi*j*z/N)
si=lambda j,z:np.sin(2*np.pi*j*z/N)
r=lambda z:(1-co(7,z))*(1+co(1,z))
A=np.diag(co(7,x)+r(x)/10+r(x)*si(1,x)/100-.1).astype(complex)
for i in x:
 j=(i+1)%N;v=complex(-3,-4)/5*r((i+pow(2,-1,N))%N)/200
 A[i,j]=v;A[j,i]=v.conjugate()
U=expm(1j*N*1e-80*A)@M
powm=[I]
for j in range(5):powm.append(powm[-1]@M)
gamma=powm[5][0,0];assert np.linalg.norm(powm[5]-gamma*I)<1e-11
centres=np.exp(1j*(np.angle(gamma)+np.arange(5)*2*np.pi)/5)
V=np.zeros((N,3),complex)
for c in centres:
 P=sum(powm[j]*c.conjugate()**j for j in range(5))/5
 lam,B=np.linalg.eigh((P+P.conj().T)/2)
 V+=B[:,-3:]/np.sqrt(5)
assert np.linalg.norm(V.conj().T@V-np.eye(3))<1e-11
P=V@V.conj().T
m=np.arange(52,72);ww=wt(m/N)
def band(t):
 X=(I+np.expm1(2j*np.pi*t/25)*P)@U;e=np.linalg.eigvals(X)
 return np.sum(ww*abs((e[:,None]**m).mean(axis=0))**2)
v0,ve=band(0),band(1);hit=brentq(lambda t:band(t)-8/3,0,1)
assert v0>21 and ve<1.78 and abs(band(hit)-8/3)<2e-10
S=sum(w(F(5*k,41)) for k in range(11,15)); assert S==F(35648,1681)
theta=F(22,7);h=F(15,41)
res=sum(w(F(5*k,41))*((1-2*h)**2+h*(1-h)*(theta*(F(2*k,25)-1))**2) for k in range(11,15))
off=(F(41,5)*F(8,3)/40 + F(16,1680)+F(8,3*1681)+F(16,1681**2))
assert res<F(1681,1000) and off<F(558,1000)
eps=F(2123,250000); floors=[S*(1-F(10*k,41)-eps)**2 for k in range(3)]
assert floors[1]>F(1185,100) and floors[2]>F(538,100)
phys=0
for n in range(1,25):
 delta=F(8,5)*41**(2*n)/(F(628,100)*10**80)
 assert delta<F(67,100000)
 E=11*delta;assert 16*E/(1-E)<F(12,100)
 phys+=1
# Digit-free exact arithmetic over the Fourier comb at physical n=1,2.
track=0
for n in (1,2,3):
 size=41**n; T0=5*41**(n-1)
 clocks=[T0//41**j for j in range(n)]
 for num in (0,1,3):
  zz=complex(np.exp(2j*np.pi*num/25))
  vals=[]
  for k in range(5*size//4,7*size//4+1):
   bare=sum(8*ll for ll in clocks if not k%ll)+1
   p=(bare+3*T0*(zz**(k//T0)-1) if not k%T0 else bare)/size
   vals.append(float(w(F(k,size)))*abs(p)**2)
  if num==1:assert sum(vals)<2.24
  if num==0:assert sum(vals)>21
  track+=1
# True interlacing weights and true rank-one endpoint spectrum, including a noninterlacing adverse row.
rng=np.random.default_rng(551);inv=badrows=0
def weights(a,b):
 z=np.exp(1j*a);y=np.exp(1j*b);eta=np.exp(1j*sum(b-a))
 return np.array([np.prod(t-y)/((1-eta)*t*np.prod(t-np.delete(z,j))) for j,t in enumerate(z)]),eta
for L in range(2,18):
 for k in range(12):
  step=2*np.pi/L; good=rng.uniform(-.05,.05,L)
  a=np.arange(L)*step+good*step;b=(np.arange(L)+.28)*step
  q,eta=weights(a,b); assert min(q.real)>0 and max(abs(q.imag))<3e-13 and abs(sum(q)-1)<3e-13
  d=np.sqrt(q.real);X=(np.eye(L)+(eta-1)*np.outer(d,d))@np.diag(np.exp(1j*a))
  Z=np.linalg.eigvals(X)
  assert max(min(abs(u-Z)) for u in np.exp(1j*b))<3e-13;inv+=1
  if L>=3:
   bb=b.copy();bb[1]=b[0]+.02*step
   q,_=weights(a,bb);assert min(q.real)<-1e-5;badrows+=1
# All-band DFT estimate for sparse bad teeth / selected near displacements, no frequency selection.
dfs=0
for L in (5,10,25,55,100):
 D=8.2; size=round(L*D);ma=np.arange(math.ceil(size*1.25),math.floor(size*1.75)+1);weight=np.sqrt(wt(ma/size))
 baseline=D*np.arange(L); Tscale=lambda d:np.exp(2j*np.pi*np.outer(d,ma)/size).sum(axis=0)/size
 for j in range(30):
  mask=rng.random(L)>.15;dist=rng.uniform(-.05,.05,L);step=D/25
  correction=3*(Tscale(baseline[mask]+step)-Tscale(baseline[mask]+dist[mask]))-3*(Tscale(baseline+step)-Tscale(baseline))
  rms=np.mean((dist*mask)**2)**.5
  c0=4*3*(L/size)*(size/(2*L)+2)**.5
  bound=c0*(np.expm1(7*np.pi*.05/2)/.05*rms+2*np.sqrt(1-mask.mean()))
  assert np.linalg.norm(weight*correction)<=bound+1e-12;dfs+=1
print(json.dumps(dict(literal_N41_finite_comparison=dict(original=float(v0),three_tied_ray_endpoint=float(ve),
 true_target_bracketing_grid_phase=float(hit),analytic_finite_kick_guard='roundoff-invisible, direct original tau=1e-80; all-level proof separate'),
 exact_uniform_two_port_floors=list(map(float,floors)),exact_twisted_four_clock_upper=float(res),
 exact_off_clock_upper=float(off),literal_coupling_displacement_gates=phys,
 complete_unmasked_bare_clock_bands=track,rank_one_true_interlacing_replays=inv,
 noninterlacing_counterexamples=badrows,full_weighted_DFT_displacement_replays=dfs),indent=2))
