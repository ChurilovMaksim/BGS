#!/usr/bin/env python3
"""Finite diagnostics; no extrapolation of asymptotic native field bounds."""
import sys
if not __debug__ or sys.flags.optimize: raise SystemExit('refuses optimized Python')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import mpmath as mp
checks=Counter()
def ck(b,k):
 if not b: raise AssertionError(k)
 checks[k]+=1
# Exact all-interval two-nodes-per-level property, including padded empty leaves.
for K in [2,3,4,5,7,8,11,15,16,19,32]:
 n=2*K;H=(n-1).bit_length();nn=1<<H
 for l in range(n+1):
  for r in range(l,n+1):
   a,b=l+nn,r+nn; nodes=[]
   while a<b:
    if a%2: nodes.append(a);a+=1
    if b%2: b-=1;nodes.append(b)
    a//=2;b//=2
   vals=[];lev=Counter()
   for node in nodes:
    dep=node.bit_length()-1;unit=1<<(H-dep);idx=node-(1<<dep);lev[dep]+=1
    vals.extend(range(idx*unit,(idx+1)*unit))
   ck(sorted(vals)==list(range(l,r)) and max(lev.values(),default=0)<=2,'exact tree partition and two-node count')
# Fejer/Jackson integrals from their Fourier coefficients (not quadrature).
def trig(c,x): return (np.exp(2j*np.pi*np.outer(x,c[0]))@c[1]).real
for m in [3,5,8,13,16,19]:
 k=np.arange(1-m,m); cf=np.maximum(0,(m-np.abs(k))/m);h=np.convolve(cf,cf);ks=np.arange(-2*m+2,2*m-1);h/=h[2*m-2];q=cf*(1+np.exp(1j*np.pi*k/m))
 xs=np.unique(np.r_[np.arange(0,1,.003),[0,1/(2*m),.071,.241,.875],1-np.arange(1,m+1)/(2*m)])
 z=trig((k,q),xs);d=np.minimum(xs,1-xs)
 for j in range(len(xs)):ck(z[j]>=.02*m/(1+m*d[j])**2-2e-13,'shifted Fejer lower bound includes removable zeros')
 for l,r in [(0,.001),(0,.5),(.071,.241),(.3,.875),(.25,.25+1/m)]:
  x=np.unique(np.r_[xs,l,r]); ci=np.full(len(ks),r-l,dtype=complex); nz=ks!=0;ci[nz]=(np.exp(-2j*np.pi*ks[nz]*l)-np.exp(-2j*np.pi*ks[nz]*r))/(2j*np.pi*ks[nz]);g=trig((ks,h*ci),x)
  env=10/m*(trig((k,q),x-l)+trig((k,q),x-r)); inside=(x>l)&(x<r)
  for end in [(False,True),(True,False),(False,False),(True,True)]:
   ind=inside|(end[0]&(x==l))|(end[1]&(x==r));ck(np.max(np.abs(ind.astype(float)-g)-env)<5e-12,'hard open closed half-open singleton-end bounds')
  ck(abs(ci[~nz][0]-(r-l))<1e-14 and abs(h[2*m-2]-1)<2e-14,'exact Jackson constant mode')
