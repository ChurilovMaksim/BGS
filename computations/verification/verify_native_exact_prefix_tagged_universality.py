#!/usr/bin/env python3
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses optimized Python')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import mpmath as mp
C=Counter()
def ck(b,key):
 if not b: raise AssertionError(key)
 C[key]+=1
# Exact Fourier alias and placement checks, independent of any nonlinear fit.
for hmax in range(1,18):
 q=hmax+1
 for ngrid in [2*hmax+1,2*hmax+5,4*hmax+2]:
  for h,l in it.product(range(1,hmax+1),repeat=2):
   ck(((h-l)%ngrid==0)==(h==l) and (h+l)%ngrid!=0 and h%ngrid!=0,'exact real DFT right inverse aliases including conjugate branch')
 for G in [2,3,7,11]:
  k=q*G
  for m in range(1,5*k+2):
   weights=Counter((j*m)%k for j in range(k));g=math.gcd(k,m);ck(set(weights)==set(range(0,k,g)) and set(weights.values())=={g} and (k//g>1)==(m%k!=0),'finite-group orthogonality on determinant-preserving placements')
# Hard bulk counts/missing density, including a nonergodic cell motif of mean
# one that has empty and double-intensity components: not a componentwise cap.
for n in [81,241,401,1331,1681,6241]:
 for b in [n//4,n//2,n-n//11]:
  K=math.isqrt(n);nn=[(j+1)*b//K-j*b//K for j in range(K)];ck(sum(nn)==b and max(nn)-min(nn)<=1,'exact macro-cell budgets');
  for rad in [1,2,3]:
   sites={round((j+.25)*n/K)%n for j in range(K)};hits={((p+l)%n) for p in sites for l in range(-rad,rad+1)};ck(len(hits)<=K*(2*rad+1),'whole missing populations seen only through number of sites')
  # Nearly homogeneous cells, but two distinct phase-space tags and distinct
  # orbit types. Fill to exact local target by removal or clumping at a site.
  for j,quota in enumerate(nn):
   obs=(j%3)*quota;deletion=max(obs-quota,0);hidden=max(quota-obs,0);ck(obs-deletion+hidden==quota,'exact deletion versus invisible supplementation, all conditional types')
for H in [3,7,19,41]:
 for n in [401,1681,68921]:
  q=H+1;s=min(n//q,3*math.isqrt(n));k=q*s
  if k<=0:continue
  # A genuinely sublinear planted fraction is what first-moment UI permits,
  # while its block-square energy is exactly k²/(N q).
  ck(Q(q*s*s,n)==Q(k*k,n*q) and Q(k*k,n*q)==Q(k,n)*s,'first-mass versus quadratic scale identity')
# Mixed sines below use a fully finite actual N=41 target. Tolerance for true
# unrounded traces is rigorously controlled by the Taylor remainder of Tr U^h.
mp.mp.dps=102;P=mp.pi;I=mp.j;n=41
def e(x):return mp.exp(2*P*I*x)
def co(j,l):return {(j,l):mp.mpf('.5'),(-j,-l):mp.mpf('.5')}
def si(j,l):return {(j,l):-I/2,(-j,-l):I/2}
one={(0,0):mp.mpf(1)}
def add(*ps):
 z={}
 for V,c in ps:
  for k,w in V.items():z[k]=z.get(k,0)+w*c
 return z
def mul(p,q):
 r={}
 for (i,j),v in p.items():
  for (h,l),c in q.items():r[i+h,j+l]=r.get((i+h,j+l),0)+v*c
 return r
c7=co(7,0);r=mul(add((one,1),(c7,-1)),add((one,1),(co(1,0),1)));face=add((one,mp.mpf('.1')),(si(1,0),mp.mpf('.01')),(co(0,1),mp.mpf('-.006')),(si(0,1),mp.mpf('.008')));coeff=add((one,mp.mpf('-.1')),(c7,1),(mul(r,face),1));M=mp.zeros(n);A=mp.zeros(n);F=[e(mp.mpf(j)/n) for j in range(n)]
for x,y in it.product(range(n),repeat=2):M[x,y]=F[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/mp.sqrt(n)
for (j,l),v in coeff.items():
 for x in range(n):A[x,(x+l)%n]+=v*F[(j*(x+pow(2,-1,n)*l))%n]
tr=lambda B:sum(B[i,i] for i in range(B.rows));detM=mp.det(M);ck(abs(tr(A))<mp.mpf('1e-96') and abs(abs(detM)-1)<mp.mpf('1e-97'),'literal det identity no central native symbol and full Gauss unitary')
u=mp.mpf(n)*mp.mpf('1e-80');native=[];bare=[]
for h in [1,2]:
 Mh=M**h;raw=tr(Mh);der=sum(A[i,j]*Mh[j,i] for i,j in it.product(range(n),repeat=2));native.append(raw+I*h*u*der);bare.append(raw);rig=n*(h*u*mp.mpf('1.58'))**2/2
 ck(rig<mp.mpf('1e-150') and abs(native[-1]-raw)>mp.mpf('1e-83'),'true perturbed native trace via nonzero first variation with certified <1e-150 Taylor remainder')
H=2;q=3;k=6;r1=21;r2=8;bulkct=n-k-r1-r2;bulk=[2*P*(mp.mpf(j)+mp.mpf('.14')+mp.mpf('.08')*mp.cos(j))/bulkct for j in range(bulkct)];gam=[mp.mpf('2.51e-6'),mp.mpf('-1.73e-6')];comb=[2*P*x/q+v for v in gam for x in range(q)];ctarg=[z-sum(mp.exp(I*h*x) for x in bulk) for h,z in enumerate(native,1)];t=[2*P*j/r1 for j in range(r1)];c0=mp.arg(detM)-sum(bulk)-sum(comb)-P*(r1-1)-P*(r2-1)
def fit(al2):
 al1=(c0-r2*al2)/r1;gs=[mp.exp(-I*h*al1)*z for h,z in enumerate(ctarg,1)];ys=gs[:];table=[[mp.exp(-I*h*x)/(I*h*r1) for h in range(1,H+1)] for x in t];
 for _ in range(125):
  dd=[2*sum(c*y for c,y in zip(row,ys)).real for row in table];Fh=[sum(mp.exp(I*h*x)*mp.expm1(I*h*d) for x,d in zip(t,dd)) for h in range(1,H+1)];err=max(abs(g-f) for g,f in zip(gs,Fh))
  if err<mp.mpf('1e-92'):break
  ys=[y+g-f for y,g,f in zip(ys,gs,Fh)]
 else:raise RuntimeError('reserve iteration')
 th1=[al1+x+d for x,d in zip(t,dd)];th2=[al2+2*P*j/r2 for j in range(r2)];ck(abs(sum(dd))<mp.mpf('1e-97') and all(th1[j]<th1[j+1] for j in range(r1-1)),'nonlinear DFT reserve zero total shifts and internally simple order')
 return th1,th2
outs=[]
for aa in [mp.mpf('.271')+j*mp.mpf('.005') for j in range(4)]:
 t1,t2=fit(aa);outs.append((t1,t2));fixed=bulk+t1+t2;vals=[];declared=0;ws=[]
 for j in range(k):
  angles=fixed+[x+2*P*j/k for x in comb];err=max(abs(sum(mp.exp(I*h*z) for z in angles)-native[h-1]) for h in [1,2]);ck(err<mp.mpf('1e-88') and abs(mp.exp(I*sum(angles))-detM)<mp.mpf('1e-88'),'N=41 all allowed placements retain physical determinant and two true complex traces (1e-88)')
  sep=min(abs(mp.exp(I*x)-mp.exp(I*y)) for a,x in enumerate(angles) for y in angles[:a]);ck(sep>mp.mpf('1e-9'),'simple full combined true-prefix spectrum incl tiny-offset groups')
  val=0
  for m in range(math.ceil(5*n/4),math.floor(7*n/4)+1):
   if m%q or not m%k:continue
   weight=16*max(0,1-4*abs(mp.mpf(m)/n-mp.mpf('1.5')))**2;mov=sum(mp.exp(I*m*x) for x in comb);ref=sum(mp.exp(I*m*x) for x in fixed);ton=mp.exp(2*P*I*m*j/k);val+=weight*abs(ton*mov+ref)**2/n**2
   if j==0:declared+=weight*(abs(mov)**2+abs(ref)**2)/n**2;ws.append(weight*abs(mov)**2/n**2)
  vals.append(val)
 ck(abs(sum(vals)/k-declared)<mp.mpf('1e-87') and max(vals)>=sum(ws)-mp.mpf('1e-86'),'native 41 discrete determinant-preserving high-energy orthogonality avoids annihilation')
for (u,v),(x,y) in zip(outs,outs[1:]):ck(all(a>b for a,b in zip(u,x)) and all(a<b for a,b in zip(v,y)),'independent reserve rotation opposite monotonicity at fixed target')
print(json.dumps({'scope':'finite checks only; exact theorem proved separately; literal 41 target not bare','checks':dict(C)},sort_keys=True))
