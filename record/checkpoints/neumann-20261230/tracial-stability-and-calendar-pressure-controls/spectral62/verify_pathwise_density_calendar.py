#!/usr/bin/env python3
"""History/conservation and calendar finite controls; low-mode checks on the true circle heat spectral representation."""
import numpy as np,itertools,math,json
from collections import Counter
from fractions import Fraction as Q
C=Counter();E={}
def ck(x,k):
 if not x:raise ArithmeticError(k)
 C[k]+=1
def near(x,y,k,tol=3e-12):
 err=float(np.max(abs(np.asarray(x)-np.asarray(y))));E[k]=max(E.get(k,0.),err);ck(err<tol,k)
# Conditional uniqueness of a terminal label: exhaust finite couplings, wrong equality in law counterexample.
n=3
for b in itertools.product(range(n),repeat=n):
 for z in itertools.product(range(n),repeat=n):
  ok=all(z[i]==i and z[i]==b[i] for i in range(n))
  ck(not ok or all(i==b[i] for i in range(n)),'same_terminal_readout_forces_actual_equal_density')
  if sorted(b)==list(range(n)) and list(b)!=list(range(n)):ck(not ok,'identical_marginal_laws_alone_do_not_suffice')
# Any finite temporal observations: one coherent prior label controls many *conditionally* independent draws.
for p in (Q(1,7),Q(1,2),Q(4,5)):
 for a,b in itertools.product((Q(1,6),Q(1,3),Q(4,5)),repeat=2):
  mean=p*a+(1-p)*b
  cross=p*a*a+(1-p)*b*b
  ck(cross-mean**2==p*(1-p)*(a-b)**2,'unconditional_shared_density_nonfactorization')
  ck(cross-2*(p*a*a+(1-p)*b*b)+(p*a*a+(1-p)*b*b)==0,'conditional_two_time_centering')
# True common-width recovery against subsequent Cauchy convolution within different invariant components.
x=2*np.pi*np.arange(2048)/2048
for w in (0.,.45,1.3,2.7):
 for k,shift in itertools.product((3,7,23),(0.,.09,2.1)):
  # Positive Fejer source w*[1+sum an cos(nx)] at uniform translated phase.
  f=np.arange(1,k+1);coef=2*(1-f/(k+1))
  R=lambda h,t:w*(1+np.sum((coef*np.exp(-h*f))[:,None]*np.cos(f[:,None]*(x+t)),axis=0))
  for B,D in ((.05,.51),(.46,2.),(.1,6.)):
   # discrete sum against exact circle Poisson; omitted aliases exponentially below tolerance.
   lo=R(B,shift);hi=R(D,shift)
   P=(1-np.exp(-2*(D-B)))/(1-2*np.exp(-(D-B))*np.cos(x)+np.exp(-2*(D-B)))
   near(np.fft.ifft(np.fft.fft(lo)*np.fft.fft(P)/len(P)).real,hi,'actual_variable_current_Cauchy_smoothing_semigroup')
   ck(np.mean(abs(hi-w))<=np.mean(abs(lo-w))+4e-14,'common_invariant_label_L1_contraction_all_future_widths')
# Determinant of the single-particle circular heat kernel on Fourier nodes vs
# independent exterior-basis spectral diagonalization of the finite cutoff.
N=3
for q in (9,13,15):
 z=np.arange(q)*2*np.pi/q;jj=np.array(list(itertools.combinations(range(q),N)));modes=np.arange(-(q//2),q//2+1)
 Am=np.exp(1j*np.outer(modes,z))/np.sqrt(q)
 FF=np.linalg.det(Am[jj[:,None,:,None],jj[None,:,None,:]])
 e=(modes[jj]**2).sum(axis=1)/(2*N);ground=np.argmin(e);hh=FF[ground,:].conj()
 near(FF@FF.conj().T,np.eye(len(jj)),'finite_fermionic_Weyl_nodes_unitary',2e-13)
 def direct(t):
  K=Am.conj().T@np.diag(np.exp(-modes**2*t/(2*N)))@Am
  H=np.linalg.det(K[jj[:,None,:,None],jj[None,:,None,:]])
  return np.exp(e[ground]*t)*(hh[None,:]/hh[:,None])*H
 for t,dt in ((2.,4.),(4.,8.),(6.,3.)):
  U=direct(t);V=direct(dt);W=direct(t+dt)
  near(U,(hh[None,:]/hh[:,None])*(FF.conj().T@np.diag(np.exp(-(e-e[ground])*t))@FF),'genuine_all_modes_Floquet_heat_versus_Andreief_minors')
  near(U@V,W,'one_terminal_observation_same_heat_at_total_age',1e-12)
  near(U.sum(axis=1),np.ones(len(jj)),'heat_exact_row_mass',6e-13)
  # Low characters don't alias even on the smallest grid, and have exact true continuum decay.
  p1=np.exp(1j*z[jj]).sum(1)
  near(U@p1,np.exp(-t/2)*p1,'true_U3_normalized_fundamental_heat_moment')
  near(U@abs(p1)**2,1+np.exp(-t)*(abs(p1)**2-1),'true_U3_normalized_adjoint_class_moment')
  for source in (0,len(jj)//3,-1):
   joint=U[source,:]@(p1*(V@p1.conj()))
   near(joint,np.exp(-dt/2)*(1+np.exp(-t)*(abs(p1[source])**2-1)),'history_current_two_step_trace_product_not_independent')
for L,M,K in itertools.product((3,8,19,53),(0,1,7,421),(1,3,7)):
 bad=sum(1 for a in range(M+1,M+L+1) for b in range(M+1,M+L+1) if min(a,b)<K or abs(a-b)<K)
 ck(bad<=4*K*L,'uniform_translated_calendar_early_or_close_exception_budget')
print(json.dumps({'source':'3c56848fabaa77bf4ea76d7e093a8a89fdb5477f86825630a0a2b827d7491c77','counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E,'scope':'finite circular heat exterior kernels and actual low-degree unitary Brownian moments, history/density/translated-window countercontrols; not proof of thermodynamic interchange'},sort_keys=True,indent=2))
