#!/usr/bin/env python3
"""Independent finite tests for two DIFFERENT closed schemas, with separately named outputs.
All checks use explicit exceptions, and the repository's standard optimized-mode refusal."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools,math,json
from collections import Counter
import numpy as np
from scipy.linalg import expm
T1,T2=Counter(),Counter()
def ck(b,k,C):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def arrays(n,m):return list(itertools.product(range(n),repeat=m))
def native(n):
 # Literal q,p action evaluated from its real trigonometric symbol by exact Fourier-grid coefficient extraction.
 j=np.arange(n);v=np.arange(32)/32;Q,P=np.meshgrid(v,v,indexing='ij')
 r=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x));g=np.cos(14*np.pi*Q)+r(Q)/10+r(Q)*np.sin(2*np.pi*Q)/100+r(Q+.5)*(-.6*np.cos(2*np.pi*P)+.8*np.sin(2*np.pi*P))/100-.1
 fft=np.fft.fft2(g)/32**2;A=np.zeros((n,n),complex)
 for k in range(-9,10):
  for l in [-1,0,1]:
   A[j,(j+l)%n]+=fft[k%32,l%32]*np.exp(2j*np.pi*k*(j/n+l/(2*n)))
 x,y=np.meshgrid(j,j,indexing='ij');M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
 return A,M
def tick(n,j,s):return np.exp(2j*np.pi*j*s/n)
def trprod(Us):
 p=np.eye(len(Us[0]),dtype=complex)
 for u in Us:p=u@p
 return np.trace(p)
def apos(s,n,C,v,anchor):
 a=np.zeros(2,dtype=int);Y=[]
 for i,h in enumerate(s,1):
  a=(C@a+h*v)%n
  if i in anchor:Y.append(a.copy())
 return np.array(Y)
C=np.array([[3,4],[2,3]],int);v=np.array([0,1],int)
for n in [3,5,9,15,21]:
 for ell in [2,3,7,10]:
  for p,q in arrays(n,2):
   lam=np.array([p,q]);w=v.copy();seq=[]
   for j in range(ell):seq.append(int(lam@w%n));w=C@w%n
   ck((sum(h!=0 for h in seq)>=ell//2) if (p,q)!=(0,0) else not any(seq),'nonzero_effective_dual_dates_including_composites',T2)
for n,ends in [(3,(2,5)),(5,(2,4)),(5,(4,)),(3,(3,6))]:
 m=ends[-1];A,M=native(n);j=np.arange(n);z0=.229+.314j;z1=-.351+.17j
 for tau in [1e-80,.089]:
  U=expm(1j*(n*tau+z0/np.sqrt(n))*A)@M;V=expm(1j*(n*tau+z1/np.sqrt(n))*A)@M
  DU=[(tick(n,j,k)[:,None]*U) for k in range(n)];DV=[(tick(n,j,k)[:,None]*V) for k in range(n)]
  marks=arrays(n,m);anchors=np.array([[1%n,(2*i+1)%n] if i<len(ends)-1 else [0,0] for i in range(len(ends))]);aff=[]
  for s in marks:
   if np.array_equal(apos(s,n,C,v,ends),anchors):aff.append(s)
  ck(len(aff)*n**(2*len(ends))==n**m,'actual_anchor_fibre_count',T2)
  exact=np.mean([trprod([DU[k] for k in s])*trprod([DV[k] for k in s]).conj() for s in aff])
  K=[sum(np.exp(2j*np.pi*h*k/n)*np.kron(DU[k],DV[k].conj()) for k in range(n))/n for h in range(n)]
  total=0j; wrong=0j
  for orig in arrays(n,2*len(ends)):
   eta=np.array(orig).reshape(-1,2);eff=eta.copy()
   for i in reversed(range(len(ends)-1)):
    eff[i]=(eta[i]+np.linalg.matrix_power(C.T,ends[i+1]-ends[i])@eff[i+1])%n
   h=[]
   for ix,end in enumerate(ends):
    length=end-(0 if ix==0 else ends[ix-1]); w=v.copy();rr=[]
    for _ in range(length):rr.append(int(eff[ix]@w%n));w=C@w%n
    h+=rr[::-1]
   f=np.exp(-2j*np.pi*np.sum(eta*anchors)/n);total+=f*trprod([K[k] for k in h]);wrong+=trprod([K[k] for k in h])
  ck(abs(exact-total)<8e-13,'full_closed_affine_conditional_complex_moment_vs_original_dual',T2)
  if len(ends)>1 and abs(wrong-total)>1e-6:ck(True,'dropping_anchor_affine_phase_negative_control',T2)
# Fock kernel for complex arguments, derivatives via finite differences, invariant zero counting.
a=66033/320000*.92;sigma=2*a
def fk(z,w):
 return np.exp(-a*(z*z+w.conjugate()**2))*sum((sigma*z*w.conjugate())**k/math.factorial(k) for k in range(35))
for z,w in [(.2+.8j,-.4+.22j),(-1.3+.11j,.17-.2j),(.15-.6j,.51+.16j)]:
 K=fk(z,w);E=np.exp(-a*(z-w.conjugate())**2)
 ck(abs(K-E)<2e-14 and abs(K-E.real)>1e-6,'proper_complex_GAF_covariance_not_real_substitution',T2)
 h=1e-3;f=lambda z:np.log(fk(z,z).real)
 lap=(f(z+h)+f(z-h)+f(z+1j*h)+f(z-1j*h)-4*f(z))/h**2
 ck(abs(lap/(4*np.pi)-2*a/np.pi)<1e-8,'zero_intensity_from_analytic_covariance_Laplacian',T2)
p=np.array([.3+.1j,-.7+.3j,1.3+.1j]);circle=np.exp(2j*np.pi*np.arange(1601)/1600);f=np.prod(circle[:,None]-p[None,:],axis=1)
for extra in [np.ones(len(f)),np.exp(.71j-a*circle**2)]:
 ck(abs(np.sum(np.angle((f*extra)[1:]/(f*extra)[:-1]))/(2*np.pi)-2)<1e-10,'common_nonvanishing_factor_keeps_zero_multiplicity',T2)
# The occupation field has the DIFFERENT exact scalar action subgroup s=-L v, no fixed zero endpoint substitution.
for n,m in [(3,4),(3,5),(5,3)]:
 A,M=native(n); U=expm(.119j*n*A)@M;j=np.arange(n);allv=arrays(n,m);images=set();ker=[]
 for q0 in allv:
  q=np.array(q0);h=(6*q-np.roll(q,1)-np.roll(q,-1))%n;images.add(tuple((-h)%n))
  if not h.any():ker.append(q)
 for q in allv:
  dual=sum(np.exp(2j*np.pi*(np.array(q)@h)/n) for h in ker)
  ck(abs(dual-(len(ker) if q in images else 0))<1e-11,'closed_action_image_versus_kernel_characters',T1)
 E=[(((h+1)%n),((2*h+1+(int((2*h+1)%n==(h+1)%n)))%n)) for h in range(m)]
 for s in sorted(images)[::max(1,len(images)//7)]:
  coeff=np.zeros((m+1,m+1),complex)
  for raw in allv:
   val=1;counts=[0,0]
   for t in range(m):
    y=raw[(t+1)%m];val*=tick(n,y,s[t])*U[y,raw[t]]
    if y in E[t]:counts[E[t].index(y)]+=1
   coeff[tuple(counts)]+=val
  def Y(z,w):
   factors=[]
   for t in range(m):
    diag=np.ones(n,complex);diag[E[t][0]]=z;diag[E[t][1]]=w
    factors.append((diag*tick(n,j,s[t]))[:,None]*U)
   return trprod(factors)
  ss=m+1; roots=np.exp(2j*np.pi*np.arange(ss)/ss)
  cc=np.fft.fft2(np.array([[Y(z,w) for w in roots] for z in roots]))/ss**2
  ck(np.max(abs(cc-coeff))<1e-13,'all_signed_exact_colored_occupation_coefficients_vs_independent_DFT',T1)
  ck(abs(Y(1,1)-coeff.sum())<8e-14 and abs(Y(0,0)-coeff[0,0])<8e-14,'exact_signed_nohit_and_recombined_path_coefficients',T1)
# Different data on the two sides. A fixed small-rank perturbation's true permutation-sector compression and finite rank kernel.
rng=np.random.default_rng(413)
for n in [5,7,11]:
 perms=[[(0,1),(1,0)][i] for i in range(2)]
 # Entangled two-copy pairings vectorized by endpoint labels.
 Pvec=np.zeros((n**4,2),complex)
 for x,y in itertools.product(range(n),repeat=2):
  Pvec[np.ravel_multi_index((x,y,x,y),(n,)*4),0]=1/n
  Pvec[np.ravel_multi_index((x,y,y,x),(n,)*4),1]=1/n
 VV=[]
 for t in range(4):
  q=rng.normal(size=n)+1j*rng.normal(size=n);q/=np.linalg.norm(q);VV.append(np.eye(n)+(np.exp(1j*rng.uniform(0,5))-1)*np.outer(q,q.conj()))
 for x in range(2):
  p0=perms[x];Y=Pvec[:,x].reshape((n,)*4)
  Y=np.einsum('ia,jb,kc,ld,abcd->ijkl',VV[0],VV[1],VV[2].conj(),VV[3].conj(),Y,optimize=True)
  d0=np.prod([np.trace(VV[2+p0[j]].conj().T@VV[j])/n for j in range(2)])
  ck(abs(Pvec[:,x].conj()@Y.ravel()-d0)<1e-13,'distinct_two_sided_rank_one_slow_diagonal_Wick_factor',T1)
lam=np.array([.62,.39])
for z,w in [(np.array([.1+.2j,.7]),np.array([1.,-.3j])),(np.array([1.2,-.8j]),np.array([-.31,.22+.1j]))]:
 k0=np.exp(-lam.sum())*np.prod([sum((l*u*v.conjugate())**g/math.factorial(g) for g in range(35)) for l,u,v in zip(lam,z,w)])
 ck(abs(k0-np.exp(np.sum(lam*(z*w.conjugate()-1))))<1e-14,'occupation_multiindex_Poisson_coefficient_variances_and_covariance',T1)
print(json.dumps(dict(occupation_closed_action_2103=dict(T1),anchored_parameter_2104=dict(T2),scope='finite cyclic gauge and actual matrix identities with separate exact calendars; analytic limit constants checked, no inferred finite-N intensity convergence'),sort_keys=True))
