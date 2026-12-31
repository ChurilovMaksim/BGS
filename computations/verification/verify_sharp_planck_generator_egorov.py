"""Finite actual midpoint-Weyl samples, noncommuting iterates and critical corrugated eigenphases."""
if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
from collections import Counter
import itertools,math,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import roots_hermite,j0
C=Counter();E={};profiles=[];tw=2*np.pi
def ck(k,t):
 if not t: raise AssertionError(k)
 C[k]+=1
def err(k,x,t):
 z=float(np.max(abs(x)));E[k]=max(E.get(k,0),z);ck(k,z<t)
src=(Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'sharp_two_generator_egorov_at_the_planck_threshold_and_free_propagation.md')
ck('exact_proof_sha256',hashlib.sha256(src.read_bytes()).hexdigest()=='9911a50209b93f3bbf955c224d86039effef79eb3e7f18fc46271866e28056ca')
def wave(n,a,b):
 j=np.arange(n);v=np.zeros((n,n),complex);v[(j+a)%n,j]=np.exp(1j*tw*(j+a/2)*b/n);return v
def op(f,n):
 # Full quantization, not truncation at first alias: W_(p+2N,q)=W_(p,q).
 hat=np.fft.fft(f,axis=0)/(2*n);o=np.empty((n,n),complex);j=np.arange(n)
 for a in range(n):
  o[(j+a)%n,j]=hat[a,(2*j+a)%(2*n)]+hat[a+n,(2*j+a+n)%(2*n)]
 return o
