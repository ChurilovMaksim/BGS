if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Finite signed force, free circular many-body chains and occupation determinants. No stochastic limit by finite sampling."""
from collections import Counter
from itertools import combinations, product
import numpy as np, json, math
R=np.random.default_rng(20261230); C=Counter(); err={}
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
def maxerr(k,x):err[k]=max(abs(float(x)),err.get(k,0))
for N in range(6,140):
 d=np.arange(N); dist=np.minimum(d,N-d); k=np.r_[0,np.pi/N/np.tan(np.pi*d[1:]/N)]; h=np.fft.fft(k); cmp=np.r_[0,-1j*np.pi*(1-2.*d[1:]/N)];ck(np.max(abs(h-cmp))<3e-13,'all_cotangent_multipliers'); hf=k.copy();hf[(dist<=1)]=0; norm=np.max(abs(np.fft.fft(hf)));ck(norm<=np.pi+2.01,'nearest_removal_l2');
 for draw in range(9):
  M=N+draw//3; x=np.sort(R.uniform(0,N,M));bins=x.astype(int); occ=np.bincount(bins,minlength=N); mark=R.choice(M,1+draw*3%(M-1),replace=False); g=np.bincount(bins[mark],minlength=N); f=np.fft.ifft(np.fft.fft(g)*np.fft.fft(hf)).real; d2=x[:,None]-x[mark]; sep=np.abs(bins[:,None]-bins[mark]);sep=np.minimum(sep,N-sep); far=(sep>=2); K=np.zeros(d2.shape);K[far]=np.pi/N/np.tan(np.pi*d2[far]/N);
  tol=20*np.fft.ifft(np.fft.fft(g)*np.fft.fft(1./(1+dist)**2)).real[bins]+1e-10; ck(np.all(abs(K.sum(axis=1)-f[bins])<=tol),'binning_signed_far_error');
  ck((g@g/N)**.5<=((len(mark)/N)*(np.mean(occ**3)))**.25+1e-10,'adversarial_count_interpolation'); ck(np.linalg.norm(f)<=norm*np.linalg.norm(g)+1e-10,'discrete_hilbert_norm');
 for x in np.r_[np.linspace(1e-5,1,7),np.linspace(1,2.1,8)]:
  m=np.arange(-N//2,-N//2+N); fk=np.exp(2j*np.pi*m*x/N); kp=1-abs(fk.mean())**2; ck(0-1e-12<=kp<=12*min(x*x,1)+1e-12,'reduced_palm_quadratic_repulsion');
# Independent finite-state antisymmetric heat test. Nearest-neighbor circle generator, odd number of particles.
wrong=0
for L,M in [(5,3),(7,3),(8,3),(9,5),(11,3)]:
 sites=np.arange(L); freq=np.fft.fftfreq(L)*L; F=np.exp(2j*np.pi*np.outer(sites,freq)/L)/np.sqrt(L); occ=abs(freq)<=(M-1)/2+1e-9;E=1-np.cos(2*np.pi*freq/L);E0=E[occ].sum(); pts=np.array(list(combinations(range(L),M))); A=np.linalg.det(F[:,occ][pts]); prob=abs(A)**2;ck(abs(prob.sum()-1)<1e-11,'exterior_ground_total');
 def trans(t):
  p=((F*np.exp(-t*E))@F.conj().T).real; ker=np.linalg.det(p[pts[:,None,:,None],pts[None,:,None,:]]); K=np.exp(E0*t)*ker*A[None,:]/A[:,None];ck(np.max(abs(K.imag))<2e-12 and K.real.min()>-2e-13,'odd_circle_positive_transition');K=K.real;ck(np.max(abs(K.sum(axis=1)-1))<2e-12 and np.max(abs(prob@K-prob))<2e-12,'stationary_conditional_gram');return K
 t1=.42;t2=.68;P=trans(t1); Q=trans(t2);PQ=trans(t1+t2);ck(np.max(abs(P@Q-PQ))<2e-12,'semigroup_wedge'); stats=np.stack([np.any(pts==j,axis=1).astype(float) for j in sites]);
 def kij(i,x,j,y,bad=False):
  times=[0,t1,t1+t2];t=times[i]-times[j];mask=(occ if t>=0 else ~occ);sgn=1 if t>=0 else -1; coef=np.exp(((-t if bad and t>0 else t)*E)[mask]);return sgn*np.sum(np.exp(2j*np.pi*freq[mask]*(x-y)/L)*coef)/L
 for c in range(36):
  v=R.integers(0,L,size=3);Z=stats[v];ref=prob@(Z[0]*(P@(Z[1]*(Q@Z[2]))));H=np.array([[kij(i,v[i],j,v[j]) for j in range(3)] for i in range(3)]);bad=np.array([[kij(i,v[i],j,v[j],True) for j in range(3)] for i in range(3)]);ans=np.linalg.det(H);maxerr('joint_occupation',ans.real-ref);ck(abs(ans-ref)<2e-12,'three_slice_common_system_occupations'); wrong+=abs(np.linalg.det(bad)-ref)>1e-5
 for i,j in product(range(3),repeat=2):
  z=np.array([kij(i,x,j,0) for x in sites]); t=[0,t1,t1+t2][i]-[0,t1,t1+t2][j]; v=np.exp(t*E[occ if t>=0 else ~occ]);ck(abs(np.mean(abs(z)**2)-np.sum(v*v)/L**2)<2e-12,'two_origin_cross_kernel_parseval');
ck(wrong>=100,'wrong_occupied_time_sign_negative');
print(json.dumps({'scope':'finite Fourier and independent Slater-chain identities, not the limiting dynamics','counts':dict(sorted(C.items())),'errors':err,'wrong_growth_sign_witnesses':int(wrong)},indent=2))
