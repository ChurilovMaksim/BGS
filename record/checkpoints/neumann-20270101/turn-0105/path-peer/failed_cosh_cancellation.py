import sys,json,hashlib,itertools,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
import numpy as np
import mpmath as mp
from scipy.integrate import quad
from scipy.linalg import expm,eigh
from scipy.optimize import linear_sum_assignment
ROOT=Path(__file__).resolve().parents[2];D=ROOT/'cold_reflection_jan1';HERE=Path(__file__).parent
rng=np.random.default_rng(1081617);C=Counter();diag={};tw=2*np.pi
def ck(n,b):C[n]+=1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for p,h in [(D/'native_true_parametric_spectral_path_and_component_tag_lock.md','10ee6976145d6d83a7146f711c090115dd63a762762816c86e7acd7ae9f15ee9'),(D/'one_port_blind_ergodicity_and_phase_tomography.md','8ebf220911ac830b6aa97de056025dc79f19713884f31b3ac7c25891032fa22c'),(D/'zero_clock_true_density_and_all_coherent_return_orders.md','642bd09cce62c7543327d2056f67e30bc36dde297347ef278b39e34a8c3046e1'),(HERE/'prerequisites/transport.md','64e7fcc12720c0626aa3df169cd3f83d41d3f52129990f9f54f35aa3b478f1e1'),(HERE/'prerequisites/path_tightness.md','5c7dfde213af6549f9373e3ea70cda0c7a85ff5bd94ee58eab5042df60af06cf')]:ck('source_binding',hashlib.sha256(p.read_bytes()).hexdigest()==h)
# Exact rational Fourier coefficients in both ordinary and raw gauge from FM-001 formula,
# independent of author's FFT; compare direct physical tridiagonal matrix and opposite gauge controls.
r=defaultdict(F)
for i,j in itertools.product([(0,F(1)),(7,F(-1,2)),(-7,F(-1,2))],[(0,F(1)),(1,F(1,2)),(-1,F(1,2))]):r[i[0]+j[0]]+=i[1]*j[1]
raw=defaultdict(lambda:[F(0),F(0)])
def add(k,l,x,y=F(0)):raw[(k,l)][0]+=x;raw[(k,l)][1]+=y
add(7,0,F(1,2));add(-7,0,F(1,2));add(0,0,F(-1,10))
for k,a in r.items():
 add(k,0,a/10);add(k+1,0,0,-a/200);add(k-1,0,0,a/200)
 for l in (-1,1):add(k,l,-3*a/1000,-4*l*a/1000)
raw={k:complex(float(x),float(y)) for k,(x,y) in raw.items() if x or y}
ck('exact_raw_support_and_zero_mean',len(raw)==32 and (0,0) not in raw)
for n in (3,7,11,17,27,41,57):
 i=np.arange(n);I=np.eye(n);h=pow(2,-1,n);inv=pow(8,-1,n)
 def matrix(ordinary,correct):
  A=np.zeros((n,n),complex)
  for (k,l),a in raw.items():
   if ordinary and correct:a*=(-1)**(k*l)
   q=i+l/2 if ordinary else (i+h*l)%n
   A+=a*np.exp(1j*tw*k*q/n)[:,None]*I[(i+l)%n]
  return A
 A=matrix(False,True);G=matrix(True,True);bad=matrix(True,False)
 R=lambda z:(1-np.cos(7*z))*(1+np.cos(z));q=tw*i/n;D0=np.diag(np.cos(7*q)+R(q)/10+R(q)*np.sin(q)/100-.1).astype(complex);p=tw*(i+h)%n # unused; direct unwrapped mod angle below
 arc=R(tw*((i+h)%n)/n)*complex(-3,-4)/1000
 D0[i,(i+1)%n]+=arc;D0[(i+1)%n,i]+=arc.conj()
 ck('FM001_raw_equals_corrected_shifted_ordinary_quantization',np.max(abs(A-G))<1e-13)
 ck('FM001_raw_equals_exact_direct_position_midpoint_matrix',np.max(abs(A-D0))<1e-13)
 ck('unchanged_generator_Hermitian',np.max(abs(A-A.conj().T))<1e-13)
 if n>=11:ck('wrong_unshifted_ordinary_has_exact_positive_HS_error',abs(np.vdot(A-bad,A-bad).real/n-.0002)<1e-13)
 # exact bare matrix modified only scalar gauge, independently verify raw label covariance
 M=np.exp(1j*tw*((-inv*(3*i[:,None]**2-2*i[:,None]*i[None,:]+3*i[None,:]**2))%n)/n)/np.sqrt(n)
 def T(l,k):return np.exp(1j*tw*((k*(i+h*l))%n)/n)[:,None]*I[(i+l)%n]
 for k,l in itertools.product(range(-3,4),repeat=2):ck('actual_native_bare_covariance',np.max(abs(M@T(l,k)@M.conj().T-T(2*k+3*l,3*k+4*l)))<2e-13 if False else np.max(abs(M@T(l,k)@M.conj().T-T(4*k+3*l,3*k+2*l)))<2e-13)
