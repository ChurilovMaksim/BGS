import sys,json,hashlib,math,itertools
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
import mpmath as mp
from scipy.linalg import block_diag
from scipy.integrate import quad
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1'
C={};diag={};rng=np.random.default_rng(413583)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'hardy_space_uncertainty_all_aperture_survival_and_late_clock_escape.md').read_bytes()).hexdigest()=='583fb4e7964fa2c4eb7a95a6e13532a3c269d020219ff41b9e1fed37257b3099')
def hs(A):return np.vdot(A,A).real
def star(A):return A.swapaxes(-1,-2).conj()
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
def proj(n,r):
 U=haar(n)[:,:r];return U@star(U)
def ell(a,x):
 if x>=a or a<=0:return 0.
 return (np.sqrt(a*(1-x))-np.sqrt(x*(1-a)))**2
# Arbitrary complex finite ranks including rank Pi much larger than F or E; independent support numerical.
for n in (3,7,13,22):
 for rE in (0,1,n//2,n):
  for rF in (0,1,n//2,n):
   E=proj(n,rE);F=proj(n,rF)
   for R in (1,max(1,n//3),n):
    P=proj(n,R);a=np.clip(np.trace(E@P).real/R,0,1);x=max(0,np.trace(F@E@F).real/R)
    d=1-np.trace(F@P).real/R
    ck('general_rank_Ky_Fan_ellipse_bound',d+2e-10>=ell(a,x))
    for lam in (.03,.4,1,7,40):
     if x<=1:
      ev=np.linalg.eigvalsh(E+lam*F);top=sum(ev[-R:])/R
      ub=(1+lam+np.sqrt((1-lam)**2+4*lam*x))/2
      ck('general_overlap_trace_support_function',top<=ub+2e-9)
# Exact sharp direct sum rank-one witness: R-fold saturates, no operator-norm replacement.
for a in (.06,.3,.7,.95,1):
 for x in (0,.01,.05,.29,.69,.94):
  if x>=a:continue
  E=np.diag([1.,0.]);f=np.array([np.sqrt(x),np.sqrt(1-x)]);F=np.outer(f,f);v=np.array([np.sqrt(a),np.sqrt(1-a)]);P=np.outer(v,v)
  ck('sharp_rank_repeated_ellipse_equality',abs(1-np.trace(F@P)-ell(a,x))<1e-12)
# Genuine multi-arc Fourier Toeplitz concentrator; exact interval integrals for every coefficient.
for T in (1,2,4,7):
 for M in (1,3,11,31,53):
  for w in (.001,.02,.14,.5,.9):
   # T separated intervals with possibly unequal lengths; avoid overlap.
   lens=rng.uniform(.8,1.2,T);lens*=w/lens.sum()
   if max(lens)>=1/T:lens[:]=w/T
   starts=np.arange(T)/T;ends=starts+lens
   p=np.arange(M);L=p[:,None]-p[None,:];G=np.zeros((M,M),complex);G[L==0]=sum(lens)
   for a,b in zip(starts,ends):
    mask=L!=0;G[mask]+=(np.exp(2j*np.pi*L[mask]*b)-np.exp(2j*np.pi*L[mask]*a))/(2j*np.pi*L[mask])
   eig=np.linalg.eigvalsh(G);delta=np.trace(G-G@G).real
   ck('actual_multi_interval_Fourier_positive_contraction',min(eig)>-1e-10 and max(eig)<1+1e-10)
   ck('Dirichlet_boundary_overlap_exact_trace',abs(np.trace(G).real-M*w)<1e-10)
   bound=T*(.75+.5*max(0,np.log(2*M*w/T)))
   ck('actual_multi_interval_Dirichlet_log_bound',delta<=bound+2e-10)
# Actual nonnormal multichannel aperture and exact dark completion, using finite-prefix identity instead of tail truncation.
for N,T in ((9,2),(15,3),(22,2)):
 for r in (1,2,3):
  for dark in (0,2):
   labs=np.arange(N)%T;teeth=2*np.pi*(np.arange(T)+.18)/T
   x=teeth[labs]+rng.uniform(-.015,.015,N);U=np.diag(np.exp(-1j*x))
   J=np.zeros((N,r),complex);J[:N-dark]=haar(N-dark)[:,:r];P=J@star(J);Qp=np.eye(N)-P;A=Qp@U;Cc=star(J)@U
   d=N-dark
   w=sum(max(x[labs==j])-min(x[labs==j]) for j in range(T))/(2*np.pi)
   aa=max(0,1-r*T/N)
   # Full coefficient prefix.
   maxm=45;B=np.zeros((maxm+1,r,r),complex);Ap=np.eye(N,dtype=complex)
   for m in range(1,maxm+1):
    B[m]=Cc@Ap@J;Ap=Ap@A
   powers={1:B}
   for k in (2,3):
    K=np.zeros_like(B)
    for m in range(k,maxm+1):
     K[m]=sum(powers[k-1][j]@B[m-j] for j in range(k-1,m))
    powers[k]=K
   # Direct physical observation map norm telescope, including exact dark eigenvectors.
   for M in (1,3,7,15,32):
    direct=hs(np.linalg.matrix_power(A,M))/N
    AQ=Qp@U@Qp
    ck('physical_power_M_minus_one_exact',abs(direct-hs(np.linalg.matrix_power(AQ,M-1)@Qp)/N)<1e-10)
    for k in (1,2,3):
     Bk=powers[k];pre=sum(r-sum(hs(Bk[m]) for m in range(j+1)) for j in range(M))
     Dstop=dark/N+(k*d-pre)/(k*N)
     xx=r*M*w/(k*N)
     ck('actual_all_aperture_dark_completed_Hardy_bound',Dstop>=ell(aa,xx)-2e-8)
     if k==1:ck('exact_finite_prefix_tail_survival_identity',abs(Dstop-direct)<2e-10)
   # Actual determinant identity and boundary kernel positivity off dark points.
   for theta in (.07,.9,2.1,4.2,5.6):
    z=np.exp(1j*theta);O=Cc@np.linalg.inv(np.eye(N)-z*A);S=z*O@J
    ck('actual_matrix_inner_boundary_unitarity',np.max(abs(S@star(S)-np.eye(r)))<5e-9)
    ck('actual_Det_identity_no_cyclic_assumption',abs(np.linalg.det(np.eye(N)-z*U)-np.linalg.det(np.eye(N)-z*A)*np.linalg.det(np.eye(r)-S))<1e-6)
    ck('actual_observation_kernel_positive_density',min(np.linalg.eigvalsh(O@star(O)))>-1e-10)
# Exact finite Haar product inequality at l<t<=l+N. Check edge k=1,M=N and large k.
for N in (2,3,7,13,31,41):
 for k in (1,2,3,7,13):
  for l in range(max(0,k*N-N),k*N+80):
   B=Q(math.comb(l,k),math.comb(l+N-1,k)) if l>=k else Q(0);G=1-B
   if l>=k:ck('finite_haar_union_bound_exact',G<=Q(k*(N-1),l+N-k))
   for t in (l+N,l+N-Q(1,2)):
    if t>=k*N:ck('finite_haar_stoploss_t_bound',G<=Q(k*N)/t)
# Check full finite stop-loss by exact finite partial sum plus a conservative explicit tail envelope.
for N,k,M in ((3,1,3),(5,2,10),(11,3,33),(7,4,100),(41,2,100)):
 hi=100000
 # Stable direct finite products; positive h-weighted masses, no cancellation in B differences.
 ll=np.arange(M+1,hi+1,dtype=float);top=np.ones(len(ll));bot=np.ones(len(ll))
 for j in range(k):
  top*=np.maximum(0,(ll-j)/(ll+N-1-j));bot*=np.maximum(0,(ll-N-j)/(ll-1-j))
 partial=np.sum((1-M/ll)*(top-bot))/N
 # For m>hi, G_{m-N}−G_m bounded by sum of N finite nearest differences <=N*k*(N-1)/((hi-N)*(hi-k))
 # integrate termwise exact 1/(m-N-k)^2 envelope; conservative tail O(kN/hi).
 bound_tail=k*N/(hi-N-k)
 ck('finite_haar_stoploss_direct_sum_tail',partial+bound_tail<=k*N/(2*M)+.0001)
# Actual two-leg width and radial constants at 100 digits.
mp.mp.dps=100
w33=mp.mpf('.233')*mp.sqrt(mp.mpf(10)/41)+mp.mpf('.01614')
ck('exact_n33_two_leg_cover_width',w33<mp.mpf('.131211'))
for r,clock,w,cut in [(1,100,mp.mpf('.00082'),'.636'),(1,500,mp.mpf('.00082'),'.245'),(1,1000,mp.mpf('.00082'),'.0065'),(1,1,w33,'.557'),(1,2,w33,'.391'),(1,3,w33,'.260'),(1,4,w33,'.154'),(2,100,mp.mpf('.00082'),'.35'),(2,2,w33,'.057')]:
 a=1-mp.mpf(5*r)/41;x=r*clock*w;v=(mp.sqrt(a*(1-x))-mp.sqrt(x*(1-a)))**2
 ck('strict_physical_survival_native_table',v>mp.mpf(cut));diag[f'native_r{r}_clock{clock}_w{float(w):.6g}']=float(v)
a=mp.mpf(3)/4;L=mp.mpf(607)/525;D0=mp.mpf(41)/5;cc=2*mp.pi/(a*D0)
m=1-2*(a*L/(2+a*L)+D0/32*(cc**2*mp.mpf('.233')**2+cc*mp.mpf('.01614')));rho=mp.exp(-a)
lo=(m-rho**2)/(rho*(1-m));ck('improved_actual_n33_line_bound',lo>mp.mpf('.442') and lo**2>mp.mpf('.195') and lo**2/(mp.pi**2/6)>mp.mpf('.118'))
diag['n33_phase_line_lower']=float(lo)
# Direct scalar derivative maxima and two-leg finite cost inequality.
for x in np.geomspace(.001,1000,35):
 for s,t in ((0,.5),(.1,.8),(-1,.03),(.93,-2.1),(8,20)):
  F=lambda s:(1+s*s)/(1+x+s*s)
  ck('radial_exact_quadratic_envelope',F(s)-F(0)<=s*s/4+1e-12)
  ck('radial_two_leg_Lipschitz_envelope',abs(F(s)-F(t))<=abs(s-t)/4+1e-12)
print(json.dumps({'status':'PASS','scope':'Independent rank-sum ellipse, actual finite nonnormal aperture prefix, exact physical constants and Fourier concentration; no native all-tower extrapolation.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
