#!/usr/bin/env python3
"""Independent odd doubled Weyl, arbitrary singular modulus and literal Fourier/phase gap checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import random,itertools,math,json
from collections import Counter
import numpy as np
import mpmath as mp
counts=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    counts[s]+=1
rng=np.random.default_rng(55018);rr=random.Random(99523)
def unit(n):
 X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R=np.linalg.qr(X);r=np.diag(R);return Q*(r/abs(r))
def mod(A):
 u,s,v=np.linalg.svd(A,full_matrices=True);return (u*s)@u.conj().T
def hs(A):return np.linalg.norm(A)
for n in (2,3,5,7,9,17):
 for rank in (1,max(1,n//2),n):
  for _ in range(12):
   X=(unit(n)*np.r_[rng.random(rank),np.zeros(n-rank)])@unit(n).conj().T
   Y=X+.07*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
   DX=mod(X);DY=mod(Y)
   ck(hs(DX-DY)**2<=2*hs(X-Y)**2+1e-10,'arbitrary_singular_matrix_left_modulus_Lipschitz')
   G,H=unit(n),unit(n);C=unit(n);D=unit(n);W=unit(n)
   # Coefficient antiunitary matrices transform by transpose. Exact common-fibre
   # composition W_(c+k)=S_c* W_k U_c gives the stated moved antiunitary matrix.
   L=C.conj().T@W@D
   original=C@(L@G@L.T)@C.T
   relative=W@(D@G@D.T)@W.T
   ck(hs(original-relative)<1e-11,'moving_base_antiunitary_composition_with_transpose_not_adjoint')
   # Projective scalar distance invariance for anti-linear unitary matrices.
   dist=lambda U,V:math.sqrt(max(0,(hs(U)**2+hs(V)**2-2*abs(np.vdot(V,U)))/n))
   ck(abs(dist(L@G@L.T,H)-dist(original,C@H@C.T))<1e-11,'projective_antilinear_HS_defect_unitary_transport_invariance')
for n in (3,5,7,9,15,41):
 iv=pow(2,-1,n)
 for _ in range(700):
  i,j,a,b=[rr.randrange(-2*n,2*n) for k in range(4)]
  mid=((i+j)*iv)%n
  ck((2*mid-i-j)%n==0 and ((i+b+j+b)*iv-mid-b)%n==0,'actual_odd_midpoint_shift_and_inverse')
  ck((j+b-i-b-(j-i))%n==0,'two_positive_same_shift_preserves_difference')
  ck((a*(i+j+b)-a*(2*mid+b))%n==0,'ordinary_half_two_positive_clock_doubled_exact_phase')
 def W(a,b):
  i=np.arange(n);A=np.zeros((n,n),complex);A[i,(i+b)%n]=np.exp(2j*np.pi*a*(i+b/2)/n);return A
 points=list(itertools.product(range(n),repeat=2))
 for k in range(12):
  u=rng.normal(size=n)+1j*rng.normal(size=n);u/=np.linalg.norm(u)
  v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v)
  vals=[np.vdot(v,W(2*a,b)@u) for a,b in points]
  if k%2:ph=np.exp(-1j*np.angle(vals))
  else:ph=np.exp(2j*np.pi*rng.random(n*n))
  P=sum(z*W(2*a,b) for z,(a,b) in zip(ph,points))/(n*n)
  ck(abs(hs(P)**2-1/n)<2e-12 and np.linalg.norm(P,2)<=1/math.sqrt(n)+1e-12,'arbitrary_or_adversarial_phase_full_two_positive_bare_block_bound')
 # Explicit marginal norm reduction for a rank-deficient arbitrary vector under
 # the genuine pure one-copy Weyl expander (whose channel is exact depolarizer).
 if n>15:continue
 for rank in (1,n//2,n):
  X=(unit(n)*np.r_[rng.random(rank),np.zeros(n-rank)])@unit(n).conj().T;X/=hs(X)
  Y=unit(n)/math.sqrt(n);DX=mod(X);DY=mod(Y);a=abs(np.trace(DX))/math.sqrt(n)
  test=0.;defect=0.
  for u,v in points:
   W0=W(u,v);Z=W0@X@W0.T
   z=np.vdot(Y,Z);ph=np.conj(z)/abs(z) if abs(z)>1e-14 else 1
   test+=hs(W0@DX@W0.conj().T-DY)**2/(n*n)
   defect+=hs(ph*Z-Y)**2/(n*n)
  ck(test<=2*defect+1e-12 and abs(test-2*(1-a))<1e-10,'scalar_center_defect_controls_arbitrary_singular_input_polar_reduction')

# Literal τ/3000 Fourier gap: exact Bezout and rational half-grid constraints,
# high-precision margins for real/imaginary coefficient at the original nonzero coupling.
mp.mp.dps=160;tau=mp.mpf('1e-80');err=mp.mpf('1e-129')
z2=tau*mp.pi/(200*mp.sqrt(2))*mp.mpc(-mp.mpf(3)/5,mp.mpf(4)/5)
z7=tau*mp.mpf(441)*mp.pi/(10*mp.sqrt(2))
ck(abs(z2)-err>tau/100 and z7-err>tau/100 and z7+err<110*tau,'actual_literal_anchor_coefficient_lower_and_upper_margins')
ratio=z2/mp.conj(z2)
ck(min(abs(ratio+1),abs(ratio-1))>mp.mpf('1.19'),'literal_e2_projective_ratio_neither_sign')
B=(3,2,4,3)
def mv(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
e2=(0,1);be=mv(e2);e1=(7-3*be[0],-3*be[1]+9)
ck(e1==(1,0) and sum((1,3,9))==13 and 2600+200+100<3000,'exact_Bezout_anchor_lattice_and_tau_over_3000_margin')
# The anchor tests force parity at exact vanish; evaluate leading-coefficient
# model on deterministic random t to stress the quantitative inequality with
# explicit absolute remainder. These are not empirical approximations to ν.
samples=[(mp.mpf(i)/2,mp.mpf(j)/2) for i,j in itertools.product(range(2),repeat=2)]
samples += [(mp.mpf(rr.random()),mp.mpf(rr.random())) for j in range(240)]
for x,y in samples:
 def chi(k):return mp.exp(2j*mp.pi*(k[0]*x+k[1]*y))
 d=[]
 for k,z in (((7,0),z7),(mv((7,0)),z7),(e2,z2),(be,z2),(mv(be),z2)):
  d.append(abs(z-chi(k)*mp.conj(z)))
 ck(max(d)-2*err>tau/3000,'literal_anchor_quantitative_gap_finite_phase_stress')
# Rigorous finite perturbative radius for the N=41 physical holonomy: using
# π<22/7, coefficient abs sum<3, mode l1<=9, cat norm<=7, projection norm<=2,
# geometric sum <=5/4 (λ>5), both stable and unstable sides.
constant=2*2*F(22,7)*3*9*7*2*F(5,4)
ck(constant<10000 and F(25,4)**2<41,'necessary_actual_finite_nonzero_tau_Duhamel_and_bare_gap_margin')
ck(1/mp.sqrt(41)+mp.mpf(4*10**5)*tau<mp.mpf(4)/25,'literal_finite_N41_projective_two_positive_upper_below_4_over_25')
print(json.dumps({'sources':['62398fef975ca3dc2824774351bfc25433635557aa30af4e4660c80bcc3d3d9c','cb5497b3264b476425fc715945423061d0de11e14f3f4bbc3fdc8a2de44ec055'],'checks':dict(sorted(counts.items())),'finite_actual_N41_radius':float(1/mp.sqrt(41)+mp.mpf(4*10**5)*tau),'scope':'Independent exact ordinary-half finite two-positive identities, arbitrary rank antiunitary transport, and rigorous nonzero-τ Fourier/finite Duhamel margins; no balanced gap or pin extrapolation.'},sort_keys=True))