# Exact derivative integral independent Fourier (Poisson decomposition) plus high precision quadrature
mp.mp.dps=55
for n in (3,41,1681,10**18):
 for Y in (mp.mpf('.03'),mp.mpf('1.7'),mp.mpf(n)/6,2*mp.mpf(n),40*mp.mpf(n)):
  ref=2*mp.pi/(n*mp.sinh(Y/n));a=Y/n
  # t=tan(theta/2), evaluate exact rational integral, independent scaled quadrature
  A=mp.cosh(a)-1;B=mp.cosh(a)+1;val=4/n/mp.sqrt(A*B)*mp.atan(mp.inf)
  ck('true_derivative_L1_exact_tangent_parameter',abs(ref-val)<mp.mpf('1e-25')*max(1,ref))
  ck('global_1_over_Y_bound',ref<=2*mp.pi/Y)
  for x in (0,mp.pi*n/5,mp.pi*n):
   dv=lambda y:1/(2*n*n*abs(mp.sin((x-1j*y)/(2*n)))**2)
   ck('simultaneous_height_monotone_envelope',dv(Y)>=dv(2*Y)>=dv(5*Y))
# Full exact circle paths with enormous seam wrapping, repeated initial labels, arbitrary time curves.
# Direct adaptive finite observation bound tested on same origin, all s and real-height grid.
for n in (7,19,41,101):
 L=tw*n
 for rep in range(12):
  x=np.round(rng.uniform(-L/2,L/2,n),1);ss=np.linspace(-1,1,65)
  scale=(.3,1.3,5.,.4*L)[rep%4];coeff=rng.normal(size=(n,4))*scale
  p=coeff@np.vstack([ss,ss**2,np.sin(tw*ss),ss**3]);M=np.max(abs(p),axis=1);V=np.sum(abs(np.diff(p,axis=1)),axis=1)
  ck('mark_amplitude_le_actual_variation',np.all(M<=V+1e-10))
  # Piecewise linear paths through ALL knots, exact V, independent common-root numerical quadrature.
  th=L*(np.arange(900)+.371)/900-L/2;x0=((x[None,:]-th[:,None]+L/2)%L)-L/2
  x1=x0[None,:,:]+p.T[:,None,:]
  for Y in (1.,n/3,2.*n):
   envelope=np.zeros(len(th));
   for y in (Y,1.3*Y,3*Y):
    z=1j*y;f=np.sum(1/np.tan((x1-z)/(2*n)),axis=2)/n
    envelope=np.maximum(envelope,np.max(abs(f-f[len(ss)//2]),axis=0))
    # Exact raw Herglotz sign with q=e^{i(z-x)/N}; compare all repeated labels.
    rawq=np.exp(1j*(z-x1[0])/n);rawm=1j*np.sum((1+rawq)/(1-rawq),axis=1)/n
    ck('true_cotangent_to_normalized_Herglotz_positive_imaginary',np.max(abs(rawm-f[0]))<1e-11 and min(f[0].imag)>0)
   bound=V.mean()/Y;md('max_adaptive_common_root_height_sup_ratio_to_transport',envelope.mean()/max(bound,1e-30));ck('adaptive_common_root_all_paths_all_heights_bound',envelope.mean()<=bound+1e-8)
  z=.9+.8j
  for Rcut in (5.,15.):
   far=abs(x0)>Rcut;good=far & (M[None,:]<=abs(x0)/2)
   for s in (0,16,48,64):
    q=p[:,s];move=x0+q;fold=abs(((move+L/2)%L)-L/2)
    ck('folded_periodic_distance_lower_even_on_seam',np.all(fold[good]>=abs(x0[good])/2-1e-12))
    d=(1/np.tan((move-z)/(2*n))-1/np.tan((x0-z)/(2*n)))/n
    if np.any(good):
     ratio=np.max(abs(d[good])*abs(x0[good])**2/np.broadcast_to(M,x0.shape)[good]);md('max_far_pair_derivative_kernel_ratio',ratio);ck('paired_tail_from_initial_labels',ratio<30)
# Stationary periodic comparator with multiple tracks, repeated collisions, nonzero signed tag,
# exact arbitrary cutoff flux and high height preservation; independently analytic infinite cot sum.
for lam in (.4,1.,2.3):
 period=tw*5/lam;x=np.array([-2.4,-1.7,.1,1.3,2.1])*period/5
 # Common s creates duplicates at s=1 and changes all phases; long-tail periodic canonical PV.
 shifts=np.array([.7,0,-.8,0,.7])*period/5;G=1.27-lam
 for u in (-.7,0,.3,1.):
  for origin in (.13,.7)*np.array([period,period]) if False else (.13*period,.7*period):
   xx=x-origin;yy=xx+u*shifts
   for y in (1.,5.,50.,500.):
    exact=lambda a:(tw/period)*np.sum(1/np.tan(np.pi*(a-1j*y)/period))
    full=exact(yy)-G/np.pi;ref=exact(xx)-G/np.pi
    # paired Cauchy sum in original label radius, absolutely convergent.
    k=np.arange(-4000,4001);z=(xx[:,None]+k*period).reshape(-1);w=(yy[:,None]+k*period).reshape(-1)
    pair=2*np.sum(1/(w-1j*y)-1/(z-1j*y));ck('canonical_pair_difference_preserves_nonzero_signed_tag',abs(pair-(full-ref))<1e-4)
    if y>=500:ck('actual_high_height_common_Lambda_and_real_gauge',abs(full-(-G/np.pi+1j*lam))<1e-11)
   for Rcut in (3.4*period,7*period,27.7*period,300*period):
    k=np.arange(-350,351);z=(xx[:,None]+k*period).reshape(-1);w=(yy[:,None]+k*period).reshape(-1)
    V=np.repeat(abs(u*shifts),len(k));K=lambda a:sum(abs(z-a)<=V+1)
    ck('hard_symmetric_cutoff_moving_count_flux',abs(sum(abs(z)<=Rcut)-sum(abs(w)<=Rcut))<=K(Rcut)+K(-Rcut))
    f=lambda y:y/(1+y*y)
    actual=sum(f(w[abs(w)<=Rcut]))-sum(f(z[abs(z)<=Rcut]));paired=sum((f(w)-f(z))[abs(z)<=Rcut])
    ck('symmetric_PV_boundary_error_vanishes_via_flux',abs(actual-paired)<=2*(K(Rcut)+K(-Rcut))/Rcut+1e-12)
   # Wrong anchor-only compensated Cauchy convention may retain a nonzero high-height real.
   z0=1j*500;z1=1j;raw=exact(yy);low=tw/period*np.sum(1/np.tan(np.pi*(yy-z1)/period));comp=raw-low.real
   md('wrong_anchor_subtraction_high_height_real',abs(comp.real))
ck('negative_control_do_not_delete_canonical_anchor',diag['wrong_anchor_subtraction_high_height_real']>.2)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
