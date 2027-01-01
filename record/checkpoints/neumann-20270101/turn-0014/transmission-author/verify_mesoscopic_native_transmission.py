#!/usr/bin/env python3
from pathlib import Path
from collections import Counter
import hashlib,sys,json
import numpy as np
from scipy.integrate import quad
ct=Counter()
def ck(k,t):
 if not bool(t):raise RuntimeError(k)
 ct[k]+=1
P=Path(__file__).resolve().parent
proof='literal_mesoscopic_transmission_and_scattering_discriminant.md'
ck('frozen_source',hashlib.sha256((P/proof).read_bytes()).hexdigest()=='33d17a3996354c9acea42a14f7f8556fe30fc7c38a8591465653ad04186a71ce')
R=np.random.default_rng(20270101633);tw=2*np.pi
def disc(A):
 a=np.linalg.eigvals(A);return np.prod([(a[i]-a[j])**2 for i in range(len(a)) for j in range(i)])
def trueG(E,V,z):return E.conj().T@((1/(1-z*V))[:,None]*E)
for N in (9,17,31,41):
 V=np.exp(-1j*tw*(np.arange(N)+.3*R.random(N))/N)
 for d in (2,3,4):
  E=np.linalg.qr(R.normal(size=(N,d))+1j*R.normal(size=(N,d)))[0];U=np.linalg.qr(R.normal(size=(d,d))+1j*R.normal(size=(d,d)))[0]
  for rad in (.16,.5,.75,.93):
   for t in (0.023,.39,.91,2.38):
    z=rad*np.exp(1j*t);G=trueG(E,V,z);S=np.eye(d)-np.linalg.inv(G);g=np.mean(1/(1-z*V));ds=disc(S);D=d*(d-1)
    ck('true_positive_resolvent_invertible',np.linalg.eigvalsh((G+G.conj().T)/2)[0]>.5)
    ck('actual_scattering_discriminant_vs_G',abs(ds-disc(G)/np.linalg.det(G)**(2*(d-1)))<1e-10*max(1,abs(ds)))
    ck('unshifted_physical_discriminant_coherent_cancels',abs(disc(G-g*np.eye(d))-disc(G))<1e-9*max(1,abs(disc(G))))
    G2=trueG(E@U,V,z);ck('basis_invariant_observable',abs(disc(G2)-disc(G))<1e-9*max(1,abs(disc(G))))
    X=(G-g*np.eye(d))*.8;ck('degree_disclosure',abs(disc(X)-.8**D*disc(G))<1e-9*max(1,abs(disc(G))))
    if d==2:
     ck('actual_transmission_ratio',abs(S[0,1]-G[0,1]/np.linalg.det(G))<2e-13)
     ck('d2_polynomial_discriminant',abs(ds-((S[0,0]-S[1,1])**2+4*S[0,1]*S[1,0]))<2e-11)
  # Linear offdiag controls at actual coupled frame, not replacing the full passive matrix.
  t=.38;z=.6*np.exp(1j*t);G=trueG(E,V,z);g=np.mean(1/(1-z*V));C=G-g*np.eye(d)
  for eps in (.07,.033,.011):
   Gf=g*np.eye(d)+eps*C;Sf=np.eye(d)-np.linalg.inv(Gf);rem=Sf-(1-1/g)*np.eye(d)-eps*C/g**2
   ck('true_nonlinear_inverse_offdiagonal_remainder',np.linalg.norm(rem)<=1.4*eps**2*np.linalg.norm(C)**2/min(abs(g)**3,1)+1e-13)
# Exact closed finite-circle comparison and nonflat critical covariance.
for H in (5,11,41,97,181):
 A=np.exp(-tw*1j*np.arange(H)/H)
 for alpha in (.36,1.3,3.,5.):
  h=alpha/H
  for x in (-.6,.24,1.71):
   for y in (.22,.64,1.6):
    zz=x+1j*y;ww=.2+1.12j;q=np.exp(1j*h*zz);p=np.exp(1j*h*ww);fz=1/(1-q*A);fw=1/(1-p*A);g=fz.mean()
    ck('true_equal_tooth_resolvent',abs(g-1/(1-q**H))<2e-12)
    cv=np.mean(fz*np.conj(fw));cv0=(1-(q*np.conj(p))**H)/((1-q*np.conj(p))*(1-q**H)*(1-np.conj(p)**H))
    ck('multiangle_true_covariance_before_centering',abs(cv-cv0)<4e-11*max(1,abs(cv)))
    gauged=h*(cv-g*np.conj(fw.mean()))*(1-q**H)*(1-np.conj(p)**H);known=h*((1-(q*np.conj(p))**H)/(1-q*np.conj(p))-1)
    ck('coherent_diagonal_removed_only_by_observation',abs(gauged-known)<4e-12)
    K=(np.exp(1j*alpha*(zz-np.conj(ww)))-1)/(1j*(zz-np.conj(ww)))
    ck('finite_band_covariance_mesh_control',abs(gauged-K)<4*h)
    # Opposite channel pseudocovariance need not vanish in the critical comparator.
    if H==41 and alpha==1.3 and x==.24 and y==.64:
     pc=h*(np.mean(fz*fw)-g*fw.mean());ck('critical_opposite_direction_not_falsely_independent',abs(pc)>.1)
