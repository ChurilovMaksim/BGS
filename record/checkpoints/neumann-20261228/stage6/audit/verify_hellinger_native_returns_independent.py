#!/usr/bin/env python3
"""Independent bare finite returns via two rank-one Clark unitary spectra, never evaluating the author's scalar cotangent sums."""
import numpy as np
from math import pi,asin,sqrt,acos
def need(k,m):
 if not k:raise RuntimeError(m)
def arcs(x,p):
 v=np.sqrt(p);U=np.diag(np.exp(2j*pi*x));I=np.eye(len(p));A=[]
 for z in [1j,-1j]:
  Q=(I+(z-1)*np.outer(v,v))@U;w=np.sort(np.angle(np.linalg.eigvals(Q))%(2*pi))/(2*pi);A.append(w)
 return A
def cuts(x,p):
 a,b=arcs(x,p);u=np.sort(np.r_[0.,a,b,1.]);h=(u[1:]+u[:-1])/2;c=np.abs((1/np.tan(pi*(h[:,None]-x[None,:])))@p)<1
 return u,c
def main():
 probs=[];rng=np.random.default_rng(38)
 for n in [1,2]:
  T=5*41**(n-1);j=np.arange(T);w=np.zeros(T);w[0]+=41.**(-n)
  for a in range(n):w[j%41**a==0]+=(40/41**(a+1))/(T//41**a)
  need(abs(w.sum()-1)<1e-14 and np.allclose(np.rint(w*41**n),w*41**n),'true multiplicity')
  a,b=arcs(j/T,w);need(np.min(T*a-j)>0 and np.max(T*b-j)<1 and np.min(b-a)>0,'Clark-spectral interlacing')
  u=T*a-j;v=T*b-j;s=41**4%T;ans=np.maximum(np.minimum(v,np.roll(v,-s))-np.maximum(u,np.roll(u,-s)),0).mean();probs.append(ans)
  need(abs(ans-[.48733749,.49933402][n-1])<7.5e-8,'independent pair probability')
 for n,lower in [(3,.4965),(4,.49945)]:
  need(.5-(2*sqrt(2)/pi)*asin(41**(-n/2))-1.151*41**(2*n)*1e-80/pi>lower,'n3/4 check')
 for _ in range(50):
  k=int(rng.integers(2,10));x=np.sort(rng.random(k));p=rng.dirichlet(np.ones(k));q=rng.dirichlet(np.ones(k));u,cut=cuts(x,p);v,c=cuts(x,q);z=np.unique(np.r_[u,v]);mid=(z[:-1]+z[1:])/2
  disagree=np.sum(np.diff(z)*(cut[np.searchsorted(u,mid)-1]!=c[np.searchsorted(v,mid)-1]))
  need(disagree<=2*sqrt(2)/pi*acos(np.sqrt(p*q).sum())+2e-12,'spherical upper bound')
 for e in [1e-4,1e-6,1e-8]:
  s=sqrt(e/(2-e));need(.97<2*np.arctan(s)/sqrt(2*e)<1.02,'square-root contact splitting')
 print('PASS spectral (not cotangent or dyadic) returns',*[f'{x:.12f}' for x in probs],'; 50 independent finite mask comparisons, 3 contamination controls, n=3,4 strict lower bounds.')
if __name__=='__main__':main()
