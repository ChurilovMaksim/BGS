#!/usr/bin/env python3
import numpy as np
import scipy.linalg as la
from collections import Counter
from fractions import Fraction
import sympy as sp, json
rng=np.random.default_rng(20270101); counts=Counter()
def ck(b,key):
 if not bool(b):raise RuntimeError(key)
 counts[key]+=1
def st(m,r):
 J=np.diag(np.ones(m-1),-1); a=J-r*np.eye(m);U,s,V=la.svd(a);u=V[-1,:]/V[-1,-1];return J,s[-1],u
for m in [3,4,5,8,12,16,24,32]:
 for r in [.55,.7,.9,.95,.99,1.,1.01,1.3,2.,5.,20.]:
  J,s,u=st(m,r); a=(J-r*np.eye(m))@u
  ck(np.max(np.abs(a+s*u[::-1]))<=1e-11*(1+np.max(abs(u))),'ground_reversal_exact')
  ck(np.min(u)>0,'ground_positive')
  B=u@u
  if r<=1:
   scale=min(m,1/(1-r)) if r<1 else m
   ck(.12*scale<=B<=3*scale,'ground_mass_uniform_comparability')
   for L in [1,2,4,10]:
    _,sl,_=st(m+L,r);ck(sl**2<=s*s*B/(B+L)+1e-14,'ground_append_calibration')
  for lag in range(m):ck(abs(np.dot(a[:m-lag],a[lag:])-s*s*np.dot(u[:m-lag],u[lag:]))<1e-9*(1+B*s*s),'ground_autocorrelation_equal')
# exact (nonorthogonal near-lag) surviving frames from a shifted length-m+M chain.
for m in [6,12,20,30]:
 for M in [2,3,5]:
  n=m+M;D=np.diag(np.ones(n-1),-1); ens=np.eye(n)[:,:M];q,r=np.linalg.qr(rng.normal(size=(M,M))+1j*rng.normal(size=(M,M)));ens=ens@q
  powers=[np.linalg.matrix_power(D,j)@ens for j in range(m+M+1)];ck(la.norm(powers[m+M])<1e-14,'terminal_extinction')
  for j in range(m):
   ck(la.norm(powers[j].conj().T@powers[j]-np.eye(M))<1e-13,'early_near_isometric')
   for k in range(j,m+M):
    A=powers[j].conj().T@powers[k]
    if k<m:ck(la.norm(A-powers[0].conj().T@powers[k-j])<1e-13,'early_gram_toeplitz')
    if k-j>=M:ck(la.norm(A)<1e-13,'automatic_fixed_band')
  for r in [.6,.85,.98,1.,1.02,2.,10.]:
   _,s,u=st(m,r);B=u@u;aa=np.r_[u[0]*(-r),u[:-1]-r*u[1:]]
   v=np.r_[u,r**(-np.arange(1,M+1,dtype=float))];
   for theta in np.linspace(0,2*np.pi,9,endpoint=False):
    z=np.exp(1j*theta);Ee=sum(z**(-j)*u[j]*powers[j] for j in range(m));S=sum(z**(-j)*v[j]*powers[j] for j in range(m+M));A=sum(z**(1-j)*aa[j]*powers[j] for j in range(m));G=Ee.conj().T@Ee;F=A.conj().T@A
    ck(la.norm(F-s*s*G)<2e-9*(1+s*s*B),'phasewise_reversal_toeplitz_cancellation')
    ck(la.norm((D-r*z*np.eye(n))@S-A)<2e-11*(1+np.sqrt(B)),'late_terminal_exact_residual')
    ck(la.svdvals(S)[0]**2 <= (2*M-1)*(v@v)+1e-10*(1+B),'fixed_band_synthesis_norm')
# Nonexact survival with a slight attenuation, check all-vector short-lag approximation and far band.
for rep in range(60):
 m=12;M=3;n=m+M; eps=1e-9;D=np.diag(1-eps*rng.random(n-1),-1);E=np.eye(n)[:,:M];p=[np.linalg.matrix_power(D,j)@E for j in range(n+1)];loss=la.eigvalsh(np.eye(M)-p[m].T@p[m])[-1];a=la.svdvals(p[m+M])[0]
 for j in range(m):
  for k in range(j,m):ck(la.svdvals(p[j].T@p[k]-p[0].T@p[k-j])[0]<=loss+1e-14,'approx_early_toeplitz')
  for k in range(j+M,m+M):ck(la.svdvals(p[j].T@p[k])[0]<=a+np.sqrt(loss)+1e-14,'approx_automatic_band')
# Positive same-center linear Young bound; exact literal fixed-point Hessian and trace gap.
for rep in range(100):
 f=rng.normal(size=7)+1j*rng.normal(size=7);e1=rng.normal(size=7)+1j*rng.normal(size=7);e2=rng.normal(size=7)+1j*rng.normal(size=7);g1=f-e1;g2=f-e2
 ck(np.vdot(f,f).real<=2*abs(np.vdot(g1,g2))+5*(np.vdot(e1,e1).real+np.vdot(e2,e2).real)+1e-12,'mirror_linear_discard_young')
phi=sp.symbols('phi',real=True);R=(1-sp.cos(7*phi))*(1+sp.cos(phi)); k0=-49+sp.diff(R,phi,2).subs(phi,0)/10+sp.diff(R,phi,2).subs(phi,sp.pi)*sp.Rational(-3,500); k1=-49+sp.diff(R,phi,2).subs(phi,0)/10-sp.diff(R,phi,2).subs(phi,sp.pi)*sp.Rational(-3,500)
ck(k0==sp.Rational(-9803,250) and k1==sp.Rational(-9797,250),'native_fixedpoint_hessian_exact')
t=sp.symbols('t',positive=True);L=sp.Matrix([[3,-4],[-2,3]]);tr0=sp.trace(sp.Matrix([[1,0],[2*sp.pi*t*k0,1]])*L);tr1=sp.trace(sp.Matrix([[1,0],[2*sp.pi*t*k1,1]])*L);ck(sp.simplify(tr0-tr1)==24*sp.pi*t/125,'native_fixedpoint_trace_gap_exact')
print(json.dumps({'checks':dict(counts),'total':sum(counts.values()),'status':'PASS'},sort_keys=True,indent=2))
