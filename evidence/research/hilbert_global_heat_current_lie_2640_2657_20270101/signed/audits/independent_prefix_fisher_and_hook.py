#!/usr/bin/env python3
if not __debug__: raise RuntimeError('optimized Python unsupported')
import math, json, itertools
from collections import Counter
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(413384); counts=Counter()
def ck(k,y):
 if not y: raise ArithmeticError(k)
 counts[k]+=1
def parts(n,m):
 if n==0: yield ();return
 for j in range(1,min(n,m)+1):
  for p in parts(n-j,j): yield (j,)+p
# Work in power-sum class functions from the physical Markov generator, not the hook eigenbasis.
for k in range(1,17):
 ps=list(parts(k,k)); ix={p:i for i,p in enumerate(ps)}; u=ix[k,]; a=[]
 for p in ps:
  row=Counter()
  for i,n in enumerate(p):
   for v in range(1,n):row[ix[tuple(sorted(p[:i]+p[i+1:]+(v,n-v),reverse=True))]]-=n
   for j in range(i):row[ix[tuple(sorted(tuple(x for h,x in enumerate(p) if h not in (i,j))+(n+p[j],),reverse=True))]]-=2*n*p[j]
  a.append(row)
 c=[int(i==u) for i in range(len(ps))]; ev=[-k*(k-1-2*l) for l in range(k)]
 for r in range(15):
  ck('exact_cut_join_hook_moment',k*c[u]==sum(v**r for v in ev)); c=[sum(x*c[j] for j,x in row.items()) for row in a]
 if k<=9:
  mat=np.array([[a[i].get(j,0) for j in range(len(ps))] for i in range(len(ps))],float)
  for N in (k,k+4,3*k):
   for t in (.033,.47,1.3):
    p=expm((mat/(2*N)-np.eye(len(ps))*k/2)*t)[u,u]; x=k*t/(2*N); pred=np.exp(-k*t/2)*np.sinh(k*x)/(k*np.sinh(x)); ck('finite_true_heat_cut_join',abs(p-pred)<1e-12)
    if N==k:ck('boundary_k_equals_N',abs(p-(1-np.exp(-N*t))/(2*N*np.sinh(t/2)))<1e-12)
# Quantile transport Fubini identity by exact piecewise cubic integrals on independent repeated rational samples.
for N in range(3,25):
 for _ in range(12):
  d=13; y=sorted([F(int(v),d) for v in rng.integers(0,d*N+1,N)]); c=0;r=0;x=F(0); 
  for v in y+[F(N)]:r+=((v-c)**3-(x-c)**3)/3;c+=1;x=v
  l=sum((v-F(2*i+1,2))**2 for i,v in enumerate(y))+F(N,12); ck('rational_quantile_transport_cost',l==r)
# Compare actual finite-CUE interval variance in two independent ways: Fourier Gram of count and boundary pair integral.
xx,ww=leggauss(100)
for N in (3,5,11,21,41):
 n=np.arange(-(N//2),N//2+1)
 for f in (.011,.17,.42,.5,.71,.99):
  v=f*N; d=n[:,None]-n[None,:]; G=f*np.sinc(d*f)*np.exp(1j*np.pi*d*f); var=(G-G@G).trace().real; b=min(v,N-v); integ=0
  for l,r in ((0,b),(b,N/2)):
   w=l+(r-l)*(xx+1)/2; K2=(np.sinc(w)/np.sinc(w/N))**2; integ+=np.dot(ww,(r-l)*np.minimum(w,b)*K2)
  ck('true_CUE_kernel_count_variance',abs(integ-var)<2e-10)
# Positive sharp comb at k~N as well as k<<N, bounded k*t. No independence of lower traces.
for k in range(1,33):
 for n in (k,2*k,7*k,41*k):
  for c in (.01,.9,4.):
   t=c/k; x=k*t/(2*n); fac=np.sinh(k*x)/(k*np.sinh(x)); ck('comb_heat_lower_bound',fac>=1-1e-13 and np.exp(-k*t/2)*fac<=1+1e-12)
print(json.dumps({'status':'PASS','checks':dict(counts)},indent=2,sort_keys=True))
