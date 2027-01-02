"""Independent genuine 41x41 Heisenberg/Weyl matrices, and explicit adversarial transport geometry."""
import numpy as np, math, json, itertools
from scipy.linalg import expm, schur
from scipy.optimize import linear_sum_assignment
rng=np.random.default_rng(41171122)
def ck(ok):
 if not bool(ok):raise ArithmeticError("independent aperture/transport gate")
def fm(N):
 i,j=np.indices((N,N)); inv8=pow(8,-1,N)
 return np.exp(2j*np.pi*((-inv8*(3*i*i-2*i*j+3*j*j))%N)/N)/np.sqrt(N)
def raw(N):
 rr=lambda a:{0:4,1:2,6:-1,7:-2,8:-1}.get(abs(a),0)
 A=np.zeros((N,N),complex); x=np.arange(N); inv2=pow(2,-1,N)
 for u,v in itertools.product((-1,0,1),range(-9,10)):
  if u:c=(-3-4j*u)*rr(v)
  else:c=2000*(abs(v)==7)+100*rr(v)-400*(v==0)+5j*(rr(v+1)-rr(v-1))
  A[x,(x+u)%N]+=c/4000*np.exp(2j*np.pi*((v*(x+inv2*u))%N)/N)
 return A
def turns(f):return np.angle(f)/(2*np.pi)
def circ(x):return x-np.rint(x)
def freq(n):
 m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=np.maximum(4-16*abs(m/n-1.5),0)**2
 return m,w
def fv(th,m,w):
 return np.sqrt(w)*np.exp(2j*np.pi*th[:,None]*m).sum(axis=0)/len(th)
def CDFsq(a,b,L=1):
 # Exact common-origin bin-square discrepancy integral computed by interval sweep on raw unfolded coordinates.
 N=len(a); e=np.unique(np.r_[0.,N,(a%N),(b%N),((a-L)%N),((b-L)%N)])
 t=(e[:-1]+e[1:])/2
 A=((a[None,:]-t[:,None])%N<L).sum(axis=1);B=((b[None,:]-t[:,None])%N<L).sum(axis=1)
 return np.diff(e)@((A-B)**2)/N
