"""Finite Haar covariance quadratures, actual boundary-ray updates, and true U41 trace/determinant calibration."""
import math,itertools,collections,json
import numpy as np
from scipy.linalg import block_diag
import mpmath as mp
if not __debug__: raise RuntimeError('fail closed')
cnt=collections.Counter(); examples={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 cnt[k]+=1
def vvec(th,N):
 m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1);A=np.maximum(0,4-16*abs(m/N-1.5))
 return A*np.mean(np.exp(1j*np.outer(th,m)),axis=0)*len(th)/N
# Direct Fourier quadrature of the full M-particle projection determinant.
for M in range(1,5):
 Q=31; yy=np.exp(2j*np.pi*np.arange(Q)/Q);z=yy[np.array(list(itertools.combinations(range(Q),M)))];pr=np.ones(len(z))/Q**M
 for i,j in itertools.combinations(range(M),2):pr*=abs(z[:,i]-z[:,j])**2
 for a in range(M,M+4):
  aa=abs((z**a).sum(axis=1))**2
  for d in range(M,M+4):
   dd=abs((z**d).sum(axis=1))**2;cov=pr@(aa*dd)-(pr@aa)*(pr@dd)
   ck('true_signed_CUE_covariance',abs(cov-(M**2*(a==d)-max(0,M-abs(a-d))))<2e-10)
# Exact positive native trace/det at N=41 without rounding away the literal kick.
mp.mp.dps=112;n=41;tau=mp.mpf('1e-80');roots=[mp.exp(2j*mp.pi*k/n) for k in range(n)]
A=mp.zeros(n);M0=mp.matrix([[roots[-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j)%n]/mp.sqrt(n) for j in range(n)] for i in range(n)])
for j in range(n):
 co=lambda h,z:mp.cos(2*mp.pi*h*z/n);sn=lambda h,z:mp.sin(2*mp.pi*h*z/n); r=lambda z:(1-co(7,z))*(1+co(1,z))
 A[j,j]=co(7,j)+r(j)/10+r(j)*sn(1,j)/100-mp.mpf('.1')
 val=mp.mpc(-3,-4)/5*r((j+pow(2,-1,n))%n)/200;A[j,(j+1)%n]=val;A[(j+1)%n,j]=mp.conj(val)
native=mp.expm(1j*n*tau*A)*M0;p1=sum(native[i,i] for i in range(n));det0=mp.det(native)
ck('true_U41_kick_resolved',mp.mpf('1e-100')<abs(p1-sum(M0[i,i] for i in range(n)))<mp.mpf('1e-74'))
# A small-dimensional illustration with the exact native log-prefix h=1,
# not a finite numerics substitute for the logarithmic asymptotic theorem.
rng=np.random.default_rng(413312);N=41;q=2;K=16;L=K//q;R1=8;R2=8;M=N-K-R1-R2
while True:
 G=rng.normal(size=(M,M))+1j*rng.normal(size=(M,M));V,R=np.linalg.qr(G);H=V@np.diag(np.diag(R)/abs(np.diag(R))); bulk=np.sort(np.angle(np.linalg.eigvals(H)))
 if abs(sum(np.exp(1j*bulk))-complex(p1))<1.4:break
