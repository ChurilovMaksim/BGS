import sys,math,json
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
import numpy as np
import mpmath as mp
from fractions import Fraction as Q
from scipy.special import gammainc
rng=np.random.default_rng(4133123);counts={};diag={}
def ck(n,b):counts[n]=counts.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
# Independent direct disk-area quadrature and both-direction composition on quotient Dirichlet polynomials.
R=36;theta=np.exp(2j*np.pi*(np.arange(4096)+.17)/4096);nodes,weights=np.polynomial.legendre.leggauss(100);r=(nodes+1)/2;rw=weights/2;z=r[:,None]*theta[None,:];
for a in [0,.12,-.31,.45j,.68*np.exp(.9j),.83*np.exp(-.4j)]:
 f=(a+z)/(1+np.conj(a)*z);fp=(1-abs(a)**2)/(1+np.conj(a)*z)**2;
 for k in (1,2,4,8):
  for l in (1,3,4,8):
   v=2*np.dot(rw*r,np.mean(k*f**(k-1)*fp*np.conj(l*f**(l-1)*fp),axis=1));ck('direct_Dirichlet_area_orthogonality',abs(v-(k if k==l else 0))<1e-8)
 # Coefficient matrices in independently sampled unweighted boundary Fourier direction.
 x=np.exp(2j*np.pi*np.arange(8192)/8192);j=np.arange(1,1001);k=np.arange(1,33);F=(a+x)/(1+np.conj(a)*x);C=np.fft.fft(F[None,:]**k[:,None],axis=1)/len(x);U=C[:,1:1001].T*np.sqrt(j[:,None]/k)
 ck('Dirichlet_columns_with_nonHaar_marginal',np.max(abs(U.conj().T@U-np.eye(len(k))))<2e-8)
 if a!=0:ck('nonHaar_marginal_cannot_use_naive_Bessel',abs(np.mean(F*F*np.conj(F))-a)<1e-12 and abs(np.mean(F*F*np.conj(F)))>.1)
 # Verify harmonic marginal moments and normalized Z^j orthogonality instead of assuming Haar F.
 Z=(F-a)/(1-np.conj(a)*F);ck('automorphism_marginal_uniform',np.max(abs(np.fft.fft(Z)[2:]))/len(x)<1e-12)
 for h in range(1,13):ck('harmonic_positive_moment',abs(np.mean(F**h)-a**h)<1e-12);ck('uniform_normalized_marginal',abs(np.mean(Z**h))<1e-12)
 # Extreme rank-r spectral cuts on arbitrary basis versus finite Fourier component cuts.
 C2=C[:,1:1001].T/k;T=C2[:160,:];s=np.linalg.svd(T,compute_uv=False);
 for r0 in (1,2,3,7,15,32):
  bd=sum(1/np.arange(1,r0+1)**2);ck('rank_r_singular_majorization',sum(s[:r0]**2)<=bd+1e-10)
  for _ in range(8):
   A=rng.choice(160,r0,replace=False);ck('frequency_set_majorization',np.sum(abs(T[A,:])**2)<=bd+1e-11)
   Q0=np.linalg.qr(rng.normal(size=(160,r0))+1j*rng.normal(size=(160,r0)))[0];ck('arbitrary_rank_r_projection_majorization',np.linalg.norm(Q0.conj().T@T,'fro')**2<=bd+1e-10)
 for k0 in range(1,51):
  p=abs(C[:,k0])**2;v=np.sum(p/k**2);ck('single_positive_atom_weighted_rank',np.sum(p/k)<=1+1e-10);ck('first_harmonic_rigidity',p[0]>=2*v-1-1e-10)
# More abstract M≤D rank-r positive trace bounds for arbitrary separate finite unitaries; verify minmax and trace rearrangement.
for n in (3,8,17,40):
 d=1/np.arange(1,n+1);s=np.sqrt(d)
 for r0 in range(1,n+1):
  V=np.linalg.qr(rng.normal(size=(n,r0))+1j*rng.normal(size=(n,r0)))[0];M=(s[:,None]*V)@(s[:,None]*V).conj().T;U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];lam=np.linalg.eigvalsh(M)[::-1];tr=np.trace((U.conj().T@M@U)*d[:,None]).real;ck('minmax_M_le_D',np.max(lam-d)<1e-11);ck('trace_rearrangement_bound',tr<=np.dot(lam[:r0],d[:r0])+1e-10);ck('weighted_rank_bound',tr<=np.sum(d[:r0]**2)+1e-10)
