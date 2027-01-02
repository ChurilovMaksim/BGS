"""Inverse Clark census stress. Prescribe disk zeros adversarially; recover closed angles/weights from winding. No removable assertions."""
from collections import Counter
import math,json
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import null_space,eigvals
from scipy.integrate import quad
C=Counter(); M={}; nont=0
def check(k,s):
 if not s:raise ArithmeticError(k)
 C[k]+=1
def maxv(k,x):M[k]=max(float(abs(x)),M.get(k,0.))
tau=2*math.pi;rng=np.random.default_rng(89342)
for n in (2,4,9,16):
 for pattern in range(5):
  for rep in range(3):
   psi=rng.uniform(-math.pi,math.pi,n);b=10**rng.uniform(-1.5,1.4,n)
   if pattern==1:psi[1:]=.73;b[1:]=np.geomspace(.001,2,n-1)
   if pattern==2:b[1:]=.001*np.geomspace(1,8,n-1)
   if pattern==3:psi[1:]=np.arange(n-1)*tau/(n-1)+.09;b[1:]=.003
   if pattern==4:b[1:]=np.geomspace(.0001,.05,n-1);psi[1:]=.64+rng.uniform(-.003,.003,n-1)
   b[0]=np.inf;rm=-np.expm1(-b/n);r=np.exp(-b/n)
   phase=lambda v: n*v+np.sum(2*np.arctan2(r*np.sin(v-psi),rm+2*r*np.sin((v-psi)/2)**2))
   P=lambda v: rm*(1+r)/(rm**2+4*r*np.sin((v-psi)/2)**2)
   u0=rng.uniform(-math.pi,math.pi); F0=phase(u0); off=rng.uniform(.15,.83)
   def inv(x):return brentq(lambda y:phase(y)-x,u0-2*tau,u0+3*tau,xtol=5e-15,rtol=9e-16)
   theta=np.array([inv(F0+tau*(off+j)) for j in range(n)])
   g=n*np.diff(np.r_[theta,theta[0]+tau]); Poi=np.array([P(v) for v in theta]).T
   w=1/Poi.sum(0);W=Poi*w
   e=max(abs(W.sum(1)-1));maxv('inverse_Clark_marginal_error',e);check('reverse_constructed_Clark_rows',e<3e-8)
   check('Clark_port_mass',abs(w.sum()-1)<4e-10)
   breaks=np.r_[theta,theta[0]+tau]
   def comp(t):return t+2*np.arctan2(r*np.sin(t-psi),rm+2*r*np.sin((t-psi)/2)**2)
   mass=np.diff(np.asarray([comp(t) for t in breaks]).T,axis=1)/tau
   check('total_mass_each_actual_gap',max(abs(mass.sum(0)-1))<2e-8)
   for L in (1,19,307):
    delta=2*math.atan(1/L)
    m=sum(inv(F0+tau*(off+j)+delta)-inv(F0+tau*(off+j)-delta) for j in range(n))/tau
    maxv('inverse_tail',m-delta/math.pi)
    check('inverse_Cauchy_two_faces',abs(m-delta/math.pi)<4e-12)
   for d in (.00015,.002,.013,.18,.7):
    for j in range(n):
     if g[j]<=1:
      for i in np.flatnonzero(b>=d):
       h=(g[j]+g[j]**2/d)*Poi[i,j]/n
       check('deep_mass_relative_to_one_endpoint',mass[i,j]<=4*h+3e-10)
    for s in (.13,.37,1.):
     if d>s*s:continue
     z=d/s**2; alpha=z**(1/3); v=(alpha*d)**.5
     upper=np.mean(g<=s)+2*np.mean(n*w<alpha)+5*(math.sqrt(d/alpha)/s+v/alpha+d/v)
     nont+=upper<1;check('deterministic_count_nonvacuous_in_selected_cases',np.mean(b<=d)<=upper+3e-10)
# Complete Dirichlet/multiplicity adverse examples via full physical compression, arbitrary complex Haar vector.
for ms in ((1,1),(3,), (2,2),(3,3,2),(1,4,1,2),(11,1,3),(1,)):
 n=sum(ms)
 if n<2:continue
 for rep in range(20):
  ph=np.exp(1j*(.19+np.arange(len(ms))*tau/len(ms)))
  z=np.repeat(ph,ms); port=rng.normal(size=n)+1j*rng.normal(size=n);port/=np.linalg.norm(port)
  Q=null_space(port.conj()[None,:]);roots=eigvals(Q.T.conj()@(z[:,None]*Q))
  dark=np.abs(np.abs(roots)-1)<1e-10
  check('protected_compression_equals_zero_closed_gaps',sum(dark)==n-len(ms))
  for j,m in enumerate(ms):check('dark_eigenvalue_at_correct_clark_atom',sum(abs(roots-ph[j])<1e-8)==m-1)
  check('one_obligatory_augmented_zero',len(roots)+1==n)
# Exact N=2 Haar doublet CDF vs integration over its full continuum of ports, narrow/balanced edges.
for g in (.05,.13,.42,.9):
 for frac in (.0001,.01,.16,.71,.99,1.,1.4):
  s2=math.sin(g/4)**2; d=-math.log1p(-frac*s2)
  prob=1-math.sqrt(max(0,1-frac))
  P0=(1-math.sqrt(max(0,1-frac)))/2
  fn=lambda w:float(4*w*(1-w)<=frac)
  x=quad(fn,0,1,points=sorted(set([0.,P0,1-P0,1.])),epsabs=1e-12)[0]
  check('N2_exact_Haar_CDF_not_mark_independence',abs(x-prob)<1e-12)
  for w in (.01,.11,.5,.89,.99):
   rr=abs(w*np.exp(1j*g/4)+(1-w)*np.exp(-1j*g/4))**2
   check('actual_haar_direction_compression',abs(rr-(1-4*w*(1-w)*s2))<8e-16)
print(json.dumps({'checks':dict(sorted(C.items())),'total':sum(C.values()),'upper_budgets_below_one':int(nont),'maxima':M,'scope':'reverse finite Clark tests and protected eigenvalues; no native cold spacing inference'},sort_keys=True,indent=2))

