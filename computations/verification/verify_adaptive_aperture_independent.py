#!/usr/bin/env python3
"""Independent exact relift/alias, relative open-boundary and positive atomic sharp-box checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import random,itertools,math,json
from collections import Counter
import numpy as np
import mpmath as mp
counts=Counter()
def ck(v,s):
    if not v: raise ArithmeticError(s)
    counts[s]+=1
rng=random.Random(2468033)
T=(3,2,4,3);I=(1,0,0,1)
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mv(X,v):a,b,c,d=X;x,y=v;return a*x+b*y,c*x+d*y
def plus(v,w):return (v[0]+w[0],v[1]+w[1])
def sub(v,w):return (v[0]-w[0],v[1]-w[1])
def scale(n,v):return (n*v[0],n*v[1])
def dot(v,w):return v[0]*w[0]+v[1]*w[1]
def wedge(v,w):return v[0]*w[1]-v[1]*w[0]
def J(v):return (v[1],-v[0])
def Mt(w):return abs(w[0])+abs(w[1])/math.sqrt(2)
def ct(w,N):return tuple((a+N//2)%N-N//2 for a in w)
def det(X):a,b,c,d=X;return a*d-b*c
def tr(X):a,b,c,d=X;return a,c,b,d
def adj(X):a,b,c,d=X;return d,-b,-c,a
def matrix_pow(t):
 M=I
 for k in range(t):M=mm(T,M)
 return M
# Test a bounded superset of the possible native elementary shifts, including the
# horizontal and vertical axis shifts. A stress cutoff larger than literal at finite dimensions is used to test local algebra,
# deliberately with a ceiling depending on the physical input residue.
shifts=[(k,c) for k in range(-9,10) for c in (-1,0,1)
        if (k or c) and (abs(k)+abs(c)/math.sqrt(2)<=9) and (c==0 or abs(k)<=8)]
def cut(w,N):return 1+int(Mt(ct(w,N))/3)
closed=0;badcut=0;selected_count=0;wrap=0
for N in (3,5,7,9,11,15,41):
  for m in (3,5,8,11):
    D=tuple(a-b for a,b in zip(matrix_pow(m),I));d=det(D)
    for rep in range(50):
      w0=ct((rng.randrange(N),rng.randrange(N)),N);w=w0
      word=[];history=[w]
      for j in range(m):
        l=rng.randrange(cut(w,N)+1)
        vv=[rng.choice(shifts) for _ in range(l)]
        if j==m-1:
          # Exact finite closure of stress word by axis shifts when needed; fixture cutoff enlarged
          # accordingly at the final clock only. This avoids conditioning on a rare random loop.
          end=mv(T,w)
          for v in vv:end=plus(end,v)
          f=ct(sub(w0,end),N)
          vv.extend([(1 if f[0]>0 else -1,0)]*abs(f[0]))
          vv.extend([(0,1 if f[1]>0 else -1)]*abs(f[1]))
        word.append((w,vv,max(cut(w,N),len(vv)) if j==m-1 else cut(w,N)))
        w=mv(T,w)
        for v in vv:w=plus(w,v)
        history.append(w)
      ck(ct(w,N)==w0,'closed_actual_centered_residue')
      kappa=scale(1,tuple(a//N for a in sub(w,w0)))
      ck(scale(N,kappa)==sub(w,w0),'exact_integer_closing_quotient')
      s=(rng.randrange(-7,8),rng.randrange(-7,8));r=J(plus(kappa,mv(D,s)))
      # Jr=−κ−Ds, and the conjugate negative sign is the alternate convention.
      k=scale(N,J(r));wrel=plus(w0,scale(N,s));w=wrel
      for j,(old,vv,budget) in enumerate(word):
        ck(ct(w,N)==ct(old,N) and cut(w,N)==cut(old,N),'physical_input_cap_invariant_under_unique_relift')
        ck(len(vv)<=budget,'selected_adaptive_order_retained')
        if len(vv)>0 and cut(w,N)!=1+int(Mt(w)/3):badcut+=1
        w1=mv(T,w);old1=mv(T,old)
        for v in vv:
          # Exact ordinary-half commutator sine parity under w→w+Nq.
          delta=sub(w1,old1);kq=tuple(a//N for a in delta)
          ck(scale(N,kq)==delta,'unwrapped_midpoint_commutator_lift_difference')
          wa=wedge(v,w1);wo=wedge(v,old1);p=wedge(v,kq)
          ck(wa==wo+N*p and (wa-(wo+N*(p%2)))%(2*N)==0,'exact_ordinary_half_sine_alias_parity')
          wrap+=int(kq!=(0,0));w1=plus(w1,v);old1=plus(old1,v)
        w=w1
      ck(plus(w,k)==wrel,'unique_integer_relift_closes_exact_marked_loop')
      numer=mv(adj(D),sub(scale(-1,J(r)),kappa))
      ck(numer==scale(d,s),'independent_inverse_recovers_the_unique_relift')
      # Testing the wrong r directly by the rational inverse reveals false extraction.
      rw=plus(r,(1,0));c=mv(adj(D),sub(scale(-1,J(rw)),kappa))
      if any(a%d for a in c):selected_count+=1
      closed+=1
ck(closed==1400 and badcut>300 and selected_count>100 and wrap>1000,'nontrivial_high_wrap_and_wrong_lift_controls')

# Original exact tiny inequalities checked with 200-digit precision, not binary floats rounding
# 1+10^-62 to 1. Numeric open-boundary paths below use stress δ while preserving source margins.
mp.mp.dps=200
la=3+2*mp.sqrt(2);eta=mp.mpf('1e-63');K=1+10*eta;delta=mp.mpf('1e-69');A=la*(1-mp.mpf('1e-64'))
ck(abs(12*delta/(1-A/la)-mp.mpf('.00012'))<mp.mpf('1e-120'),'literal_relative_geometric_contraction_constant')
ck(mp.log(A)/mp.log(la)>1-eta and (K-eta)*(1-eta)>1+7*eta,'literal_nonrounded_central_exponents')
ck(eta*mp.log(4)/mp.log(la)>mp.mpf('1e-65'),'literal_rank_contraction_margin')
for H in (8,16,24,40,65):
 for rep in range(15):
  la=float(la);delta=.004;A=la*.90;L=2.;N=1e6
  # independently solve a finite open two-end boundary problem with relative forcing;
  # no periodic reclosure, endpoints prescribed in opposite eigendirections.
  E=np.array([[[(2*rng.random()-1)*delta/2 for _ in range(2)] for _ in range(2)] for j in range(H)])
  b=np.array([[(2*rng.random()-1)*L for _ in range(2)] for j in range(H)])
  # solve by contracting Green fixed-point, not unstable forward initial-value problem
  w=np.zeros((H+1,2))
  for step in range(30):
   v=np.einsum('tij,tj->ti',E,w[:-1])+b
   new=np.zeros_like(w);new[0,1]=-N/3;new[-1,0]=N/2
   for j in range(H):new[j+1,1]=new[j,1]/la+v[j,1]
   for j in range(H-1,-1,-1):new[j,0]=(new[j+1,0]-v[j,0])/la
   w=new
  v=np.einsum('tij,tj->ti',E,w[:-1])+b
  ck(np.max(np.abs(w[1:]-w[:-1]*[la,1/la]-v))<2e-8,'independent_open_two_endpoint_recurrence')
  M=np.max(abs(w),axis=1);j=np.arange(H+1);V=N*(A**(-j)+A**(-(H-j)))+L
  ker=la**(-abs(j[:,None]-j[:-1]));coeff=12*delta/(1-A/la)
  ck(np.max((6*delta*ker@V[:-1])/V)<coeff+1e-10 and coeff<.5,'finite_open_green_weighted_sup_bound')
  ck(np.max(M/V)<1/(1-coeff)+1e-10,'actual_relative_path_common_middle_envelope')
  ck(np.all(M<=N*(la**(-j)+la**(-(H-j)))+6*ker@(delta*M[:-1]+L)+1e-9),'exact_relative_impulse_Green_inequality')

# Independent positive atomic measure proof stress on full product grids and arbitrary grid
# origins. Includes intervals with atoms on sharp endpoints and highly asymmetric side lengths.
worst=0.
for n in (19,29,53,79):
 q=n//3;nx=3*n+1;ny=2*n+3
 x=(np.arange(nx)+.37)/nx;y=(np.arange(ny)+.61)/ny
 # q normalised on a finer grid but force dense and nonuniform positive atom masses.
 W=np.array([[.25+rng.random()*1.5 for _ in range(ny)] for _ in range(nx)])
 W/=W.sum();Mcap=16.0
 # cap by directly counting how many grid coordinates a square of side 1/q can contain
 masscap=(math.ceil(nx/q)+1)*(math.ceil(ny/q)+1)*W.max()*q*q
 ck(masscap<Mcap,'positive_atomic_square_mass_bound')
 def normcdf(u):
  # Explicit Fourier antiderivative of the Fejer convolution of an interval, k=0 separated.
  c=np.arange(1,q)
  return u+2*np.sum((1-c/q)*np.sin(2*np.pi*c*u)/(2*np.pi*c))
 def iconv(z,start,h):
  c=np.arange(1,q)[:,None]
  z=np.asarray(z)
  return h+np.sum((1-c/q)*(np.sin(2*np.pi*c*(start+h-z))-np.sin(2*np.pi*c*(start-z)))/(np.pi*c),axis=0)
 for rep in range(30):
  sx=float(x[rng.randrange(nx)]) if rep%3==0 else rng.random()
  sy=float(y[rng.randrange(ny)]) if rep%3==0 else rng.random()
  hx=min(1.,(1.0+rng.random()*(q-1))/q);hy=min(1.,(1.0+rng.random()*(q-1))/q)
  if rep%4==0:hx=1/q;hy=.97
  if rep%6==0:hx=1.
  ix=np.ones(nx,dtype=bool) if hx==1 else (x-sx)%1<hx
  iy=(y-sy)%1<hy
  gx=iconv(x,sx,hx);gy=iconv(y,sy,hy)
  ck(min(gx.min(),gy.min())>=-1e-12 and max(gx.max(),gy.max())<=1+1e-12,'positive_Fejer_interval_convolution')
  val=ix@W@iy;sm=gx@W@gy
  absdiff=np.sum(W*abs(ix[:,None]*iy[None,:]-gx[:,None]*gy[None,:]))
  bound=hx*hy*(math.log(2+q*hx)/(q*hx)+math.log(2+q*hy)/(q*hy))
  ck(abs(val-sm)<=absdiff+1e-12 and absdiff<=Mcap*bound,'sharp_rectangle_relative_with_atoms_and_anisotropic_sides')
  worst=max(worst,absdiff/bound)
print(json.dumps({'source_sha256':'e97f243a5bf54932746cd446a958c2c6214421cbd820f0fc1571b1b6e3b65e71','checks':dict(sorted(counts.items())),'wrong_lift_cap_cases':badcut,'wrong_Fourier_survival_rejected':selected_count,'high_wrap_shifts':wrap,'worst_sharp_box_scaled_absolute_difference':worst,'scope':'Independent exact lattice stress, original fixed constants, relative open path and actual positive atomic box calculation; no finite numerical simulation of astronomically slow literal exponents or pin limit.'},sort_keys=True))