bb=[mp.mpf(float(x)) for x in bulk]
# Low pair difference b=1/3 unfolded, use the same free rotation minimizing
# the *actual* cross term at the finite 41-dimensional band.
cent=np.repeat(np.arange(K//2)*2*np.pi/(K//2),2)+np.tile([-np.pi/(3*N),np.pi/(3*N)],K//2)
rot=np.argmin([np.real(np.vdot(vvec(bulk,N),vvec(cent+2*np.pi*j/256,N))) for j in range(256)])*2*np.pi/256
base=[mp.mpf(float(rot))+2*mp.pi*j/(K//2)+sgn*mp.pi/(3*N) for j in range(K//2) for sgn in (-1,1)]
gam=[base[2*j+b] for j in range(K//(2*q)) for b in (0,1)]
ck('physical_q_clock_split',len(gam)==L)
alpha2=mp.mpf('.123456789');alog=sum(bb)+sum(base)+mp.pi*(R1-1)+mp.pi*(R2-1)
alpha1=(mp.arg(det0)-alog-R2*alpha2)/R1
u=[2*mp.pi*j/R1 for j in range(R1)];g=mp.exp(-1j*alpha1)*(p1-sum(mp.exp(1j*x) for x in bb));y=g
for j in range(180):
 dd=[2*mp.re(y*mp.exp(-1j*uu)/(1j*R1)) for uu in u]
 ff=sum(mp.exp(1j*(a+b)) for a,b in zip(u,dd));err=abs(ff-g)
 if err<mp.mpf('1e-98'):break
 y+=g-ff
ck('true_native_complex_prefix_reserve',err<mp.mpf('1e-95'))
res=[alpha1+a+b for a,b in zip(u,dd)]+[alpha2+2*mp.pi*j/R2 for j in range(R2)]
fixed=bb+res;beta0=sum(gam)/L
zeta=[mp.mpf('3e-7')*(j-(L-1)/2) for j in range(L)]
def phasecurve(k,s):
 ph=[q*(beta0+2*mp.pi*k/K-zz)+eps for zz,eps in zip(gam,zeta)]
 ph[-1]-=sum(ph)
 return [g+s*f/q+2*mp.pi*j/q for g,f in zip(gam,ph) for j in range(q)]
def energies(a):return float(np.linalg.norm(vvec(np.asarray([float(x) for x in a]),N))**2)
high=np.array([energies(fixed+phasecurve(k,1)) for k in range(K)]);k=int(high.argmax())
xx=np.linspace(0,1,77);vals=[]
for s in xx:
 th=fixed+phasecurve(k,mp.mpf(float(s)))
 ck('actual_native_exact_det_and_first_trace_along_curve',abs(mp.exp(1j*sum(th))-det0)<mp.mpf('1e-92') and abs(sum(mp.exp(1j*x) for x in th)-p1)<mp.mpf('1e-91'))
 vals.append(energies(th))
vN=sum(np.maximum(0,4-16*abs(np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)/N-1.5))**2)/N
ck('finite_41_reference_bracketing',vals[0]<vN and vals[-1]>8/3)
examples['true_U41_h1_det_curve']=[round(vals[0],8),round(vN,8),round(vals[-1],8)]
examples['true_U41_resolved_prefix_kick_log10']=float(mp.log10(abs(p1-sum(M0[i,i] for i in range(n)))))
# Build genuine q-clock *matrices* in clock coordinates and compare the
# full rectangular map, including a non-diagonal base conjugacy of rank≤2.
basephys=block_diag(*[np.exp(1j*float(g))*np.roll(np.eye(q),1,axis=0) for g in gam],*map(lambda a:np.array([[np.exp(1j*float(a))]]),fixed))
v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
J=np.eye(N)+(np.exp(.71j)-1)*np.outer(v,v.conj());source=J.conj().T@basephys@J;W0=basephys@source.conj().T
uu,ss,vh=np.linalg.svd(W0-np.eye(N));ee=uu[:,ss>1e-10];ee=np.c_[ee,np.eye(N)[:,np.arange(L)*q]];qq=np.linalg.qr(ee)[0];C=np.eye(N)-qq@qq.conj().T
ph=[q*(beta0+2*mp.pi*k/K-g)+eps for g,eps in zip(gam,zeta)];ph[-1]-=sum(ph)
for s in xx[::2]:
 W=np.eye(N,dtype=complex);idx=np.arange(L)*q;W[idx,idx]=np.exp(1j*s*np.array(list(map(float,ph))));out=W@basephys
 ck('real_rectangular_map_all_inputs',np.linalg.norm(C@(out-source))<1e-11 and abs(np.linalg.det(out)-np.linalg.det(source))<1e-10)
 ck('genuine_q_cycle_matrix_traces',abs(np.trace(out)-complex(p1))<1e-12)
# Genuine low paired-block band suppression bound; compare full vectors
# to every frequency, rather than only sampling the shifted q-harmonics.
for N in (135,241,511,902):
 for K in (8,16,24,40):
  th=np.repeat(np.arange(K//2)*2*np.pi/(K//2),2)+np.tile([-np.pi/(3*N),np.pi/(3*N)],K//2)
  m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1);ww=np.maximum(0,4-16*abs(m/N-1.5))**2
  vv=np.linalg.norm(vvec(th,N))**2
  ck('true_paired_grid_energy',vv<=(K/N)**2*np.sin(np.pi/12)**2*sum(ww[m%(K//2)==0])+1e-11)
  for kk in range(1,min(K//2,8)):ck('pair_short_zeroes',abs(np.exp(1j*th*kk).sum())<1e-11)
print(json.dumps(dict(total=sum(cnt.values()),checks=dict(cnt),examples=examples),indent=2,sort_keys=True))
