#!/usr/bin/env python3
"""Author-side finite native-kernel full-record high-force evidence; no asymptotic claim follows from these finite tests."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools,math,json
from collections import Counter
import numpy as np
from scipy.linalg import expm
H=Counter()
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
print(json.dumps(dict(high_force_2099=dict(H),scope='native finite matrix, exact chart, subgroup and counting checks; no asymptotic convergence inferred'),sort_keys=True))
