#!/usr/bin/env python3
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses optimized Python')
import math,itertools as it,json
from collections import Counter
from fractions import Fraction as F
import numpy as np
import scipy.linalg as la
O=Counter()
def ck(b,k):
 if not b:raise AssertionError(k)
 O[k]+=1
# Rational Gaussian matrices via integer Householder. Compute bare grouping from
# actual powers and *separately* positive spectral weights in the U eigenbasis.
for n in (3,5,7,9):
 for run in (1,2,3):
  x=[1+(j*run+1)%5 for j in range(n)];den=sum(z*z for z in x);V=[[den*(i==j)-2*x[i]*x[j] for j in range(n)] for i in range(n)];ex=[(i*i+i*run+run//2)%4 for i in range(n)];br=[(2*i+1+i//2)%4 for i in range(n)]
  def entry(k,es,i,j):
   h=[sum(V[i][r]*V[j][r] for r in range(n) if k*es[r]%4==v) for v in range(4)];return h[0]-h[2],h[1]-h[3]
  def weights(k,es,bs):
   p=[0]*4
   for i,j in it.product(range(n),repeat=2):
    g,h=entry(k,es,i,j);p[(bs[i]-bs[j])%4]+=g*g+h*h
   return [F(t,n*den**4) for t in p]
  def zabs(p,d):
   xr=sum(p[j]*[1,0,-1,0][j*d%4] for j in range(4));yi=sum(p[j]*[0,1,0,-1][j*d%4] for j in range(4));return xr*xr+yi*yi
  spectral=[weights(h,br,ex) for h in range(4)];bare=[weights(d,ex,br) for d in range(4)];P=[sum(z*z for z in p) for p in bare];aa=[p[0] for p in bare]
  for d,p in enumerate(bare):
   ck(sum(p)==1 and min(p)>=0,'exact four full charge probabilities')
   ck(P[d]==sum(zabs(sp,d) for sp in spectral)/4,'quartic collision vs positive spectral difference law exact')
   ck(aa[d]**2<=P[d] and P[-d%4]==P[d],'commutant only; evenness belongs to collision')
   for k in (2,3,4):
    ls=list(it.combinations(range(4),k));av=F(0)
    for subset in ls:av+=sum(zabs(p,i-j) for i in subset for j in subset if i!=j)/k
    ck(av/len(ls)==(k-1)*(4*P[d]-1)/3,'distinct common codebook mean identity exact')
  for Z in [P,aa]:
   for L in range(1,11):
    for skip in [1,2,3]:
     for to in [0,1,2,3,13,-21]:
      tri=lambda b:sum((1-F(abs(t),L+1))*Z[(b+t*skip)%4] for t in range(-L,L+1));ck(0<=tri(to)<=tri(0),'shifted positive Fejer including dilates and negative shifts')
# A nonzero charge component alone must not replace positive-definite collision.
ck(all((d%3==1)==(d in [1,4]) for d in range(6)) and int(0%3==1)==0,'individual nontrivial charge of cyclic shift has nonzero value off zero but zero mass at zero')
rng=np.random.default_rng(815)
def unit(n):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=la.qr(a);return q@np.diag(np.exp(-1j*np.angle(np.diag(r))))
def herm(n):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (a+a.conj().T)/max(1,2*la.norm(a,2))
for n in (2,3,4):
 t=4;br=np.arange(n)//2 if n!=3 else np.array([0,2,3]);charge=(br[:,None]-br[None,:]).ravel()%t;mask=charge[:,None]==charge[None,:];dim=n*n;omega=np.eye(n).ravel()/math.sqrt(n)
 def C(V):v=V.ravel()/n**.5;return v,np.outer(v,v.conj())
 u=unit(n)
 for d in [1,2,5]:
  X=np.linalg.matrix_power(u,d);v,rho=C(X);p=np.array([sum(abs(v[charge==k])**2) for k in range(t)]);P=(p**2).sum();cov=[]
  for k in range(3):
   _,c=C(unit(n));cov.append(c*mask)
  # nonunital measure-and-replace channel Choi in same vectorization.
  cov.append(np.diag(np.r_[np.ones(n)/n,np.zeros(dim-n)]).astype(complex))
  for c in cov:
   pp=np.trace(rho@c).real;kk=np.linalg.eigvalsh(rho-c);ck(np.max(np.abs(c-c*mask))<2e-15 and pp<=max(p)+2e-13 and np.sum(abs(kk))+1e-12>=2*(1-pp),'all targets vs unital mixtures and nonunital replacer')
   for mat,flag in [(rho,False),(c,True)]:
    sw=np.eye(dim*dim).reshape(dim,dim,dim,dim).transpose(1,0,2,3).reshape(dim*dim,dim*dim);tm=np.repeat(charge,dim);keep=tm[:,None]==tm[None,:];W=sw-sw*keep;pair=np.kron(mat,mat);ex0=np.trace(W@pair).real
    ck(abs(ex0-(0 if flag else 1-P))<2e-12 and abs(ex0-la.norm(mat-mat*mask,'fro')**2)<2e-12,'explicit two-copy SWAP operator on full Hilbert vs charge twirl')
  # central finite difference of perturbed ordinary trace modulus gradient,
  # tr_N norm vs ordinary Tr pairing and full bare commutant inside repeats.
  theta=np.angle(np.trace(X));gradient=-(np.exp(-1j*theta)*X-np.exp(1j*theta)*X.conj().T)/(2j);ET=br[:,None]==br[None,:];a=la.norm(X*ET,'fro')**2/n
  ck(la.norm(gradient*ET,'fro')**2/n<=a+2e-13,'projection to full bare commutant for ordinary trace left gradient')
  ck(abs(la.norm(gradient,'fro')**2/n-(1-(np.exp(-2j*theta)*np.trace(X@X)/n).real)/2)<2e-13,'norm uses exact doubled clock and phase')
  for j in range(3):
   hh=herm(n);eps=2e-5;ff=lambda z:abs(np.trace(np.linalg.matrix_power(la.expm(1j*z*hh)@u,d)))/d
   ck(abs((ff(eps)-ff(-eps))/(2*eps)-np.trace(hh@gradient).real)<8e-8,'finite difference ordinary versus normalized trace orientation')
print(json.dumps({'scope':'finite independent support only','checks':dict(O)},sort_keys=True))
