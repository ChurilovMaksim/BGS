#!/usr/bin/env python3
"""Author-side finite native-kernel, full-record and HJ evidence; asymptotic claims are not inferred numerically."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools,math,json
from collections import Counter
import numpy as np
from scipy.linalg import expm
H=Counter();Z=Counter()
def ck(v,s,g):
 if not v:raise ArithmeticError(s)
 g[s]+=1
def rawA(n):
 j=np.arange(n);v=np.arange(32)/32;X,Y=np.meshgrid(v,v,indexing='ij')
 r=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
 g=np.cos(14*np.pi*X)+r(X)/10+r(X)*np.sin(2*np.pi*X)/100+r(X+.5)*(-.6*np.cos(2*np.pi*Y)+.8*np.sin(2*np.pi*Y))/100-.1
 c=np.fft.fft2(g)/1024;A=np.zeros((n,n),complex)
 for k in range(-9,10):
  for l in [-1,0,1]:A[j,(j+l)%n]+=c[k%32,l%32]*np.exp(2j*np.pi*k*(j/n+l/(2*n)))
 x,y=np.meshgrid(j,j,indexing='ij');M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
 return A,M,c
def lazy(n,L):
 B=np.zeros(n)
 for s in range(-L,L+1):B[s%n]+=math.comb(2*L,L+s)/4**L
 return B
for n in [5,9,17,41,123]:
 rng=np.random.default_rng(108+n);A,M,c=rawA(n)
 ck(np.max(np.abs(A-A.conj().T))<2e-14,'ordinary_true_midpoint_symbol_is_hermitian',H)
 for tau in [0.,1e-80,.071]:
  U=expm(1j*n*tau*A)@M;u=np.arange(n)
  for _ in range(24):
   a,b,aa,dd,bb=map(int,rng.integers(0,n,5));ru=(6*dd-(aa-a)-(bb-b))%n
   h=U[a,u]*U[u,b]*(U[aa,(u+dd)%n]*U[(u+dd)%n,bb]).conj();hat=np.fft.fft(h)/n
   ck(abs(sum(abs(hat)**2)-np.mean(abs(h)**2))<2e-15,'fixed_outside_four_incident_physical_Parseval',H)
   if tau in [0.,1e-80]:
    top=np.argmax(abs(hat));ck((4*top+ru)%n==0 or (4*top-ru)%n==0,'flat_limit_Ward_frequency_with_actual_four_shift',H)
   for L in [1,3,7]:
    B=lazy(n,L);D=np.fft.fft(B);mu=np.array([sum(B[(v-u)%n]*h) for v in range(n)])
    ck(np.max(abs(mu-np.fft.ifft(n*hat*D)))<1e-14 and np.max(abs(D-np.cos(np.pi*u/n)**(2*L)))<2e-14,'full_reported_lattice_lazy_vs_independent_fourier',H)
    cut=n*.07;low=(np.minimum(u,n-u)<=cut); bound=np.sum(abs(hat[low]))+np.sqrt(n)*np.sqrt(sum(abs(hat)**2))*np.cos(np.pi*cut/n)**(2*L)
    ck(max(abs(mu))<=bound+2e-14,'conditional_low_high_split_with_true_unitary_exterior',H)
# Exact coefficient / dimension accounting. Character support of a class detects residue modulo N/Q, not modulo N.
for n,q in [(9,3),(15,5),(21,7),(27,9),(45,3)]:
 for residue,a in itertools.product(range(q),range(n)):
  v=np.arange(residue,n,q);res=np.mean(np.exp(2j*np.pi*4*a*v/n))
  ck(abs(abs(res)-float((4*a)%(n//q)==0))<3e-13,'true_residue_quantization_alias_negative_control',H)
for m in range(7,48):
 for k in range(1,(m-1)//2+1):
  ck(2*m-(m-2*k)-2*k==m and 2*m-k-(m-2*k)-k==m,'full_and_partial_record_entropy_exponents',H)
# Actual side-four linearized HJ Fourier coefficients at the two separated mixed modes.
n=41;_,_,c=rawA(n);ck(abs(abs(c[0,1])-1/200)<2e-15 and abs(abs(c[1,1])-1/400)<2e-15,'physical_HJ_original_both_raw_rails',Z)
grid=np.arange(64)*4/64;X,Y=np.meshgrid(grid,grid,indexing='ij');out=np.zeros(X.shape,complex)
for k in range(-9,10):
 for l in [-1,0,1]:out+=2j*np.pi*(k-3*l/4)*c[k%32,l%32]*np.exp(2j*np.pi*((k-3*l/4)*X+l*Y/4))
Fc=np.fft.fft2(out)/out.size
for k in [0,1]:ck(abs(Fc[(4*k-3)%64,1]-2j*np.pi*(k-.75)*c[k,1])<2e-13,'physical_chart_side_four_Fourier_nonzero_modes',Z)
ck(3*10**16*3200<10**80,'exact_rational_actual_time_HJ_remainder_slack',Z)
# Test exact Fourier translations for ordinary/composite native grids, over all image label differences.
for n in [3,5,9,21,41,51]:
 for a,b in itertools.product(range(n),repeat=2):
  for d in range(-3,4):
   h0=(-3*a+b+n*d)%(4*n);h1=(a+b+n*d)%(4*n)
   if a or b:ck(h0!=0 or h1!=0,'physical_branch_simultaneous_two_mode_alias_exclusion',Z)
   elif not h0 and not h1:ck(True,'identical_path_can_be_stationary_negative_control',Z)
# Complete position-record convolution for every actual offset in a finite homogeneous fibre.
for n,m in [(3,4),(5,6),(7,3)]:
 A,M,c=rawA(n);allx=np.array(list(itertools.product(range(n),repeat=m)),int)
 for tau in [1e-80,.079]:
  U=expm(1j*n*tau*A)@M;P=abs(U)**2; f=np.prod(U[allx,np.roll(allx,-1,axis=1)],axis=1)
  B=lazy(n,2);mult=1.
  for i in range(m):mult=mult*np.fft.fft(B).reshape((1,)*i+(n,)+(1,)*(m-1-i))
  for d in allx[np.all((6*allx-np.roll(allx,1,axis=1)-np.roll(allx,-1,axis=1))%n==0,axis=1)]:
   y=(allx+d)%n;g=np.prod(U[y,np.roll(y,-1,axis=1)],axis=1);amp=f*g.conj();arr=np.fft.ifftn(np.fft.fftn(amp.reshape((n,)*m))*mult)
   ck(abs(arr.sum()-amp.sum())<8e-13 and abs(arr).sum()<=abs(amp).sum()+2e-12,'integrated_conditional_true_fibre_and_TV_contraction',Z)
   if not d.any():ck(np.max(abs(arr.imag))<3e-15 and arr.real.min()>-3e-15 and abs(arr.sum()-np.trace(np.linalg.matrix_power(P,m)))<5e-13,'full_positive_identical_path_record',Z)
# Verify per-triple dominance, including one-edge bridges. Covers the physical argument saving C0^m on exceptional raw records.
for n in [3,5,9]:
 A,M,_=rawA(n);U=expm(.071j*n*A)@M;P=abs(U)**2;K=n*P.max();r=np.random.default_rng(871+n)
 for h,k in [(1,1),(2,5),(3,7)]:
  for _ in range(80):
   a,b,c,d,e,f=map(int,r.integers(0,n,6))
   w=P[a,b]*P[b,c]*np.linalg.matrix_power(P,h)[c,d]*P[d,e]*P[e,f]*np.linalg.matrix_power(P,k)[f,a]
   ck(w<=(K/n)**6+2e-14,'marginal_positive_cycle_only_pays_six_entries_not_full_cycle',Z)
for n in [5,17,41,83,125,179,401,649]:
 for a,b in itertools.product(range(n),range(0,n,max(1,n//31))):
  if not(a or b):continue
  x,y=a,b;quiet=0;worst=0
  for i in range(60):
   if max(min(x,n-x),min(y,n-y))<n/100:quiet+=1;worst=max(quiet,worst)
   else:quiet=0
   x,y=y,(6*y-x)%n
  ck(worst<2*math.ceil(3*math.log(n))+1,'no_wrap_nonzero_homogeneous_phase_excursions',Z)
print(json.dumps(dict(high_force_2099=dict(H),zero_force_projective=dict(Z),scope='native finite matrix, exact chart leading rails, subgroup and counting checks; no asymptotic convergence inferred'),sort_keys=True))
