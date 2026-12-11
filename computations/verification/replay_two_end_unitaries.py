#!/usr/bin/env python3
"""Two independent physical finite character constructions and one/two-ended numerical test."""
import mpmath as mp, numpy as np
import scipy.linalg as sla
from functools import lru_cache
import json
from replay_two_end_exact import u,ct,ck
E=lambda x:mp.expjpi(2*x)

def prep(n,t):
 tau=mp.mpf(t);M=mp.matrix([[E(mp.mpf((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n) for y in range(n)] for x in range(n)]);rr=lambda x:(1-mp.cospi(14*x))*(1+mp.cospi(2*x));D=lambda a:mp.diag([E(mp.mpf(a)*x/n) for x in range(n)]);C=lambda a:mp.diag([E(mp.mpf(a)*ct(x-y,n)/n) for x,y in [(x,y) for x in range(n) for y in range(n)]]);
 @lru_cache(None)
 def V(q,p):
  if tau==0:return M
  q,p=mp.mpf(q),mp.mpf(p);A=mp.zeros(n)
  for x in range(n):
   y=(x+q)/n;A[x,x]=mp.cospi(14*y)+rr(y)*(mp.mpf('.1')+mp.sinpi(2*y)/100)-mp.mpf('.1');v=mp.mpc(-3,-4)/1000*rr(y+mp.mpf('.5')+mp.mpf(1)/(2*n))*E(p/n);A[x,(x+1)%n]+=v;A[(x+1)%n,x]+=v.conjugate()
  return mp.expm(mp.j*n*tau*A)*M
 def ad(A):return mp.matrix([[A[i//n,j//n]*A[i%n,j%n].conjugate() for j in range(n*n)] for i in range(n*n)])
 return V,D,C,ad

def duo(n,l,a,b,V,D,C,ad):
 s=u(l);z=[mp.mpf(0)]+[mp.mpf(a*s[l-j]+b*s[j])/s[l] for j in range(1,l)]+[mp.mpf(0)];T=mp.eye(n)
 for j in range(1,l+1):
  Q=V(-4*z[j],3*z[j]-z[j-1]);h=(a if j==1 else 0)+(b if j==l-1 else 0)
  if h:Q=D(h)*Q
  T=Q*T
 return C(-z[-2])*ad(T)*C(-z[1])

def ends(n,a,b,V,D,C,ad,r=36):
 w=3-2*mp.sqrt(2);U=V(0,0);inm=mp.eye(n);out=mp.eye(n)
 for j in range(1,r+1):
  d=(-4*a*w**j,a*(3*w**j-(w**(j-1) if j>=2 else 0)));Q=V(*d);inm=((D(a)*Q) if j==1 else Q)*inm
 for h in range(r):
  d=(0,-b*w) if h==0 else (-4*b*w**h,b*(3-w)*w**h);Q=V(*d);out=out*((D(b)*Q) if h==1 else Q)
 return ad((U.H**r)*inm)*C(-a*w),C(-b*w)*ad(out*(U.H**r))

def maxn(A):return max(abs(z) for z in A)
def fmt(v):return mp.nstr(v,10)
def check(n,t):
 V,D,C,ad=prep(n,t);U=V(0,0);d=n*n;mx=mp.mpf(0);count=0
 for l in (2,3,5,7):
  v=u(l)[l-1]
  for a,b in [(1,2),(-2,1),(3,-1),(0,1)]:
   q=duo(n,l,a,b,V,D,C,ad);p=duo(n,l,a+b*v,0,V,D,C,ad);mx=max(mx,maxn(q-p));count+=1
 ck(mx<mp.mpf('1e-75'),'equivalence of concentrated vs two distinct integer physical source insertions, centered Schur endpoints')
 A,O=ends(n,1,-1,V,D,C,ad);w=3-2*mp.sqrt(2);f=[]
 for l in (5,10,20,40):
  W=ad(U**l);q=duo(n,l,1,-1,V,D,C,ad);err=maxn(q-O*W*A);ck(err<200*w**(mp.mpf(l)/2),'true finite two-sided tail factorization against independent stationary end products');f.append(dict(length=l,literal_character_factorization_error=fmt(err)))
 V1,V2=ends(n,1,1,V,D,C,ad);S=ad(U**15);to_np=lambda H:np.array(H.tolist(),complex);D1,P=sla.schur(to_np(V1),output='complex');D2,Q=sla.schur(to_np(V2),output='complex');N=to_np(S);p=np.abs(Q.conj().T@N@P)**2/d;err=max(np.max(np.abs(p.sum(0)-1/d)),np.max(np.abs(p.sum(1)-1/d)));cpl=0
 for a,b in [(1,1),(-1,3),(2,0),(0,-2),(3,-2)]:
  ts=np.diag(D1)**a;us=np.diag(D2)**b;numer=(p*(us[:,None]*ts[None,:])).sum();target=np.trace(N.conj().T@np.linalg.matrix_power(to_np(V2),b)@N@np.linalg.matrix_power(to_np(V1),a))/d;cpl=max(cpl,abs(numer-target))
 ck(max(err,cpl)<1e-11,'native positive endpoint spectral overlap vs true stationary-meter word (unitary Schur bases)');return dict(N=n,tau=t,source_pairs=count,insertion_moved_max_error=fmt(mx),two_end_factorization=f,exact_formula_coupling_numeric_marginal_error=float(err),coupling_vs_character_error=float(cpl))
if __name__=='__main__':
 mp.mp.dps=95;print(json.dumps(dict(scope='true centered native finite unitary characters and positive spectral-projector transport; stress case separates boundary gauges; Schur overlap part in binary64, all word comparison before it at 95 digits',rows=[check(3,t) for t in ['0','1e-80','.037']]+[check(5,'.037')]),indent=2))