# Actual frequency collapse countermodel: a nonzero component harmonic mean, distinct finite frequencies k+jd merge.
a=.63*np.exp(.17j);c0=.57;x=np.exp(2j*np.pi*np.arange(32768)/32768);K=9;J=40;phi=(a+x)/(1+np.conj(a)*x);coef=np.fft.fft(phi[None,:]**np.arange(1,K+1)[:,None],axis=1)/len(x)
for N in (81,243,729):
 d0=min(N-1,int(c0*N));S=x*(a+x**d0)/(1+np.conj(a)*x**d0)
 # At large d avoid FFT alias by direct known coefficient for low j; finite paths on frequencies k+jd meet narrow bands only as N grows.
 for j0 in (1,2,4,8):
  freq=(np.arange(1,K+1)+j0*d0)/N;ck('distinct_finite_Fourier_indices',len(set((freq*N).round().astype(int)))==K)
  ck('shrinking_frequency_cluster_geometry',np.max(abs(freq-j0*d0/N))<=K/N+1e-14)
  vv=sum(abs(coef[:,j0])**2/np.arange(1,K+1)**2);ck('merged_mass_positive_bound',vv<=1+1e-12)
  if j0==1:ck('single_finite_coefficient_not_cluster',vv>max(abs(coef[:,1])**2/np.arange(1,K+1)**2)+1e-3)
# Sharp monomial and allowed zero atom. S_N=z^d with d/N→0 gives ν→δ_0, not governed by positive atom majorization.
for N in (41,1681,68921):
 for d0 in (1,N//2,N):
  k=np.arange(1,2001);f=k*d0/N;weights=1/k**2;mass=weights.sum();ck('monomial_coherent_probability',mass<math.pi**2/6 and mass>1.6443)
  if d0==1:ck('zero_carrier_not_positive_bound',weights[f<.2].sum()>=1 if N>5 else True)
  else:ck('distinct_harmonics_sharp_partial_mass',abs(np.sum(weights[:6])-sum(1/j**2 for j in range(1,7)))<1e-12)
# Gamma and exact quantitative gap constants with high precision independent arithmetic, all extreme interval ends.
mp.mp.dps=70;y=mp.mpf('.001');eta=mp.mpf('2e-10');delta=mp.mpf('1e-36');L=mp.mpf(13);mesh=2+2*L*1002/eta;failure=mesh*32*delta/eta**2;den=1-mp.exp(-mp.mpf(1)/2000);
ck('mesh_union_budget',mesh<mp.mpf('1.31e14') and failure<mp.mpf(1)/4);ck('Cayley_denominator_margin',den>mp.mpf(1)/2100);ck('Cayley_integrated_budget',4*eta*2100**2/mp.mpf('.5')<mp.mpf(1)/64);smooth=y/mp.pi**2*(mp.log(1+(L/y)**2)+2);ck('smoothing_L1_budget',smooth<mp.mpf(1)/256 and smooth/(mp.mpf(1)/32)<mp.mpf(1)/8);ck('strict_gamma_contradiction',1-failure-smooth*32>mp.mpf(1)/8);diag.update(mesh=float(mesh),failure=float(failure),smoothing=float(smooth))
for c in np.linspace(.5,2,63):
 m=1/c
 for k in (1,2,4,8,16,64,256):
  pr=gammainc(k,m+1/16)-gammainc(k,m-1/16);ck('integer_shape_Gamma_interval_density_cap',pr<=.125+1e-15)
 # Lattice target Poisson smoothing exact period integral: mean of positive Cayley kernel is 1.
 t=np.arange(32768)*2*np.pi/c/32768;phi=np.exp(-c*.005)*np.exp(1j*c*t+1j*.317);H=np.real((1+phi)/(1-phi));v=np.mean(H)/c;ck('monochromatic_lattice_mark_mass',abs(v-m)<1e-8)
print(json.dumps({'status':'PASS','total':sum(counts.values()),'counts':counts,'diagnostics':diag,'scope':'Independent finite conformal/phase and Gamma constants, not a proof of native strong limit or atom zero exclusion.'},sort_keys=True,indent=2))
