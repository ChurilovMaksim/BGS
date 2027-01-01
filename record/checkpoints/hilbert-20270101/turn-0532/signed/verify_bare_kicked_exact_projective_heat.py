#!/usr/bin/env python3
"""Bare trace checked from original modular kernel and from genuine two-coordinate kernels.
Finite Fourier and Hardy tests distinguish raw/unknown-angle models; not a finite proof of the asymptotic."""
if not __debug__: raise RuntimeError("no optimization")
import numpy as np, math, json, cmath
from scipy.special import gamma
from functools import lru_cache
from fractions import Fraction
def req(b,why):
 if not b: raise ArithmeticError(why)
aa=1+math.sqrt(2);la=aa*aa;q=1/la
@lru_cache(None)
def pell(n):
 if n==0:return 1,0
 a,b=pell(n-1);return a+2*b,a+b
def scalar(j):
 return pell(j)[0] if j%2 else pell(j)[1]
def factor(j):
 # even j=2r, pell(j) returns (c_r,d_r) because (1+sqrt2)^j=lambda^r.
 a,b=pell(j)
 if j%2:return a,[[a,2*b],[b,a]],-1
 return b,[[2*b,2*a],[a,2*b]],-2
def bareM(n):
 j=np.arange(n);i=pow(8,-1,n);h=(-i*(3*j[:,None]**2-2*j[:,None]*j[None,:]+3*j[None,:]**2))%n
 return np.exp(2j*np.pi*h/n)/math.sqrt(n)
Ncase=NK=NS=0;worst=0;literal=[]
for n in range(3,62,2):
 M=bareM(n);X=np.eye(n,dtype=complex);S=[[1,0],[0,1]];vv=np.indices((n,n)).reshape(2,-1)
 for j in range(1,38):
  X=X@M;S=np.array(S,dtype=int)@np.array([[3,4],[2,3]],int)%n
  g,B,ds=factor(j);ker=np.sum(np.all(((S-np.eye(2,dtype=int))@vv)%n==0,axis=0))
  req(g>0 and B[0][0]*B[1][1]-B[0][1]*B[1][0]==ds and np.all((np.array(B,dtype=object)*2*g)%n==(S-np.eye(2,dtype=int))%n),'exact Pell factor on real Weyl label action')
  req(ker==math.gcd(n,g)**2,'two-coordinate complete native modular kernel')
  er=abs(abs(np.trace(X))**2-ker);worst=max(worst,er)
  req(er<3e-10*max(1,ker),'unmarked original modular quadratic matrix trace')
  NS+=1;NK+=n*n;Ncase+=1
 if n in (7,41):
  k=3 if n==7 else 5
  def r(x):return (1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
  z=np.arange(n)/n;A=np.diag(np.cos(14*np.pi*z)+r(z)/10+r(z)*np.sin(2*np.pi*z)/100-.1).astype(complex);ii=np.arange(n);h=(n+1)//2
  A[ii,(ii+1)%n]=r(((ii+h)%n)/n)*(-3-4j)/1000;A[(ii+1)%n,ii]=np.conj(A[ii,(ii+1)%n])
  H=0*X;V=np.eye(n,dtype=complex)
  for l in range(k):
   H+=V@A@V.conj().T;V=V@M
  curv=(np.trace(H@H)/n-(np.trace(H)/n)**2).real;req((abs(curv)<1e-12 if n==7 else curv>.01) and np.linalg.norm(V-np.trace(V)/n*np.eye(n))<1e-12,'true revival; the first nontrivial dimension N=7 is an exactly scalar aliased kick')
  literal.append(dict(n=n,k=k,adjointed_kick_variance=curv,unitarity_first_order_trace_difference_bound=k*n*n*1e-80*np.linalg.norm(A,2)))
# Exact arithmetic constructions + finite Hardy power-series majorization at equality
C0=float(gamma(.5)/gamma(.75)**2)
def hidden2(B,Jgrid=16384):
    spec=np.zeros(Jgrid);spec[1:1+len(B)]=B; f=2*np.real(np.fft.fft(spec));return float(np.mean(np.exp(f)))
def coeff_pow(B,nmax):
 c=np.zeros(nmax+1);c[0]=1;S=len(B);u=B*np.arange(1,S+1)
 for n in range(1,nmax+1):
  k=min(n,S);c[n]=np.dot(u[:k],c[n-k:n][::-1])/n
 return c
m=1;rows=[];wn=0;lim=0
for k in range(1,34,2):
 h=pell(k)[0];m=math.lcm(m,h);J=100;js=np.arange(1,J+1);qs=np.exp(-math.log(la)*js)
 pm=np.array([float(math.gcd(m,scalar(int(j)))) for j in js])
 B=qs*pm**2/(js*(1-qs));Bc=B/(1+qs);mean=np.sum(qs*pm**2/js)
 req(all(math.gcd(m,pell(j)[0])==pell(j)[0] for j in range(1,k+1,2)),'simultaneous odd Pell recurrence')
 low=sum((1-q**j)**2/(4*j) for j in range(1,k+1,2));req(mean+1e-13>=low and np.max(B*js)<=.25+3e-14,'oriented lower harmonic vs true prefactor at every harmonic')
 nmax=1500;major=np.ones(nmax+1)
 for r in range(1,nmax+1):major[r]=major[r-1]*(r-1+.25)/r
 for bb in (B,Bc):
  p=coeff_pow(bb,nmax);h2=np.dot(p,p);integ=hidden2(bb)
  req(max(p-major)<5e-14 and abs(h2-integ)<3e-11 and integ<C0+4e-14,'one-angle Hardy positive coefficient domination and Parseval')
  wn+=1
 rows.append([k,len(str(m)),float(mean),float(hidden2(B))]);lim=max(lim,hidden2(B))
# Nontrivial root mixture with noncentral alternative and one-circle Jensen lower, after arbitrary independent coordinate rephasings of input.
R=np.random.default_rng(413128);nangle=1024;ii=np.arange(1,13);E=np.exp(2j*np.pi*ii[:,None]*np.arange(nangle)/nangle)
ver=0
for j in range(50):
 z=(R.normal(size=len(ii))+1j*R.normal(size=len(ii)))/np.sqrt(2);mu=(R.normal(size=len(ii))+1j*R.normal(size=len(ii)))*np.exp(-.4*ii)
 val=np.mean(np.exp(2*np.real((np.conj(mu)*z)@E)-np.dot(abs(mu),abs(mu))))
 req(val>=math.exp(-np.dot(abs(mu),abs(mu)))*(1-2e-14),'correct lower native mixture relative regular clock')
 rr=int(R.integers(10,nangle));vc=np.mean(np.exp(2*np.real((np.conj(mu)*z*np.exp(2j*np.pi*ii*rr/nangle))@E)-np.dot(abs(mu),abs(mu))))
 req(abs(val-vc)<5e-12*max(1,val),'single circle, not each frequency independently');ver+=1
print(json.dumps(dict(status='PASS; finite scope only',original_bare_unitary_traces=Ncase,modular_labels_tested=NK,smith_factorizations=NS,max_absolute_matrix_error=worst,literal_kick_first_revival_checks=literal,critical_Hardy_factor_limit=C0,critical_positive_series_and_arc_integrals=wn,simultaneous_LCM_dimensions=len(rows),max_clock_relative_second_norm_on_grid=lim,first_and_last_LCM_control=[rows[0],rows[-1]],single_angle_Jensen_and_rotation_checks=ver),indent=2))
