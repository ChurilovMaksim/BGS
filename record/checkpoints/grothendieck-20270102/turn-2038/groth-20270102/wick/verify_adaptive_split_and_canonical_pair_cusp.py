import numpy as np
import json
from itertools import product
rng=np.random.default_rng(20270102)
cnt=0;worst=0.
def check(a,b,tol=2e-8):
 global cnt,worst
 e=float(np.max(np.abs(a-b)));cnt+=1;worst=max(worst,e)
 if e>tol:raise RuntimeError((a,b,e))
def w(t):return 16*np.maximum(1-4*np.abs(np.asarray(t)-1.5),0)**2
def R(t):return w(t)+128*np.abs(np.asarray(t)-1.5)
for N in (3,5,7,11,17):
 for j,k in product(range(-N,4*N+1),range(0,N+1)):
  t=j/N;h=k/N;B=(R(t-h)+R(t+h))/2-R(t)
  check(w(t)-(w(t-h)+w(t+h))/2,128/N*max(k-abs(j-1.5*N),0)-B)
  if B< -1e-10 or B>256*h*h+1e-10:raise RuntimeError((j,k,B))
 th=rng.uniform(-np.pi,np.pi,N);lam=np.exp(1j*th)
 def p(k):return np.sum(lam**k)
 d=th[:,None]-th[None,:]
 for M in (N+1,2*N+1):
  weights=rng.normal(size=M+1);weights[0]=0;weights[-1]=0
  fks=np.arange(-4,5);fc=rng.normal(size=len(fks));f=sum(c*np.exp(1j*k*d) for c,k in zip(fc,fks));S=sum(weights[m]*lam[:,None]**m*lam[None,:]**(M-m) for m in range(1,M))
  actual=np.sum(f*S);expected=sum(c*sum(weights[m]*p(m+k)*p(M-m-k) for m in range(1,M)) for c,k in zip(fc,fks));check(actual,expected)
 ks=np.arange(-8,9);a=np.exp(-.3*ks**2);a/=a.sum();f=sum(c*np.exp(1j*k*d) for c,k in zip(a,ks));V=sum(w(M/N)*abs(p(M))**2 for M in range(3*N))/N**2
 Vf=sum(w(M/N)*np.sum(f*np.exp(1j*M*d)) for M in range(3*N))/N**2
 C=128/N**3*sum(abs(p(j))**2*sum(c*max(abs(k)-abs(j-1.5*N),0) for c,k in zip(a,ks)) for j in range(-N-10,3*N+10))
 E=sum(abs(p(j))**2*sum(c*((R((j-k)/N)+R((j+k)/N))/2-R(j/N)) for c,k in zip(a,ks)) for j in range(-N-10,3*N+10))/N**2
 check(V-Vf,C-E)
 # Exactly zero first three moments for a finite high-difference filter (not a flat top).
 fks=np.arange(-2,3);fc=np.array([1,-4,6,-4,1]);f=sum(c*np.exp(1j*k*d) for c,k in zip(fc,fks));Vf=sum(w(M/N)*np.sum(f*np.exp(1j*M*d)) for M in range(3*N))/N**2
 def Q(r,x):return sum(c*max(x-k,0)**r for c,k in zip(fc,fks))
 S=256/N**4*sum(abs(p(j))**2*(Q(2,j-1.25*N)-Q(2,j-1.75*N)) for j in range(-5,3*N+5))-256/N**3*sum(abs(p(j))**2*Q(1,j-1.5*N) for j in range(-5,3*N+5));check(Vf,S)
print(json.dumps({'checks':cnt,'result':'PASS','worst_absolute_error':worst},sort_keys=True))