for a in (.27,.8,2.5):
 for y in (.41,.95,2.1,4.4):
  val=1/y**2-(a/np.sinh(a*y))**2;u=3e-4;ell=lambda s:np.log(-np.expm1(-2*a*s)/(2*s));numeric=(ell(y+u)+ell(y-u)-2*ell(y))/u**2
  ck('true_PaleyWiener_density_Laplacian',abs(val-numeric)<3e-7*max(1,val));ck('strict_pressure_prefix_Bergman_obstruction',0<val<1/y**2)
# Prove numerically using the genuine orthonormal 2-frame (not independent Gaussian replacements)
# the finite-N offdiag resolvent covariance/pseudocovariance and the distinct actual nonlinear S relation.
N=41;K=2500;V=np.exp(-tw*1j*(np.arange(N)+.15*R.random(N))/N);XX=R.normal(size=(K,N,2))+1j*R.normal(size=(K,N,2));E=np.linalg.qr(XX)[0];h=.17;z=.37+1.1j;w=-.41+.8j
f=1/(1-np.exp(1j*h*z)*V);g=1/(1-np.exp(1j*h*w)*V)
Gz=np.einsum('nia,i,nib->nab',np.conj(E),f,E);Gw=np.einsum('nia,i,nib->nab',np.conj(E),g,E);cf=N**2/(N**2-1)*h
for xx,tgt in [(N*h*Gz[:,0,1]*np.conj(Gw[:,0,1]),cf*(np.mean(f*np.conj(g))-f.mean()*np.conj(g.mean()))),(N*h*Gz[:,0,1]*Gw[:,1,0],cf*(np.mean(f*g)-f.mean()*g.mean())),(N*h*Gz[:,0,1]*Gw[:,0,1],0),(N*h*Gz[:,0,1]*np.conj(Gw[:,1,0]),0)]:
 ck('true_Haar_frame_joint_covariance',abs(xx.mean()-tgt)<6*np.sqrt(np.mean(abs(xx-xx.mean())**2)/K)+.002)
SS=np.eye(2)[None,:,:]-np.linalg.inv(Gz)
ck('full_physical_offdiagonal_matrix_sample',np.max(abs(SS[:,0,1]*np.linalg.det(Gz)-Gz[:,0,1]))<1e-13)
# Their zeros are genuine transmission zeros, not determinant zeros, directly reconstruct a finite
# weighted resolvent numerator for the physical first input/output pair.
nfound=0
for trial in range(13):
 N=8;V=np.exp(-tw*1j*R.random(N));E=np.linalg.qr(R.normal(size=(N,2))+1j*R.normal(size=(N,2)))[0];c=np.conj(E[:,0])*E[:,1];coef=np.zeros(N,complex)
 for k in range(N):coef+=c[k]*np.polynomial.polynomial.polyfromroots(1/V[np.arange(N)!=k])*np.prod(-V[np.arange(N)!=k])
 for rt in np.polynomial.polynomial.polyroots(coef):
  if abs(rt)<.94 and abs(rt)>.005:
   G=trueG(E,V,rt);S=np.eye(2)-np.linalg.inv(G);ck('actual_measured_transmission_zero',abs(G[0,1])<2e-10 and abs(S[0,1])<2e-10);nfound+=1
   if abs(np.linalg.det(S))>1e-7:ck('transmission_not_full_hard_aperture_pole',abs(S[0,1])<.001*abs(np.linalg.det(S)))
ck('nontrivial_noncentral_test_coverage',nfound>=6)
if '--bad-power' in sys.argv:ck('false_matrix_inversion_discriminant_exponent',2*(3-1)==2)
if '--bad-critical' in sys.argv:ck('false_unrestricted_critical_Bergman',1-1/np.sinh(1)**2==1)
if '--bad-entry' in sys.argv:ck('false_equality_to_open_poles',nfound==0)
print(json.dumps({'status':'PASS','checks':sum(ct.values()),'categories':ct,'scope':'finite actual complex transfers and coalescences, flat and nonflat kernels, not a closed spacing convergence certificate'},sort_keys=True))