# For all nonzero symplectic characters on composite odd orders check exact
# histogram is uniform on a nontrivial cyclic subgroup, hence total sum zero.
for q in [3,5,7,9,15]:
 points=list(it.product(range(q),repeat=2))
 for x,y in points:
  ds=Counter((x*z-y*t)%q for t,z in points);g=math.gcd(q,math.gcd(x,y))
  ck(set(ds)==set(range(0,q,g)) and set(ds.values())=={q*g} and (g<q or (x,y)==(0,0)),'exact odd/composite symplectic character cancellation')
 if q>9: continue
 n=q*q; ph=np.exp(2j*np.pi*np.arange(n)/n);HH=np.array([[np.exp(2j*np.pi*(x*v-y*u)/q)/q for u,v in points] for x,y in points]);eye=np.eye(n)
 for dl in [.025,.2,.6]:
  W=dl**.5*eye+1j*(1-dl)**.5*HH; probs=np.abs(W)**2;target=dl*eye+(1-dl)/n
  ck(np.linalg.norm(W.conj().T@W-eye)<2e-12 and np.linalg.norm(probs-target)<3e-13,'simple simple unistochastic partial diagonal leakage')
  sp=min(6,(n-1)//2); freq=np.r_[np.arange(-sp,0),np.arange(1,sp+1)]; Z=np.array([probs@(ph**k) for k in freq]).T;ck(np.linalg.norm(Z.conj().T@Z/n-dl**2*np.eye(2*sp))<5e-13,'collective compression equality incl crossing Fourier modes')
# Regular boundary adversarial menu lower bound; no full-matrix diagonalization
# enters these tests. Check all origins at 1/5,1/3,1/2,2/3 inside selected grid gaps.
q=127;n=q*q;Klist=[32,64,128,256,512,1024]; dl=.12
for r in [0,37,103,1583,5773,12801]:
 for v in [.26,1/3,.5,2/3,.74]:
  A=(r+v)/n;F0=-math.pi/math.tan(math.pi*v)
  for K in Klist:
   x=math.ceil(A*K)/K;jmin=math.ceil(n*x-1e-10);jmax=math.ceil(n*(x+.25)-1e-10);jj=np.arange(jmin,jmax);dist=jj/n-A
   main=(math.pi/n)*np.sum(1/np.tan(np.pi*dist));err=((1-dl)*len(jj)/n-.25)*F0;out=dl*main+err
   ck(min(dist)>0 and max(dist)<.5 and main>math.log(K)-2.4 and out>=dl*(math.log(K)-3.4)-3/n,'adaptive logarithmic contrast on regular origins')
# Literal tiny dimensions, nonzero 1e-80 computed to 125 digits. Build Weyl
# coefficients from dictionary convolution, not eigenvectors/fit of U.
def native(n):
 e=lambda t:mp.exp(2*mp.j*mp.pi*t);one={(0,0):mp.mpf(1)}
 def add(*ps):
  z={}
  for v,c in ps:
   for k,w in v.items():z[k]=z.get(k,0)+w*c
  return z
 def mul(a,b):
  z={}
  for (x,y),v in a.items():
   for (u,l),c in b.items():z[x+u,y+l]=z.get((x+u,y+l),0)+v*c
  return z
 def co(k,l):return {(k,l):mp.mpf('.5'),(-k,-l):mp.mpf('.5')}
 def si(k,l):return {(k,l):-mp.j/2,(-k,-l):mp.j/2}
 c7=co(7,0);r=mul(add((one,1),(c7,-1)),add((one,1),(co(1,0),1)));face=add((one,mp.mpf('.1')),(si(1,0),mp.mpf('.01')),(co(0,1),mp.mpf('-.006')),(si(0,1),mp.mpf('.008'))); coeff=add((one,-mp.mpf('.1')),(c7,1),(mul(r,face),1));A=mp.zeros(n);M=mp.zeros(n)
 for (k,l),c in coeff.items():
  for x in range(n):A[x,(x+l)%n]+=c*e(mp.mpf((k*(x+pow(2,-1,n)*l))%n)/n)
 for i,j in it.product(range(n),repeat=2):M[i,j]=e(mp.mpf((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/mp.sqrt(n)
 U=mp.expm(mp.j*n*mp.mpf('1e-80')*A)*M;ck(mp.norm(U-M)>mp.mpf('1e-82') and mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-111'),'literal actual nonzero strength')
 I=mp.eye(n);pp=[I.copy()];c=1
 for L in range(1,200):
  h=pp[-1]*M;c=sum(h[j,j] for j in range(n))/n
  if mp.norm(h-c*I)<mp.mpf('1e-112'):break
  pp.append(h)
 else:raise RuntimeError('no bare finite period')
 phase=mp.arg(c)/(2*mp.pi)
 proj=[sum((e(-(phase+j)*a/L)*p for a,p in enumerate(pp)),mp.zeros(n))/L for j in range(L)]
 return U,M,proj,L

def kron(a,b):return mp.matrix([[a[i//b.rows,j//b.cols]*b[i%b.rows,j%b.cols] for j in range(a.cols*b.cols)] for i in range(a.rows*b.rows)])
def tr(d):return sum(d[i,i] for i in range(d.rows))/d.rows
mp.mp.dps=125
for n in [3,5]:
 U,M,pr,L=native(n);dpr=[]
 for h in range(L):dpr.append(sum((kron(pr[j],pr[(j-h)%L].conjugate()) for j in range(L)),mp.zeros(n*n)))
 for tag,S,B,projs in [('one',U,M,pr),('two',kron(U,U.conjugate()),kron(M,M.conjugate()),dpr)]:
  dim=S.rows;I=mp.eye(dim);ck(mp.norm(sum(projs,mp.zeros(dim))-I)<mp.mpf('1e-108'),'all bare site projectors resolve identity')
  for P in projs:
   ck(mp.norm(P*P-P)+mp.norm(P.H-P)+mp.norm(P*B-B*P)<mp.mpf('1e-105'),'hard native orthogonal spectral projector and commutation')
  for z in [mp.mpf('0.1331'),mp.mpc('.167','.012')]:
   w=mp.exp(2*mp.pi*mp.j*z);res=(S+w*I)*(S-w*I)**-1;F0=mp.j*mp.pi*tr(res);v=[mp.j*mp.pi*tr(P*res) for P in projs];ck(abs(sum(v)-F0)<mp.mpf('1e-103'),'singleton outputs sum exactly to raw unmarked across full register')
   idx=list(range(0,L,2));p=sum((projs[j] for j in idx),mp.zeros(dim));len0=mp.mpf('0.419');lhs=mp.pi*mp.j*tr((p-len0*I)*res);ck(abs(lhs-(sum(v[j] for j in idx)-len0*F0))<mp.mpf('1e-102'),'exact hard-mask vector linearity with diffuse gaps')
print(json.dumps({'scope':'finite algebra and controls only; no empirical BGS or maximal rate','checks':dict(checks)},sort_keys=True))
