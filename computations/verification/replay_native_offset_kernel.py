#!/usr/bin/env python3
"""Check true dense one-step generators against finite Moyal transfer, allowing escaping aliases. Reconstruct physical seed from its trigonometric formula over Q(i)."""
from fractions import Fraction as Q
from collections import defaultdict
from math import pi, factorial
import json
def ck(ok,msg):
 if not ok:raise ArithmeticError(msg)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def convolution(A,B):
 C=defaultdict(lambda:(0,0))
 for (a,b),v in A.items():
  for (h,j),w in B.items():C[a+h,b+j]=add(C[a+h,b+j],mul(v,w))
 return C
def trigonometric_coeffs():
 one={(0,0):(Q(1),0)}; cs=lambda k,u:{(k,0):(Q(u,2),0),(-k,0):(Q(u,2),0)}
 r=convolution(one|cs(7,-1),one|cs(1,1))
 d=convolution(r,{(0,0):(Q(1,10),0),(1,0):(0,Q(-1,200)),(-1,0):(0,Q(1,200))})
 rv={k:(v[0]*(-1 if k[0]%2 else 1),0) for k,v in r.items()}
 h=convolution(rv,{(0,1):(Q(-3,1000),Q(-4,1000)),(0,-1):(Q(-3,1000),Q(4,1000))})
 C=defaultdict(lambda:(0,0))
 for A in [d,h,cs(7,1),{(0,0):(Q(-1,10),0)}]:
  for k,v in A.items():C[k]=add(C[k],v)
 return {k:v for k,v in C.items() if v!=(0,0)}
def data():
 C=trigonometric_coeffs();moment=lambda f:sum((abs(v[0])+abs(v[1]))*f(abs(p),abs(l)) for (p,l),v in C.items())
 a=moment(max);b=moment(lambda p,l:max(p,l)*(p+l));ck((a,b)==(Q(7449,1000),Q(51619,1000)),'exact strip constants')
 ck(C[8,0]==(Q(-1,40),Q(1,400)),'cusp sign physical +8');p2=sum(p*p*(v[0]**2+v[1]**2) for (p,l),v in C.items() if abs(l)==1);l2=sum(l*l*(v[0]**2+v[1]**2) for (p,l),v in C.items() if abs(l)==1);cross=sum(p*l*(v[0]**2+v[1]**2) for (p,l),v in C.items() if abs(l)==1);ck((4*l2,4*p2,cross)==(Q(9,20000),Q(150,20000),0),'native quadratic top defect')
 # verify e^.2pi<1.9 and e^(620/3000)-1<.231 by rational Taylor+geometric bound
 def expup(x,k=24):return sum(x**j/factorial(j) for j in range(k+1))+x**(k+1)/factorial(k+1)/(1-x/(k+2))
 ck(expup(Q(44,70))<Q(19,10) and expup(Q(620,3000))<Q(1231,1000),'rational exponential tube bounds');ck(a*Q(19,10)<Q(142,10) and b*Q(44,7)*Q(19,10)<620,'X and DX constants')
 return C,dict(seed_count=len(C),moment_bounds=[str(a),str(b)],one_step_defect_coefficients_divided_by_pi_squared=[str(4*l2),str(4*p2)],native_horizontal_plus_eight=list(map(str,C[8,0])))
def finite():
 import numpy as np
 C,exact=data();c0={k:complex(float(v[0]),float(v[1])) for k,v in C.items()}
 err=0.;dn=0;mom=0;full=0
 for n in (7,9,11,15,17,25):
  x=np.arange(n);i,j=np.meshgrid(x,x,indexing='ij')
  M=np.exp(2j*pi*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
  def W(k,l):
   V=np.zeros((n,n),complex);V[x,(x+l)%n]=np.exp(1j*pi*((k*(2*x+l))%(2*n))/n);return V
  A=sum(w*W(*h) for h,w in c0.items());g=lambda a:(1-np.cos(14*pi*a))*(1+np.cos(2*pi*a));q=x/n;B=np.zeros_like(A);B[x,x]=np.cos(14*pi*q)+g(q)*(.1+np.sin(2*pi*q)/100)-.1
  off=(-3-4j)/1000*g(q+.5+.5/n);B[x,(x+1)%n]+=off;B[(x+1)%n,x]+=off.conjugate()
  ck(np.max(np.abs(A-B))<2e-14,'independent direct trig generator vs all native Fourier seeds')
  def canon(k,l):
   a,p=divmod(k,n);b,z=divmod(l,n);return (p,z),(-1 if (a*z+b*p+a*b*n)%2 else 1)
  for k0,z0 in [(-2,-4),(1,-4),(-4,-2),(0,1),(3,-1),(7,0)]:
   h,s=canon(k0,z0);F={h:s};V=W(k0,z0)
   for r in range(5):
    mapped=defaultdict(complex)
    for (k,l),w in F.items():
     h,s=canon(3*k-2*l,-4*k+3*l);mapped[h]+=s*w
    L=M.conj().T@V@M;H=sum((v*W(k,l) for (k,l),v in mapped.items()),np.zeros_like(A));e=np.max(np.abs(H-L))/max(1,np.max(abs(L)),np.max(abs(H)));err=max(err,float(e));ck(e<3e-12,'exact dense inverse-native Taylor convention including ordinary-lift midpoint signs');dn+=1;full+=n*n
    selected=[(k,l) for k,l in mapped if l==(-4)%n];mom+=len(selected)
    if r<4:
     V=(-1j*n/(r+1))*(B@V-V@B);F2=defaultdict(complex)
     for (p,l),v in c0.items():
      for (k,z),w in F.items():
       h,s=canon(p+k,l+z);F2[h]+=s*w*v*(2*n/(r+1)*np.sin(pi*(l*k-p*z)/n))
     F=F2
 # Quantitative continuum check for the leading four identical-sign insertions.
 import mpmath as mp
 from replay_offset_leading_rows import row,seed
 mp.mp.dps=75; conv=[]
 for n in (501,10001,10**6+1,10**12+1):
  errs=[]
  for m in (-1,1):
   s=1 if m>0 else -1;R=row(m);kout=3*m-2;zout=-4+4*s;V={kout:mp.mpf(1)}
   for j in range(4):
    V2=defaultdict(mp.mpf)
    for k,w in V.items():
     for p,b in seed.items():V2[k-p]+=b*w*n/mp.pi*mp.sinpi(mp.mpf(s*k-p*zout)/n)
    V=V2;zout-=s
   errs.append(mp.sqrt(sum((V[k]-R.get(k,0))**2 for k in V)/sum(v*v for v in R.values())))
  e=max(errs);ck(e<mp.mpf(100000)/n**2,'all finite fixed-row columns tend to the Poisson coefficients');conv.append([n,mp.nstr(e,12)])
 return dict(exact=exact,numerical_scope='True original dense one-step Taylor matrices before semiclassical limit, including finite modular aliases; the two limiting fourth-order oblique rows compared separately to their Moyal versions (not finite-N singular asymptotics).',odd_grids=[7,9,11,15,17,25],direct_dense_matrices_checked=dn,dense_entries_compared=full,target_offset_representation_terms=mom,max_relative_dense_matrix_error=round(err,15),max_row_moyal_relative_l2_by_N=conv)
if __name__=='__main__':print(json.dumps(finite(),indent=2))
