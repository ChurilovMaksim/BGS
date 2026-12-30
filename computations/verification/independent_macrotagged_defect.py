#!/usr/bin/env python3
"""Independent continuous tagged-tuple sweep, actual reserve inversion and localized comparison tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses disabled assertions')
import math,cmath,json,itertools
from collections import Counter
import numpy as np
C=Counter();tau=2*math.pi
# Continuous integral of exp(2π i t u/N) over an unwrapped interval with normalized du/N.
def arc(a,b,N,t):
 return (b-a)/N*np.sinc(t*(b-a)/N)*np.exp(1j*tau*t*(a+b)/(2*N))
def swept(groups,N,T):
 B=[np.array([0.,float(N)])];v=[np.zeros((2,len(groups)),int)];start=[]
 for j,g in enumerate(groups):
  g=np.asarray(g)%N;lo=(g-T)%N;hi=(g+T)%N;start.append(sum(lo>=hi));B.extend([lo,hi]);z=np.zeros((len(g),len(groups)),int);z[:,j]=1;v.extend([z,-z])
 p=np.concatenate(B);w=np.vstack(v);idx=np.argsort(p);p=p[idx];w=w[idx];counts=np.cumsum(w,axis=0)+np.array(start)[None,:];return p[:-1],p[1:],counts[:-1]
# Direct tuple integration with a nonconstant complex Fourier tag and roots on both sides of the wrap.
for N,den,idx in ((11,5,[0,3,7,17,17,35,53]),(19,3,[1,7,7,10,19,23,36,55])):
 xs=np.array(idx)/den
 for T in (1.13,1.71):
  lo,hi,b=swept([xs],N,T)
  for k in (2,3,4,5):
   for t in (0,1,-2,4):
    E=np.dot(b[:,0]**k,arc(lo,hi,N,t));rhs=0;anch=0;mass=0
    for y in xs:
     d=(xs-y+N/2)%N-N/2;d=d[abs(d)<=2*T]
     for ds in itertools.product(d,repeat=k-1):
      left=y+max(0,*ds)-T;right=y+min(0,*ds)+T
      if left<right:
       rhs+=arc(left,right,N,t);v=(right-left)/N;anch+=np.exp(1j*tau*t*y/N)*v;mass+=v
    assert abs(rhs-E)<4e-11 and abs(rhs-anch)<=(tau*abs(t)*T/N)*mass+1e-11
    C['exact_continuous_weighted_tagged_tuple_sums']+=1
# The zero-characteristic M_N native trace at h=1,2,3 via quadratic Gauss completion (N=41^n).
def gauss_native(n,h):
 A=np.zeros((h,h),dtype=int)
 for i in range(h):
  j=(i+1)%h;A[i,i]+=6;A[i,j]-=1;A[j,i]-=1
 A=(-pow(8,-1,41)*A)%41;ans=1
 for i in range(h):
  a=int(A[i,i]);assert a; ls=pow(a,20,41);ans*=1 if n%2==0 or ls==1 else -1
  if i+1<h:A[i+1:,i+1:]=(A[i+1:,i+1:]-np.outer(A[i+1:,i],A[i,i+1:])*pow(a,-1,41))%41
 return ans
X=np.arange(41);x=X[:,None];y=X[None,:];M=np.exp(1j*tau*((-pow(8,-1,41)*(3*x*x-2*x*y+3*y*y))%41)/41)/np.sqrt(41)
for h in (1,2,3):assert abs(np.trace(np.linalg.matrix_power(M,h))-gauss_native(1,h))<1e-13
minratio=1.;maxprefix=0.;maxtag=0.
for n in (2,3):
 N=41**n; r=int(N**.75); r1=r//2;r2=r-r1; H=3; h=np.arange(1,H+1); target=np.array([gauss_native(n,int(j)) for j in h]);targetdet=.832147
 for k in (2,3,4):
  # Three compact, simple split clouds; two prescribed tags coincide macroscopically but not microscopically.
  a1=.21317; a2=.77131; off=np.sqrt(N)*.14; starts=[a1*N-off,a1*N+off,a2*N+off]
  clouds=[]
  for pos,z in zip(starts,[.073,.11,.053]):
   a=max(1,int(N**(1/k)*z));clouds.append(np.r_[pos+np.arange(a)*1e-6/(1+a),pos+.63+1e-6*np.arange(a+1)/(a+2)])
  p=np.concatenate(clouds); b=N-r-len(p); period=7; motif=np.array([.1,.17,.33,1.23,2.1,5.17,6.11]);q,rem=divmod(b,period)
  bulk=(np.r_[(np.arange(q)[:,None]*period+motif).ravel(),q*period+np.arange(rem)+.38])*N/b
  residual=target-np.exp(1j*tau*h[:,None]*np.r_[bulk,p][None,:]/N).sum(axis=1)
  # Nonlinear solve in the full 2H real-dimensional DFT coordinates, not arbitrary predeformed grids.
  t=tau*np.arange(r1)/r1;alpha1=.31511;g=residual*np.exp(-1j*h*alpha1);z=g.copy();X=np.exp(1j*h[:,None]*t)
  for step in range(250):
   delta=2*np.real(np.sum(z[:,None]*np.conj(X)/(1j*h[:,None]*r1),axis=0)); mode=(X*np.expm1(1j*h[:,None]*delta)).sum(axis=1); diff=g-mode
   if max(abs(diff))<3e-11:break
   z+=diff
  assert step<249 and abs(sum(delta))<1e-11
  # A bounded, arbitrarily chosen determinant is achieved by the counterrotation, with zero sum deformation.
  before_arg=tau*(bulk.sum()+p.sum())/N+math.pi*(r1-1+r2-1)
  alpha2=(targetdet-np.mod(before_arg+alpha1*r1,tau))/r2
  ang1=alpha1+t+delta;ang2=alpha2+tau*np.arange(r2)/r2
  rcoords=np.r_[ang1,ang2]/tau*N; allpts=np.r_[bulk,p,rcoords]; assert len(allpts)==N
  actual=np.exp(1j*tau*h[:,None]*allpts[None,:]/N).sum(axis=1);e=max(abs(actual-target));maxprefix=max(maxprefix,e)
  assert e<2e-8 and abs(np.prod(np.exp(1j*tau*allpts/N))-np.exp(1j*targetdet))<3e-9
  gap=lambda a:np.min(np.diff(np.r_[np.sort(a%tau),np.sort(a%tau)[0]+tau]));rr=min(gap(ang1)*r1/tau,gap(ang2)*r2/tau);minratio=min(minratio,rr)
  assert rr>.4 and np.min(np.diff(np.sort(allpts%N)))>0
  C['full_nonlinear_two_grid_moment_determinant_and_order']+=H+3
  for R in (.23,.62,1.07):
   lo,hi,B=swept([bulk,*clouds,rcoords],N,R);win=hi-lo;P=B[:,1:-1].sum(axis=1); D=B[:,0];Z=B[:,-1]; allc=D+P+Z
   assert max(Z)<=2 and np.dot(win,Z**k)/N<=2**(k-1)*2*R*r/N+9e-10
   # Temporarily replacing the spaced reserve by an equal-size point mass breaks its small kth moment.
   assert 2*R*r**k/N>np.dot(win,Z**k)/N*5
   for l in range(1,k):
    pureR=np.dot(win,Z**k)/N;pureP=np.dot(win,(D+P)**k)/N
    mixed=np.dot(win,(D+P)**(k-l)*Z**l)/N
    assert mixed<=pureP**((k-l)/k)*pureR**(l/k)+1e-8;C['large_exact_reserve_full_mixed_Holder']+=1
   for t0 in (0,1,2,-3):
    data=arc(lo,hi,N,t0);direct=np.dot(data,P**k)
    predicted=sum(np.exp(1j*tau*t0*a)*np.dot(win,B[:,j+1]**k)/N for j,a in enumerate((a1,a1,a2)))
    pure=np.dot(win,P**k)/N
    assert np.max(np.sum(B[:,1:-1]>0,axis=1))<=1
    err=abs(direct-predicted);maxtag=max(maxtag,err)
    assert err<=tau*abs(t0)*(off+R+1)/N*pure+1e-9
    # The lower raw/factorial distinction is exactly the proper collision strata, not absence of near-splittings.
    raw=allc.astype(float)**k;fac=np.ones(len(allc));
    for i in range(k):fac*=np.maximum(0,allc-i)
    assert max(abs((raw-fac)[allc==0]),default=0)==0 and min(raw-fac)>=0
    C['localized_macro_harmonics_entire_comparison']+=1
   for l in range(1,k):
    mixed=np.dot(win, P**l*D**(k-l))/N
    # For this deliberately inhomogeneous motif, use its actual worst local count, independently of placement.
    bound=np.max(D)**(k-l)*sum((len(p0))**l for p0 in clouds)*(2*R+.631)/N
    assert mixed<=bound+1e-9;C['regular_bulk_plant_cross_controls']+=1
print(json.dumps(dict(counts=C,min_grid_spacing_ratio=format(minratio,'.7g'),max_low_trace_reproduction_error=format(maxprefix,'.7g'),max_absolute_tag_replacement_measured=format(maxtag,'.7g'),scope='Exact overlap calculus; bare Gauss target with absolute true prefix difference <=h*N^2*1e-80*||A||, nonlinear DFT response tested at N=41^2,41^3. Comparison data, not a local law of U.'),sort_keys=True,indent=2))
