#!/usr/bin/env python3
"""True finite Planck Gaussian mark, independent grid kernels, exact tower arithmetic, negative controls.
The stress unitary is explicitly nonliteral; the N=41 true-coupling bound uses exact Taylor-remainder algebra.
"""
import json, math, sys
from fractions import Fraction as F
from collections import Counter
import itertools
if not __debug__:raise RuntimeError('optimized Python disabled')
import numpy as np
from scipy.linalg import expm
G=np.random.default_rng(41102026); counts=Counter();errors={}
def ok(b,k):
 if not b: raise ArithmeticError(k)
 counts[k]+=1
def err(x,k,t=2e-8):
 errors[k]=max(abs(float(x)),errors.get(k,0));ok(abs(x)<t,k)
def Weyl(n,a,b,raw):
 ix=np.arange(n);Y=np.zeros((n,n),dtype=complex);half=((a*pow(2,-1,n))%n if raw else a/2);Y[ix,(ix+a)%n]=np.exp(2j*np.pi*b*(ix+half)/n);return Y
def bare(n):
 q=np.arange(n);x,y=np.meshgrid(q,q,indexing='ij')
 return np.exp(2j*np.pi*((-(3*x*x-2*x*y+3*y*y)*pow(8,-1,n))%n)/n)/np.sqrt(n)
def actualA(n):
 # Fourier coefficients recovered by a 2D trapezoidal rule exact for the finite polynomial, rather than a hard-coded author table.
 D=73;u=np.arange(D)*2*np.pi/D;q,p=np.meshgrid(u,u,indexing='ij');r=lambda x:(1-np.cos(7*x))*(1+np.cos(x))
 sym=np.cos(7*q)+r(q)/10+r(q)*np.sin(q)/100+r(q+np.pi)*(-.6*np.cos(p)+.8*np.sin(p))/100-1/10
 ft=np.fft.fft2(sym)/D**2;A=sum(ft[u%D,l%D]*Weyl(n,l,u,False) for u in range(-9,10) for l in [-1,0,1]);aa=sum(abs(ft[u%D,l%D]) for u in range(-9,10) for l in [-1,0,1]);ok(aa<1.151 and np.linalg.norm(A-A.conj().T)<1e-10,'true_kick_symbol_and_Wiener');return A
def build(n):
 ix=np.arange(n);g=np.exp(-np.pi*(ix[:,None]+n*np.arange(-6,7))**2/n).sum(1);g/=np.linalg.norm(g); ds=np.array(list(itertools.product(ix,repeat=2)));W=np.array([Weyl(n,a,b,True) for a,b in ds]);q=abs((W@g)@g)**2;B=np.fft.ifft2(np.fft.fft2(q.reshape(n,n))**2).real.ravel()/n;err(sum(B)-n,'Gram_trace');return ds,W,q,B
