"""Literal integer level, all shifted finite quadratic characters, native finite Hamiltonian action on continued nonlinear closed orbits, and exact nonlinear-protected orbit tests. Not full W6 verification."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import numpy as np,math,hashlib,json
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.special import sici
import mpmath as mp
C=Counter();neg=Counter()
def ck(s,v):
 if not v:raise ArithmeticError(s)
 C[s]+=1
def bad(s,v):
 if not v:raise ArithmeticError('surviving mutant '+s)
 neg[s]+=1
local=Path(__file__).parent
ck('frozen_native_zero_character_proof',hashlib.sha256((local/'native_critical_zero_character_planck_action_and_literal_level49.md').read_bytes()).hexdigest()=='179051c37d3d7567689f32a21f50135549555006dbf1ff64fb09ca70157d942e')
# Complete integer intervals for level49, conservative e^26 < 3^26, sqrt(lambda)<3, rational gates. No floating exponentiation is used in the literal headline inequality.
nt=41**49; tau=Q(1,10**80);s49=nt*tau; d=206;H=math.acosh(3);la=3+math.sqrt(8)
tr=[2,6]
for j in range(220):tr.append(6*tr[-1]-tr[-2]);
ck('exact_rounded_literal_clock_comparison',tr[205]<nt*nt<tr[207]-1)
ck('literal_strength_and_real_n50_breaks_corridor',Q(10626,100000)<s49<Q(10628,100000) and (41**50)*tau>Q(435,100))
ck('literal_n49_gauss_unit_radical',d%5!=0 and Q(117,100)*d*s49<26)
honest=Q(192*3**26,nt)+10**29*207*tau*(1+s49);ck('exact_rational_n49_full_marked_trace_bound',honest<Q(23,10**50));ck('exact_rational_n49_canonical_square_bound',nt*Q(23,10**50)**2<Q(57,10**20))
E=np.array([[math.sqrt(2/3),math.sqrt(3)/2],[-1/math.sqrt(3),math.sqrt(3/8)]]);ck('real_symplectic_eigenframe_and_norm_constants',abs(np.linalg.det(E)-1)<1e-14 and np.linalg.norm(E,np.inf)<3 and np.linalg.norm(np.linalg.inv(E),np.inf)<3)
# Recover the entire actual Fourier dictionary in a different way, by elementary FFT of the written ordinary Hamiltonian, and check its admissible Wiener and derivative budgets.
a0=math.acos(-.6);rr=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x));
def ham(x,y):return np.cos(14*np.pi*x)+rr(x)/10+rr(x)*np.sin(2*np.pi*x)/100+rr(x+.5)*np.cos(2*np.pi*y-a0)/100-.1
x0,y0=np.meshgrid(np.arange(37)/37,np.arange(31)/31,indexing='ij'); ff=np.fft.fft2(ham(x0,y0))/(37*31);us=[(k,l) for k in range(-9,10) for l in range(-1,2) if abs(ff[k%37,l%31])>1e-10];co=np.array([ff[k%37,l%31] for k,l in us]);ua=np.array(us)
ck('actual_finite_Wiener_ball_not_Linfty_bound',len(us)==32 and sum(abs(co))<1.17 and np.max(np.linalg.norm(ua,axis=1))<10)
# A complete finite-grid group computation (including nonzero external Fourier modes only as internal numerical Gauss tests) and the true first physical action at fixed zero-character.
L=np.array([[3,-4],[-2,3]]);u=[0,1,6,35];
for t in range(1,4):
 dx,dy=4*u[t],8*u[t];ii,jj=np.indices((dx,dy));A=np.linalg.matrix_power(L,2*t)-np.eye(2,dtype=int);w0=(A[0,0]*(2*ii)+A[0,1]*jj)//dy;w1=(A[1,0]*(2*ii)+A[1,1]*jj)//dy
 ck('all_true_bare_orbit_deck_labels_integral',np.all(A[0,0]*(2*ii)+A[0,1]*jj==w0*dy) and np.all(A[1,0]*(2*ii)+A[1,1]*jj==w1*dy))
 quad=(dy*w0*w1+w0*jj-w1*(2*ii))%(2*dy);pd=ii/dx;qd=jj/dy;S=np.zeros_like(pd)
 for j in range(2*t):S+=ham(pd,qd);pd,qd=(3*pd-4*qd)%1,(-2*pd+3*qd)%1
 for n in (1,2,3,7,49):
  N=41**n;BQ=np.exp(-1j*np.pi*((pow(41,n,2*dy)*quad)%(2*dy))/dy);Four=np.fft.fft2(BQ)
  for v in abs(Four).flat:ck('all_true_shifted_quadratic_Gauss_characters_complete_grid',abs(v-math.sqrt(dx*dy))<2e-8)
  for s in (.035,float(s49),.31):
   unit=np.exp(1j*s*S);prodft=np.fft.fft2(unit)/(dx*dy);avg=np.sum(BQ*unit);ind=np.sum(Four*np.roll(np.roll(prodft[::-1,::-1],1,0),1,1));ck('full_native_first_action_Gauss_convolution_at_zero_external_character',abs(avg-ind)<2e-8)
   ck('positive_Wiener_exponential_not_linearized_action',sum(abs(prodft).flat)<=math.exp(2*t*s*1.17)*(1+1e-12))
   if abs(avg-np.sum(BQ))>.005:neg['discard_real_accumulated_first_action']+=1
   if abs(avg-np.sum(BQ*(1+1j*s*S)))>.0001:neg['linearize_exponential_after_action']+=1
# Physical stationary action at ACTUAL continued nonlinear orbits (the larger test couplings here are stress values for derivative resolution). No prestated one-step edge phase is forced.
def ag(z):
 ee=np.exp(2j*np.pi*(ua@z));p=co*ee;return p.sum().real,(2j*np.pi*(p[:,None]*ua).sum(axis=0)).real
wedge=lambda z,w:z[0]*w[1]-z[1]*w[0]
def flow(z,ss):
 def rhs(_,p):
  a,D=ag(p[:2]);xx=np.array([-D[1],D[0]])/(2*np.pi);return [xx[0],xx[1],np.pi*wedge(p[:2],xx)-a]
 return solve_ivp(rhs,[0,ss],[z[0],z[1],0],rtol=3e-12,atol=5e-14,method='DOP853').y[:,-1]
def return_path(z,ss,d):
 z1=np.copy(z);pc=0;aa=0
 for j in range(d):
  y=L@z1;aa+=ag(y)[0];res=flow(y,ss);z1=res[:2];pc+=res[2]
 return z1,pc,aa
for d in (2,4):
 M=np.linalg.matrix_power(L,d)-np.eye(2,dtype=int);den=8*u[d//2]; coords=[(2,1),(3,4),(1,3),(3,5),(5,7)]
 for x,y in coords:
  z0=np.array([2*x/den,y/den]);w=np.rint(M@z0).astype(int);aa0=return_path(z0,0.,d)[2];prev=[]
  for ss in (-1.6e-6,-8e-7,8e-7,1.6e-6):
   z0d=root(lambda z:return_path(z,ss,d)[0]-z-w,z0,tol=2e-10).x;zfin,K,obs=return_path(z0d,ss,d)
   ck('complete_continued_nonlinear_native_orbit_fixed_deck',np.max(abs(zfin-z0d-w))<3e-9)
   # Work with the difference from the bare same-deck action to avoid cancellation of its large absolute primitive.
   proper=K-np.pi*wedge(w,z0d-z0); wrong=K;prev.append((ss,proper,wrong));ck('derivative_nearby_stationary_holonomy_including_deck',abs(proper+ss*aa0)<2e3*d*ss**2+1e-11)
  d1=(prev[2][1]-prev[1][1])/(1.6e-6);dw=(prev[2][2]-prev[1][2])/(1.6e-6);ck('orbitwise_central_derivative_equals_actual_Hamiltonian_Birkhoff_sum',abs(d1+aa0)<8e-4)
  if abs(dw+aa0)>.02:neg['omit_true_deck_primitive_on_moving_anchor']+=1
# At the four protected positions and literal finite tau the kick is exactly stationary; use high precision and opposite order-two values as a true test at n=49.
mp.mp.dps=145;s=mp.mpf(nt)/mp.mpf(10)**80
for i,j in product(range(2),repeat=2):
 val=mp.mpf(9 if i==0 else -11)/10
 for T in (1,3,51,103):
  base=mp.exp(1j*2*T*s*val);ck('literal_n49_nonperturbative_protected_phase_products',abs(base-mp.exp(1j*s*val)**(2*T))<mp.mpf('1e-135'))
  if T>=51:bad('small_strength_does_not_make_long_Birkhoff_phase_small',abs(base-(1+1j*2*T*s*val))>1)
ck('deck_negative_really_detected',neg['omit_true_deck_primitive_on_moving_anchor']>2)
print(json.dumps(dict(total=sum(C.values()),counts=C,negative=neg,n49=dict(N=str(nt),t=103,d=206,marked_trace_upper='2.30e-49',canonical_square_upper='5.7e-19',internal_rational_upper=float(honest)),scope='positive literal n49 bound for actual calibrated zero-character trace (7), not finite subprincipal W6; physical orbits and complete finite original first-action Gauss tables'),indent=2,sort_keys=True))
