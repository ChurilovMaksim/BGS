#!/usr/bin/env python3
"""Finite matchings, complex planar poles, exceptional matrices and literal controls.
Requires NumPy, SciPy, mpmath. No claim to compute asymptotic BGS statistics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os,sys
if not __debug__ or sys.flags.optimize or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
 raise SystemExit('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
import itertools,math,json
import numpy as np
from scipy import linalg as la
from scipy.optimize import linear_sum_assignment
import mpmath as mp
cnt=Counter(); peaks={}; rng=np.random.default_rng(411925)
def check(b,k):
 if not b: raise AssertionError(k)
 cnt[k]+=1
def peak(s,x): peaks[s]=max(peaks.get(s,0),x)
def rs(A): return np.linalg.norm(A,'fro')/np.sqrt(len(A))
def unitary(n):return la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def op(A):return la.svdvals(A)[0]
def logs(e,n):return n/(2*np.pi)*(np.angle(e)-1j*np.log(abs(e)))
def matched(w,u,n):
 dw=(w[:,None].real-u[None,:].real+n/2)%n-n/2;vv=w[:,None].imag-u[None,:].imag
 cost=dw**2+vv**2;i,j=linear_sum_assignment(cost)
 return np.sqrt(np.mean(cost[i,j])),dw[i,j],vv[i,j],i,j
def scalar_tests():
 for T in range(1,76):
  B=[Q(T-1-k,T) for k in range(T-1)];coefs=[(B+[0])[k]-([0]+B)[k] for k in range(T)]
  for k in range(T):
   check(coefs[k]+Q(1,T)==int(k==0),'exact full finite-time coboundary coefficient')
  check(sum(B)==Q(T-1,2),'exact triangular conjugator budget')
 for i in range(1,101):
  for j in range(1,75):
   x=Q(i,40);y=Q(j,30)
   check(((x+y)**2-(x-y)**2)==4*x*y,'two-coordinate positive Schur error algebra')
def general():
 for n in [2,3,5,8,13]:
  for mode in range(3):
   V=unitary(n)
   if mode==0: U=unitary(n)
   elif mode==1:U=(V*np.exp(1j*np.resize([.412,1.922],n)))@V.conj().T
   else:U=(V*np.exp(1j*(.61+np.arange(n)*.007)))@V.conj().T
   A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
   if mode!=2:A=(A+A.conj().T)/2
   A-=np.trace(A)/n*np.eye(n);A/=op(A);eye=np.eye(n);u=logs(la.eigvals(U),n)
   for T in [1,2,4,8,12]:
    H=0*A;B=0*A;Ar=A.copy()
    for r in range(T):
     H+=Ar/T;B+=(T-1-r)/T*Ar;Ar=U@Ar@U.conj().T
    C=A-H;check(op(C-(B-U@B@U.conj().T))<1e-13,'true conjugating direction for noncommuting arrays')
    for h in [-.27,.13+.29j,-.319j]:
     t=1j*h/n;A0=la.expm(t*A)@U;e=la.eigvals(A0);W=la.expm(-t*B)@A0@la.expm(t*B)
     E=op(W@U.conj().T-eye-t*H);bd=4*abs(t)**2*T*np.exp(4*abs(t)*T)
     check(E<=bd+2e-14 and op(W-U)<=abs(t)+bd+2e-14,'single power of time in Duhamel operator remainder')
     delta=rs(W-U);check(op(W-U)<.5,'tested true near-unitary matrices meet operator hypothesis')
     TT,Q0=la.schur(W,output='complex');sw=la.svdvals(W);ew=np.diag(TT)
     VV=(Q0*(ew/abs(ew)))@Q0.conj().T
     q=rs(W-VV)**2
     check(abs(q-(sum(sw**2)+n-2*sum(abs(ew)))/n)<6e-14 and q<=np.mean(sw**2-1-2*np.log(sw))+3e-14 and q<=5*delta**2+3e-14,'singular-log determinant protects defective spectrum matching')
     z=logs(e,n);dist,dx,dy,i,j=matched(z,u,n)
     check(dist<=2*n*delta+3e-13 and dist<=2*abs(h)*rs(H)+2*n*bd+3e-13,'genuine complete complex log-spectrum Hungarian transport')
     check(np.max(abs(z.imag))<=abs(h)/(2*np.pi)+4e-14,'true nonunitary spectra have both bounded log-modulus signs')
     for z0 in [-.231+.72j,.578+1.23j]:
      s=(np.arange(347)+.217)*n/347
      cot=lambda pts:-np.pi/n/np.tan(np.pi*(s[None,:]+z0-pts[:,None])/n)
      hh=np.sum(cot(z),axis=0);base=np.sum(cot(u),axis=0)
      bound=np.pi/(z0.imag-abs(h)/(2*np.pi))*np.mean(abs(dx)+abs(dy))
      check(np.mean(abs(hh-base))<=bound+2e-11 and np.min(hh.imag)>0,'off-real cotangent common-origin upper score transport')
      J=.17
      for ss in s[::79]:
       c=np.exp(2j*np.pi*(ss+z0)/n);direct=1j*np.pi*np.trace(la.solve((eye-c*la.inv(A0)).T,(eye+c*la.inv(A0)).T).T)/n
       ex=np.sum(-np.pi/n/np.tan(np.pi*(ss+z0-z)/n))
       check(abs(ex-direct)<2e-12,'nonunitary matrix inverse and complex logarithmic poles agree')
     # Negative control: wrong similarity sign does not eliminate the mean-zero coboundary.
     if T>=2 and op(C)>1e-7:
      wrong=la.expm(t*B)@A0@la.expm(-t*B);check(op(wrong@U.conj().T-eye-t*H)>E/3,'wrong coboundary sign fails to cancel directional linear term')
def exceptional():
 for n in [2,3,6,9,16,24,41,64]:
  U=np.eye(n);J=np.diag(np.ones(n-1),1)
  for eps in [.017,.17,.45]:
   W=U+eps*J; e=np.diag(W);sv=la.svdvals(W);delta=rs(eps*J)
   check(np.all(e==1) and np.linalg.matrix_rank(W-U)==n-1 and abs(np.prod(sv)-1)<2e-14,'single eigenvalue full Jordan chain under a genuine near-unitary perturbation')
   cap=np.mean(sv**2-1-2*np.log(sv));check(abs(delta**2-cap)<1e-14,'nonzero Schur departure with exactly fixed poles')
  # Nearly singular weighted cyclic shifts: exactly known log radius -1.
  w=np.roll(U,-1,axis=0);cyc=w.copy();cyc[-1,0]=np.exp(-n)
  if n>=16:check(1-np.exp(-1)>2*rs(cyc-w),'small normalized HS without a lower singular bound fails uniform log transport')
  check(np.isclose(np.prod(la.svdvals(cyc)),np.exp(-n),rtol=1e-12,atol=0) and np.isclose(rs(cyc-w),(1-np.exp(-n))/np.sqrt(n)),'small normalized HS alone admits macroscopic radial change')
  for h in [-.83j,.25+.75j]:
   A=np.array([[0,1.3],[1.3,0.]])
   U=np.diag([1.,-1.]);S=la.expm(1j*h*A/n)@U
   check(la.norm(S@S-np.eye(2))<5e-16 and la.norm(S@S.conj().T-S.conj().T@S)>1e-6,'true nonnormal involution has unchanged whole spectrum')
  for v in [-.31,.27]:
   check(np.isclose(logs(np.array([np.exp(-2*np.pi*v/n)]),n)[0].imag,v),'unfolded vertical scalar sign and factor')
def analytic():
 for n in [5,11,23]:
  for v,y in itertools.product([-.42,.17,.55],[.78,1.38,1.91]):
   x=np.arange(4096)*n/4096;val=(np.pi/n)**2/(np.sin(np.pi*x/n)**2+np.sinh(np.pi*(y-v)/n)**2)
   exact=np.pi**2/(n*np.sinh(np.pi*(y-v)/n)*np.cosh(np.pi*(y-v)/n))
   check(abs(n*np.mean(val)-exact)<2e-13 and exact<=np.pi/(y-v)+1e-14,'exact complex cotangent derivative L1 normalization')
 for phase,vs in itertools.product([-.62,.17,.72],[-.7,.3]):
  z0=1.6j
  for z in [.26+1.7j,-1.12+2.21j,.41+3.1j]:
   for side in [-1,1]:
    for R in [40,100,400,2000]:
     w=side*R+phase+1j*vs;beta=.73;k=int(beta*R**2);aff=k*(1/(w-z)-1/(w-z0))
     check(abs(aff-beta*(z-z0))<30/R,'both horizontal escape faces create one affine coefficient, not spurious poles')
 # A real+imaginary spectrum dictates its local upper score via poles even if
 # real-axis projections and ALL radial multisets coincide but tags are swapped.
 for a,b,v in itertools.product([-.37,-.81],[.22,.66],[.21,.56]):
  L=[a+1j*v,b-1j*v];M=[a-1j*v,b+1j*v]
  def H(w,z):return sum(1/(u-z) for u in w)
  check(abs((H(L,.23+1.44j)-H(L,1.6j))-(H(M,.23+1.44j)-H(M,1.6j)))>1e-4,'joint tagged pole recovery cannot be replaced by angular and radial marginals')

def pulse_adaptive():
 # A genuine spatial squared-tent pulse is holomorphic in the physical
 # parameter. Test its full vector and first derivative by a separate real
 # convolution; no independent phases per Fourier row or site are used.
 for n in [5,8,11]:
  U=unitary(n);V=unitary(n);ev=np.linspace(-.9,.9,n);A=(V*ev)@V.conj().T
  m=np.arange(int(np.ceil(1.25*n)),int(np.floor(1.75*n))+1)
  wt=4*np.maximum(0,1-4*np.abs(m/n-1.5))
  # Compute all matrix powers for every real convolution support sample.
  grid=np.linspace(-116,116,9281)
  MM=(np.exp(1j*grid[:,None,None]*ev[None,None,:]/n)*V[None,:,:])@V.conj().T@U
  QH=np.column_stack([np.trace(np.linalg.matrix_power(MM,int(k)),axis1=1,axis2=2)/n for k in m])
  B=1.7;r=.84;K=lambda d: (B+2*r)/np.pi*np.sinc((B+2*r)*d/np.pi)*np.sinc(r*d/(2*np.pi))**4
  for h in [.39+.74j,-.63+.42j,-.51j]:
   C=((V*np.exp(1j*h*ev/n))@V.conj().T)@U
   q=np.array([np.trace(np.linalg.matrix_power(C,int(k)))/n for k in m])
   dq=np.array([1j*k*np.trace(A@np.linalg.matrix_power(C,int(k)))/(n*n) for k in m])
   kw=K(h-grid);kd=(K(h-grid+1e-5)-K(h-grid-1e-5))/2e-5
   recon=np.trapezoid(kw[:,None]*QH,grid,axis=0);der=np.trapezoid(kd[:,None]*QH,grid,axis=0)
   ez=logs(la.eigvals(C),n);pp=np.arange(-5000,5001)*n
   for origin in [.023*n,.17*n,.37*n,.82*n]:
    phase=np.exp(-2j*np.pi*m*origin/n);f=np.dot(phase,wt*q);x=(ez[:,None]+pp-origin).ravel()
    true=np.dot(np.sinc(x/4)**2,np.exp(3j*np.pi*x))
    check(abs(f-true)<1.9e-4,'direct spatial complex sinc pulse equals full single-origin finite clock vector')
    check(abs(np.dot(phase,wt*(q-recon)))<2e-6,'true entire pulse recovered by one real coupling convolution')
    check(abs(np.dot(phase,wt*(dq-der)))<2e-6,'whole complex derivative recovered by different real convolution')
 # The observation chooses a complex parameter separately at every origin.
 # Sparse controlled dates give an exact worst-case rarity envelope without
 # sup/E interchange; all unselected eigenvalues always coincide.
 for n in [64,256,1024]:
  k=int(np.sqrt(n));tags=np.arange(k)*n/k;sg=(-1.)**np.arange(k)
  hs=[u+1j*v for u in [-.93,0,.81] for v in [-.83,.41,.76]]
  origins=(np.arange(8192)+.152)*n/8192
  def stat(h):
   d=(tags[:,None]+(h*sg[:,None]).real/(2*np.pi)-origins[None,:]+n/2)%n-n/2
   vv=(h*sg).imag/(2*np.pi)
   return np.sum(np.maximum(0,1-abs(d)/.61)*np.maximum(0,1-abs(vv[:,None])/.32),axis=0)
  base=stat(0);disp=np.array([abs(stat(h)-base) for h in hs]);worst=np.max(disp,axis=0)
  check(np.mean(worst>1e-8)<=1.58*k/n+.001 and np.mean(worst)>np.max(np.mean(disp,axis=1))+1e-5,'after-origin maximizer truly improves on fixed parameter but full planar pole law stays locally flat')

def physical():
 mp.mp.dps=112;rec={}
 for n in [3,5,9,41]:
  I=mp.eye(n);M=mp.matrix(n);A=mp.matrix(n);r=[mp.exp(2*mp.j*mp.pi*k/n)for k in range(n)]
  env=lambda i:(1-r[7*i%n].real)*(1+r[i%n].real)
  for i in range(n):
   A[i,i]=r[7*i%n].real+env(i)*(mp.mpf('.1')+r[i%n].imag/100)-mp.mpf('.1')
   j=(i+1)%n;A[i,j]=mp.mpc(-3,-4)/1000*env(i+pow(2,-1,n));A[j,i]=mp.conj(A[i,j])
   for j in range(n):M[i,j]=r[-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j)%n]/mp.sqrt(n)
  check(mp.norm(A-A.H)<mp.mpf('1e-104') and mp.norm(M.H*M-I)<mp.mpf('1e-104'),'full native odd Weyl generator and metaplectic unitarity at 112 digits')
  # Tiny literal kick: controlled second-order Taylor with a strict O(10^-222)
  # bound on the omitted cubic. Applies at 41 as well as tiny gate sizes.
  t=mp.j*n*mp.mpf('1e-80');U=(I+t*A+t*t*(A*A)/2)*M
  fact=mp.norm(U-M);check(fact>mp.mpf('1e-82') and abs(fact/(abs(t)*mp.norm(A))-1)<mp.mpf('2e-31'),'literal nonzero quantum kick resolved beyond 80 decimal places')
  rec[str(n)]=mp.nstr(fact,8)
  if n==41:
   # Cure a common comparison shortcut: an actual complex test at 41 and the
   # bare one differ at the predicted literal first jet, far below float epsilon.
   g=mp.mpc('0.31e-22','-.27e-22')/n;E=I+0*A;term=I
   for k in range(1,7):term=term*A*g/k;E+=term
   dif=mp.norm(E*U-E*M);check(dif>mp.mpf('1e-80') and abs(dif/fact-1)<mp.mpf('1e-20'),'true 41-level nonreal perturbation retains its literal-vs-bare difference')
   continue
  for h in [mp.mpc('.21','.4'),mp.mpc('-.37','.25')]:
   Qm=mp.expm(mp.j*h*A/n)*U;v,_=mp.eig(Qm);us,_=mp.eig(U)
   z=logs(np.array([complex(x)for x in v]),n);u=logs(np.array([complex(x)for x in us]),n);dd=matched(z,u,n)[0]
   check(dd<=2*float(n*mp.norm(Qm-U)/mp.sqrt(n)) and min(abs(x)for x in v)>mp.mpf('.5'),'actual nonnormal spectra against literal reference, high-precision eigenvalues')
 return rec
scalar_tests();general();exceptional();analytic();pulse_adaptive();rec=physical()
print(json.dumps({'counts':dict(sorted(cnt.items())),'native_112_digit_kick_HS':rec,'scope':'finite actual and abstract tests; not a computation of a limiting BGS law, rate optimality or mean energy'},indent=2,sort_keys=True))