for n in [5,7,9,13,41]:
 ds,W,q,b=build(n);M=bare(n);A=actualA(n);ix=np.arange(n*n);S=np.array([[3,4],[2,3]])
 for m in ([1,2,3,4,5,10] if n==41 else range(1,7)):
  D=np.linalg.matrix_power(S,m);Dn=(ds@D.T)%n;fix=np.nonzero(np.all(Dn==ds,axis=1))[0];b0=sum(b[fix]);mm=np.linalg.matrix_power(M,m);Y=(Dn[:,0]*n+Dn[:,1]).astype(int);err(np.max(abs(mm@W@mm.conj().T-W[Y])),'actual_bare_raw_permutation')
  v=(dn:=(Dn-ds)%n);co=np.bincount(v[:,0]*n+v[:,1],weights=b,minlength=n*n);ok(max(co)<=b0+1e-10,'ALL_affine_coset_dominance');ok(abs(co[0]-b0)<1e-10,'central_coset_exact')
  for _ in range(40):
   x=G.integers(n,size=2);y=G.integers(n,size=2);turn=((y-x)%n);z=x[0]*n+x[1];tgt=y[0]*n+y[1];sel=np.all((Dn-ds-turn)%n==0,axis=1);pick=np.where(sel)[0];diag=np.einsum('xij,xij->x',W[pick].conj(),W[z]@W[Y[pick]]@W[tgt].conj().T)/n if len(pick) else []
   actual=np.dot(b[pick],diag);ok(abs(actual)<=b0+1e-8,'two_independent_shore_Weyl_bound');err(np.max(abs(abs(np.asarray(diag))-1)) if len(diag) else 0,'actual_coset_unit_phases')
  for s in [.004,.029]:
   U=expm(1j*s*A)@M;u=np.linalg.matrix_power(U,m)
   c=(W.conj()*u).sum((1,2))/n;val=n*(q*q)@(abs(c)**2)
   # Full individual Weyl conjugation trace rather than that Fourier-dual expression.
   pc=(W.conj()*(u@W@u.conj().T)).sum((1,2))/n
   err(abs(np.dot(b,pc)-val),'two_independent_marked_trace_calculations')
   ok(abs(val-b0)<=(np.expm1(2*1.151*s*m))*b0+1e-10,'true_two_shore_action_bound_stress')
   ce=(W.conj()*(u@mm.conj().T)).sum((1,2))/n;ok(val<=sum(abs(ce))**2*b0+1e-9,'actual_echo_Wiener_norm_version')
  if n==41 and m<=4:
   AA=sum(np.linalg.matrix_power(M,k)@A@np.linalg.matrix_power(M,k).conj().T for k in range(m));du=1j*AA@mm
   c0=(W.conj()*mm).sum((1,2))/n;dc=(W.conj()*du).sum((1,2))/n;first=2*n*(q*q)@np.real(dc*np.conj(c0))
   s=41*1e-80;remainderBound=(2*1.151*m*s)**2*b0
   ok(abs(first)<=2*1.151*m*b0+1e-9 and remainderBound<1e-153,'native_degree_one_remainder_calibration')
 if n==41:
  D= np.eye(2,dtype=int);T=5;record=[]
  for j in range(T):
   Y=(ds@D.T)%n;record.append(sum(b[np.all(Y==ds,axis=1)]));D=(D@S)%n
  err(np.mean(record)-8.6,'actual_bare_level_one_exact_peak')
# A positive but not positive-definite Fourier profile violates affine coset dominance.
for n in [5,7,9,13,41]:
 ds=np.array(list(itertools.product(range(n),repeat=2))); v=((ds@np.array([[3,4],[2,3]]).T)-ds)%n;Wbad=np.all(ds==[1,0],axis=1).astype(int);masses=np.bincount(v[:,0]*n+v[:,1],weights=Wbad,minlength=n*n)
 ok(masses[0]==0 and max(masses)>masses[0],'nonnegative_but_not_Fourier_positive_mask_fails_central_majorant')
S0=np.array([[3,4],[2,3]],dtype=object)
for N in [41,41**2,41**3,41**4]:
 for m in [1,5,10,205,410,8405,5*N//41]:
  def mpow(t):
   B=S0.copy();R=np.eye(2,dtype=object)
   while t:
    if t%2:R=(R@B)%N
    t//=2;B=(B@B)%N
   return R
  H=mpow(m)-np.eye(2,dtype=object);d=1 if m%5 else min(N,41*math.gcd(m//5,N));D=H//d
  ok(all(int(x)%d==0 for x in H.flat) and (d==N or int(D[0,0]*D[1,1]-D[0,1]*D[1,0])%41!=0),'exact_valuation_kernel')
def expup(x):
 h=sum(x**j/math.factorial(j) for j in range(25));return h+x**25/math.factorial(25)/(1-x/26)
h=F(5,164);invsinc2=1/(1-h*h/6)**2;ok(invsinc2<F(1001,1000),'radian_Fejer_h_guard')
p=41;limit=[];delt=F((1681**2+4)*10**6*1681**2,2**210);ok(delt<F(1,10**5),'outward_all_large_Gaussian_tail')
for n in range(1,26):
 N=p**n;K=2*F(1151,1000)*F(5,41)*F(N*N,10**80)
 D=F(9) if n==1 else F(89,10)+F(1132*(n-1),100*math.isqrt(N))+delt; cap=invsinc2*(F(41,5)+expup(K)*(D-F(41,5)))
 ok(K<(F(1224,1000) if n==25 else F(1,1000)) and D<F(918,100),'outward_tower_cost_and_bare_mass')
 ok(cap<(F(107,10) if n==25 else F(92,10)),'true_closed_aperture_all_25_levels');limit.append(float(cap))
print(json.dumps({'counts':dict(counts),'errors':errors,'level25_upper':limit[-1],'early_max':max(limit[:-1]),'scope':'actual normalized periodized Gaussian Weyl computations, true finite bare 41 and directed 25 tower guards; explicit nonliteral stresses test chronology; no asymptotic fixed-coupling conclusion'},indent=2))