def V(x):return (.19*np.cos(tw*x)+.027*np.sin(2*tw*x+.1))/tw**2
def deriv(x):return (-.19*np.sin(tw*x)+.054*np.cos(2*tw*x+.1))/tw
def hs(a):return float(np.linalg.norm(a)/np.sqrt(len(a)))
for n in [9,15,29,53,85]:
 j=np.arange(n);r=math.isqrt(n);q=np.arange(2*n)/(2*n);x,y=np.meshgrid(q,q,indexing='ij')
 F=np.exp(-1j*tw*np.outer(j,j)/n)/np.sqrt(n); U=np.exp(1j*tw*n*V(j/n))[:,None]*F
 for a,b in [(1,0),(0,1),(3,-5),(n+2,1-n),(-2*n-1,2*n+3)]:
  err('all_lift_ordinary_Weyl_midpoints',hs(op(np.exp(1j*tw*(a*x+b*y)),n)-wave(n,a,b)),2e-12)
 for m in [1,2,3]:
  G,Q=x,y;Gr,Qr=x,y
  for p in range(m):G,Q=-Q,G+deriv(Q);Gr,Qr=-Qr+deriv(Gr),Gr # true D F vs false F D
  P=np.linalg.matrix_power(U,m)
  gen=[]
  for a,b in [(1,0),(0,1)]:
   B=op(np.exp(1j*tw*(a*G+b*Q)),n);gen.append(hs(P@wave(n,a,b)@P.conj().T-B))
   err('fixed_modulus_letter_norm_O_N_minus_2',max(np.linalg.norm(B,2)-1,0)*n**2,10.)
  if n>15:ck('true_quantized_two_step_fixed_generators',max(gen)*n**2<8.)
  if n>=29:
   x0=0
   for a,b in [(r,-r+1),(-r-1,r+2),(r//2, r),(3,-2)]:
    O=op(np.exp(1j*tw*(a*G+b*Q)),n);physical=P@wave(n,a,b)@P.conj().T
    # True HS theorem's n^-2 |k|^3 envelope, map/time constant, tested for h>1.
    err('nonlinear_Weyl_actual_fixed_iterates_Planck_frequency',hs(physical-O)*n**2/(1+abs(a)+abs(b))**3,.3)
    x0=max(x0,hs(physical-op(np.exp(1j*tw*(a*Gr+b*Qr)),n)))
   ck('incorrect_kick_Fourier_chronology_negative',x0>.03)
  for a,b,c,d in [(1,0,r,-r+1),(0,-1,r+1,-2*r),(0,1,-r,r+1),(-1,0,r-1,1-r)]:
   W1=op(np.exp(1j*tw*(a*G+b*Q)),n)
   W2=op(np.exp(1j*tw*(c*G+d*Q)),n)
   W3=op(np.exp(1j*tw*((a+c)*G+(b+d)*Q)),n)
   om=b*c-a*d;T=W1@W2;err0=hs(T-np.exp(1j*np.pi*om/n)*W3)
   # The theorem has a map/iterate-dependent constant, not an asserted universal 0.5. Record the observed scale;
   # independently test the explicit (pi^2/2)-Taylor estimate on arbitrary lifted Fourier polynomials below.
   key='observed_h_dependent_Moyal_scaled_norm';E[key]=max(E.get(key,0),err0*n**2/(1+abs(c)+abs(d))**2)
   ck('opposite_Weyl_phase_negative',hs(T-np.exp(-1j*np.pi*om/n)*W3)>2*err0+.01)


# Quantitative Taylor bound independent of fitted constants: finite Fourier data with lifts beyond the first period;
# no normalized-HS cost is paid for an individual Weyl. Wrong orientation should fail on single modes.
rng=np.random.default_rng(413)
for n in [7,15,37,85]:
 for trial in range(9):
  ps=rng.integers(-2*n,2*n+1,(6,2)); qs=rng.integers(-2*n,2*n+1,(7,2))
  if trial%3: ps=rng.integers(-3,4,(6,2));qs=rng.integers(-4,5,(7,2))
  A=rng.normal(size=6)+1j*rng.normal(size=6);B=rng.normal(size=7)+1j*rng.normal(size=7)
  T=sum(aa*wave(n,*u) for aa,u in zip(A,ps))@sum(bb*wave(n,*v) for bb,v in zip(B,qs))
  appr=np.zeros_like(T);bound=0
  for aa,u in zip(A,ps):
   for bb,v in zip(B,qs):
    Om=u[1]*v[0]-u[0]*v[1];t=np.pi*Om/n
    appr+=aa*bb*(1+1j*t)*wave(n,*(u+v));bound+=abs(aa*bb)*t*t/2
  ck('explicit_Moyal_remainder_pi_squared_over_two_in_all_aliases',hs(T-appr)<=bound+2e-10)
 for a in range(1,4):
  b=1;nq=-1
  X=wave(n,0,b)@wave(n,a,nq)
  right=np.exp(1j*np.pi*a*b/n)*wave(n,a,nq+b)
  err('literal_finite_matrix_product_cocycle_not_a_fitted_bound',hs(X-right),1e-13)

# Direct critical Fourier output weights, independent of continuum positive-Haar criterion.
def corrug(n,m,t):
 r=math.isqrt(n);js=np.arange(n);j=np.minimum(js,n-js);g=sum(np.exp(-np.pi*(js+n*l)**2/(2*n)) for l in range(-2,3))
 cc=np.fft.ifft(abs(np.fft.fft(g))**2).real/n;y=(js*r%n)/n
 F=t*np.cos(tw*y);out=0
 for a in np.flatnonzero(g>1e-13):
  lam=np.exp(1j*tw*m*(F-np.roll(F,-int(a))))
  out+=g[a]**2*np.dot(abs(np.fft.fft(lam)/n)**2,cc)
 errgen=float(np.linalg.norm(np.exp(1j*tw*(F-np.roll(F,-1)))-1))
 return out,errgen
# Integrate the continuum by equally-spaced fast angle and Gaussian charts; high order Hermite gives a
# separate Bessel cross-check against the FFT. No substitution of classical tangent derivative.
def limit(t,m,rho):
 u,w=roots_hermite(155);w/=np.sqrt(np.pi)
 A=np.sin(np.pi*rho*u/np.sqrt(np.pi));B=np.sin(.5*np.pi*rho*u/np.sqrt(np.pi))
 return w@j0(tw*m*4*t*A[:,None]*B[None,:])@w
for t,n,m in itertools.product([.035,.13],[49,121,225,323,729,1021,2025],[1,2,3]):
 S,ge=corrug(n,m,t);r=math.isqrt(n)
 L=limit(t,m,r/np.sqrt(n))
 err('finite_actual_grid_vs_finite_ratio_fast_cosine_law',S-L,.012)
 if n>=323:err('sharp_generator_prefactor_normalized_HS',ge/(r/np.sqrt(n))/(2*np.sqrt(2)*np.pi**2*t)-1,.03)
 if n>=225:
  ck('wrong_macro_identity_tangent_prediction_one',S<.995)
 if n==2025:profiles.append([n,m,t,S,L,ge,2*np.sqrt(2)*np.pi**2*t])
# Mellin-free scalar check in dimensions 2 and 3: multidimensional aperture is the scalar product
# of the critical factor and exact identity returns in untouched coordinates, NOT larger time m^d.
for n in [3,5]:
 D=n*n;U=np.diag(np.exp(1j*tw*.15*np.cos(tw*np.arange(n)*math.isqrt(n)/n)))
 W=[wave(n,a,b) for a,b in itertools.product(range(n),repeat=2)]
 g=sum(np.exp(-np.pi*(np.arange(n)+n*l)**2/(2*n)) for l in range(-3,4));Phi=np.outer(g,g).ravel()
 G=np.array(W);D1=np.array([U@w@U.conj().T for w in W]);M=np.einsum('aij,bij->ab',G.conj(),D1)/n
 S=np.dot(Phi,np.dot(abs(M)**2,Phi))/n
 W2=np.array([np.kron(a,b) for a in W for b in W]);U2=np.kron(U,np.eye(n));B=np.array([U2@w@U2.conj().T for w in W2])
 H=(W2.reshape(len(W2),-1).conj()@B.reshape(len(B),-1).T)/D;p=np.kron(Phi,Phi)
 err('literal_2D_fast_grid_tensor_aperture',(p@(abs(H)**2)@p)/D-S*(Phi@Phi)/n,5e-14)
print(json.dumps(dict(total=sum(C.values()),counts=C,max_errors=E,large_square_profiles=profiles,
 scope="actual finite nonlinear Fourier-kick matrices through h=3, full lifted Weyl calculus and true critical fast cosine; no finite data infer freeness"),indent=2,sort_keys=True))
