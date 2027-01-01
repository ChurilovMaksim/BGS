#!/usr/bin/env python3
"""Finite true native trace targets with a controlled O((jNτ)^2) remainder; independent cut/join heat replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise RuntimeError('Assertions required; -O and -OO are refused.')
from itertools import product
import math,json
import numpy as np
import scipy.linalg as la
from scipy.optimize import root
import mpmath as mp
mp.mp.dps=106; N=41; pi=mp.pi; ii=mp.j; tau=mp.mpf('1e-80'); roots=[mp.exp(2*pi*ii*j/N) for j in range(N)]
M=mp.matrix(N,N); A=mp.zeros(N,N)
for x in range(N):
 c=lambda h,q: mp.cos(2*pi*h*q/N);s=lambda h,q:mp.sin(2*pi*h*q/N);r=lambda q:(1-c(7,q))*(1+c(1,q))
 A[x,x]=c(7,x)+r(x)/10+r(x)*s(1,x)/100-mp.mpf('.1')
 z=mp.mpc(-3,-4)/5*r((x+pow(2,-1,N))%N)/200; A[x,(x+1)%N]=z;A[(x+1)%N,x]=mp.conj(z)
 for y in range(N): M[x,y]=roots[(-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
assert mp.norm(A-A.H)<mp.mpf('1e-100') and abs(sum(A[i,i] for i in range(N)))<mp.mpf('1e-99')
# ||A||op <= max absolute row sum for A Hermitian; sum independent operator-norm Taylor bounds.
An=max(sum(abs(A[i,j]) for j in range(N)) for i in range(N)); assert An<2
F=M.copy();bare=[];native=[]
for j in range(1,4):
 tr=sum(F[i,i] for i in range(N))/N
 corr=ii*tau*j*sum(A[i,v]*F[v,i] for i in range(N) for v in [i,(i+1)%N,(i-1)%N]);bare.append(tr);native.append(tr+corr)
 if j<3:F=F*M
# The missing second and higher coefficients of the complete j-fold product have operator-norm sum ≤e^a−1−a≤a² e^a/2.
rem=(3*N*tau*An)**2*mp.exp(3*N*tau*An)/2;assert rem<mp.mpf('1e-154') and max(abs(a-b) for a,b in zip(bare,native))>mp.mpf('1e-82')
targetdet=mp.det(M);assert abs(abs(targetdet)-1)<mp.mpf('1e-99')
def parts(j,lo=1):
 if not j:yield ();return
 for a in range(lo,j+1):
  for p in parts(j-a,a):yield (a,)+p
def heatk(lambdas,k,t):
 n=len(lambdas); ps=list(parts(k));ix={p:i for i,p in enumerate(ps)}; B=-k/2*np.eye(len(ps));T={j:np.mean(lambdas**j) for j in range(1,k+1)}
 for l,p in enumerate(ps):
  for i,a in enumerate(p):
   rr=list(p);rr.pop(i)
   for b in range(1,a):B[l,ix[tuple(sorted(rr+[b,a-b]))]]-=a/2
   for j in range(i+1,len(p)):
    rj=list(p);c=rj.pop(j);rj.pop(i);B[l,ix[tuple(sorted(rj+[a+c]))]]-=a*c/n**2
 vals=np.array([math.prod(T[j] for j in p) for p in ps]);return (la.expm(t*B)@vals)[ix[k,]]
rows=[];hu=0
for J in [1,2,3]:
 k=2*J+1;nn=[N//k+(a<N%k) for a in range(k)];t0=[2*pi*a/k for a in range(k)];gamma=mp.arg(targetdet*mp.exp(-ii*sum(n*v for n,v in zip(nn,t0))))/N;c=[x+gamma for x in t0];jit=[[(mp.mpf(b)-(n-1)/2)/(n*N**3) for b in range(n)] for n in nn]
 W=[[sum(mp.exp(ii*j*(c[a]+h)) for h in jit[a])/N for a in range(k)] for j in range(1,J+1)];d=mp.matrix(k,1)
 for _ in range(14):
  fl=mp.matrix(k,1);der=mp.matrix(k,k);fl[0]=sum(nn[a]*d[a] for a in range(k))/N
  for a in range(k):der[0,a]=mp.mpf(nn[a])/N
  for j in range(1,J+1):
   z=[W[j-1][a]*mp.exp(ii*j*d[a]) for a in range(k)];out=sum(z)-native[j-1]
   fl[2*j-1],fl[2*j]=out.real,out.imag
   for a in range(k):v=ii*j*z[a];der[2*j-1,a],der[2*j,a]=v.real,v.imag
  if mp.norm(fl)<mp.mpf('1e-99'):break
  d-=mp.lu_solve(der,fl)
 assert mp.norm(fl)<mp.mpf('1e-99')
 ang=[c[a]+d[a]+h for a in range(k) for h in jit[a]];lam=[mp.exp(ii*y) for y in ang];rr=max(abs(sum(z**j for z in lam)/N-native[j-1]) for j in range(1,J+1));de=abs(mp.fprod(lam)-targetdet);ming=min(abs(lam[i]-lam[j]) for i in range(N) for j in range(i));assert rr<mp.mpf('1e-98') and de<mp.mpf('1e-98') and ming>mp.mpf('1e-8')
 num=np.array([complex(x) for x in lam]);g=[]
 for T in [.1,.5,1,1.5]:
  z=heatk(num,k,T/k);assert abs(z)>.2;g.append(float('%.12g'%abs(z)));hu+=1
 rows.append({'J':J,'k':k,'min_chord_spacing':float('%.9g'%float(ming)),'max_actual_target_normalized_error_below':'1e-98 plus analytic 1e-154 remainder','carrier_true_heat_abs_at_kt_0p1_0p5_1_1p5':g})
# Nondivisible dimensions and nonzero complex targets unrelated to U_41: a distinct finite rounding check.
rng=np.random.default_rng(591721);cases=0;ether=[]
for N,J in product([73,97,163,305,601],[1,2,3,4,5]):
 k=2*J+1;nn=N//k+(np.arange(k)<N%k);cc=2*np.pi*np.arange(k)/k+rng.uniform(-.01,.01);target=.008*(rng.normal(size=J)+1j*rng.normal(size=J));hs=[(np.arange(n)-(n-1)/2)/(n*N**3) for n in nn]
 j=np.arange(1,J+1);W=np.stack([np.exp(1j*j[:,None]*(cc[a]+hs[a])).sum(axis=1)/N for a in range(k)],axis=1)
 def fn(d):
  z=(W*np.exp(1j*j[:,None]*d)).sum(axis=1)-target;return np.r_[nn@d/N,z.real,z.imag]
 sol=root(fn,np.zeros(k),tol=1e-11);assert sol.success and max(abs(fn(sol.x)))<2e-13
 x=np.concatenate([cc[a]+sol.x[a]+hs[a] for a in range(k)]);assert abs(np.exp(1j*x).prod()-np.exp(1j*(nn@cc)))<2e-12 and min(np.diff(np.sort(x% (2*np.pi))))>0
 v=abs(np.mean(np.exp(1j*k*x)));assert v>.75;ether.append(v);cases+=1
# Exact integration of a modulated fixed-frequency window as a continuous average over the shared root.
checks=0
for N in [11,17,31]:
 for L in [.79,1,3.8,7.63]:
  x=np.sort(rng.uniform(0,N,size=N));ev=np.unique(np.r_[0,(x-L)%N,x,N]);D=np.diff(ev);mid=(ev[1:]+ev[:-1])/2
  for j in [1,2,5,N,2*N+1]:
   a=2*np.pi*j/N;z=(x[None,:]-mid[:,None])%N;term=(np.exp(1j*(a*z))* (z<L)).sum(axis=1)/L*np.exp(1j*a*mid)
   assert abs(D@term/N-np.exp(1j*a*x).mean())<4e-14;checks+=1
print(json.dumps({'literal_U41':{'decimal_precision':mp.mp.dps,'coupling':'1e-80','max_native_minus_bare_normalized_trace':mp.nstr(max(abs(a-b) for a,b in zip(native,bare)),15),'uniform_true_heat_target_taylor_error':mp.nstr(rem,7),'normalized_targets_real_imag_15_digits':[[mp.nstr(z.real,15),mp.nstr(z.imag,15)] for z in native],'fitted_simple_arrays':rows},'nondivisible_dimension_DFT_Gram_examples':cases,'min_synthetic_carrier':float('%.12g'%min(ether)),'full_cut_join_heat_fixtures':hu,'continuous_uniform_origin_demodulations':checks},sort_keys=True,indent=2))