N=41;T=5;D=41/5;m,w=freq(N)
M=fm(N);A=raw(N)
ck(np.max(abs(M.conj().T@M-np.eye(N)))<1e-13 and np.max(abs(A-A.conj().T))<1e-13)
mu=np.linalg.eigvals(M)
sigma=np.trace(np.linalg.matrix_power(M,T))/N
core=turns(sigma)/T+np.arange(T)/T
cnt=np.bincount(np.argmin(abs(circ(turns(mu)[:,None]-core)),axis=1),minlength=T)
ck(sorted(cnt.tolist())==[8]*4+[9]);alpha=core[np.argmax(cnt)]
ref=np.r_[np.tile(alpha+np.arange(T)/T,8),alpha]; Fr=fv(ref,m,w)
big_err=0;worst_eps=0;advs=0; matrices=0
for tau in (1e-8,5e-7,1e-5):
 U=expm(1j*N*tau*A)@M
 L,Q=schur(U,output="complex"); ev=np.diag(L); ck(np.max(abs(U-Q@np.diag(ev)@Q.conj().T))<1e-10)
 ir,ic=linear_sum_assignment(abs(circ(ref[:,None]-turns(ev))))
 Y=ev[ic]; X=np.exp(2j*np.pi*ref)
 d=circ(turns(Y)-ref);delta=T*np.mean(abs(d));ck(delta>0)
 for r in range(9):
  for style in range(2):
   z=np.exp(2j*np.pi*(np.ones(r)/25 if style==0 else rng.random(r)))
   v=np.zeros((N,r),complex)
   for a in range(r):v[a*T:(a+1)*T,a]=np.exp(2j*np.pi*rng.random(T))/math.sqrt(T)
   W=np.eye(N)+(v*(z-1))@v.conj().T
   YY=np.linalg.eigvals(W@np.diag(Y)); XX=np.linalg.eigvals(W@np.diag(X))
   ideal=ref.copy()
   for a in range(r):ideal[a*T:(a+1)*T]+=turns(z[a])/T
   ix,iy=linear_sum_assignment(abs(circ(ideal[:,None]-turns(XX))))
   big_err=max(big_err,float(np.max(abs(circ(ideal[ix]-turns(XX[iy]))))))
   ix,iy=linear_sum_assignment(abs(circ(ideal[:,None]-turns(YY))))
   e=np.mean(abs(circ(ideal[ix]-turns(YY[iy]))));ck(e<=np.pi/2*np.mean(abs(d))+1e-10)
   f0=fv(ref,m,w);zf=np.array(f0)
   for jj,mm in enumerate(m):
    if mm%T==0: zf[jj]+=np.sqrt(w[jj])*np.exp(2j*np.pi*alpha*mm)*np.sum(z**(mm//T)-1)/D
   ck(np.max(abs(zf-fv(ideal,m,w)))<1e-12)
   diff=np.linalg.norm(fv(turns(YY),m,w)-fv(turns(Y),m,w)-zf+f0)
   worst_eps=max(worst_eps,float(diff/math.sqrt(delta)));matrices+=1
# Every possible output for fair coin control for k cells; Fourier-vector second moment and count lower must hold for same Y.
configs=0;outcomes=0;min_ratio=1.;tight_ratio=0.
for n in (48,56,72,81):
 m,w=freq(n)
 for k in (3,4,5):
  for M0 in (3,4,5):
   M=min(M0,n//(2*k)); tags=np.arange(M)*4
   clusters=tags[:,None]+.01*np.sort(rng.random((M,k)),axis=1)
   rest=rng.random(n-M*k)*n; x=np.r_[clusters.ravel(),rest]
   F=fv(x/n,m,w); V=[]
   for j in range(M):
    y=x.copy(); y[j*k:(j+1)*k]=tags[j]+1/3+np.linspace(.00001,.001,k)
    V.append(fv(y/n,m,w)-F)
   V=np.array(V); force=M//2; norms=[];counts=[];pred=.25*np.sum(abs(V[force:])**2)
   for coin in itertools.product((0,1),repeat=M-force):
    bits=np.r_[np.ones(force),coin].astype(bool);y=x.copy()
    for j in np.flatnonzero(bits): y[j*k:(j+1)*k]=tags[j]+1/3+np.linspace(.00001,.001,k)
    h2=float(np.sum(abs(fv(y/n,m,w)-F)**2));d2=CDFsq(x,y)
    ck(abs(h2-np.linalg.norm(V[bits].sum(axis=0))**2)<1e-12)
    ck(d2>=(.31-1e-9)*bits.sum()*k*k/n)
    norms.append(h2);counts.append(d2);outcomes+=1
   ck(np.mean(norms)>=pred-1e-12 and max(norms)>=pred-1e-12)
   min_ratio=min(min_ratio,max(norms)/max(1e-30,pred));configs+=1
# Adversarial long colliders from a sparse clock; squared occupancy cost cannot be replaced by number alone.
for pitch in (2,4,8):
 for labels in (14,22,32):
  for k in range(3,labels+1):
   n=labels*pitch; x=np.arange(labels)*pitch;y=x.copy().astype(float);y[:k]=y[k//2]+.3
   dist=abs(circ((y-x)/n))*n; dest=int(np.floor(y[k//2]))
   idx=np.where((np.floor(y)==dest)&(dist>1))[0]
   if len(idx):
    ck(len(idx)**2<=8*sum(dist[idx])+3*len(idx));tight_ratio=max(tight_ratio,len(idx)**2/max(1,sum(dist[idx])));advs+=1
print(json.dumps({"true_physical_41_port_experiments":matrices,"max_raw_ideal_twisted_phase_error_turns":big_err,
 "worst_finite_Fourier_amplitude_change_div_sqrt_delta":worst_eps,
 "coin_subsets_checked_on_one_configuration":outcomes,"adaptive_local_and_band_pools":configs,
 "sparse_to_pile_transport_quadratic_controls":advs,"worst_sparse_pile_multiplicity_squared_cost_ratio":tight_ratio,
 "bare_primitive_clock_occupancies":cnt.tolist()},sort_keys=True,indent=2))
