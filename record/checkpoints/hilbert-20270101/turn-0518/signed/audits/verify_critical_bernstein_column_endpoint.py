#!/usr/bin/env python3
"""Independent field-exact Weyl alternants for the mixed Bernstein surgery, exact Casimir checks,
and numerical non-invariant-to-determinant coupling checks. No heat/TV asymptotic presumed."""
if not __debug__: raise RuntimeError("Run unoptimized for verification")
from itertools import product
from functools import lru_cache
import random, math, json, cmath
from fractions import Fraction
import numpy as np
rng=random.Random(310313)
def req(test,text):
    if not test: raise ArithmeticError(text)
def det(M,M0):
    a=[row[:] for row in M];d=1
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]%M0),None)
        if k is None: return 0
        if k!=i:a[k],a[i]=a[i],a[k];d=-d
        p=a[i][i]%M0;d=d*p%M0;v=pow(p,-1,M0)
        for k in range(i+1,len(a)):
            s=a[k][i]*v%M0
            for j in range(i+1,len(a)): a[k][j]=(a[k][j]-s*a[i][j])%M0
    return d%M0
def strips(A):
    if not A: return [((),0)]
    lo=A[1:]+(0,)
    return [(tuple(v for v in b if v),sum(A)-sum(b)) for b in product(*(range(v,w+1) for v,w in zip(lo,A)))]
def ch(N,w):
    return sum(v*(v+N+1-2*(i+1)) for i,v in enumerate(w))
nwey=nterms=nneg=nexcess=nmixed=nnontriv=nc=nm=0
for mod in (1009,65537):
 for n in (5,7,9,13):
  xs=rng.sample(range(1,mod),n)
  den=det([[pow(x,n-j-1,mod) for j in range(n)] for x in xs],mod);iv=pow(den,-1,mod)
  e=[1]
  for x in xs:e=[(a+x*b)%mod for a,b in zip(e+[0],[0]+e)]
  sy=(n-1)//2
  @lru_cache(None)
  def Wey(A,B):
    w=A+(0,)*(n-len(A)-len(B))+tuple(-i for i in reversed(B))
    return det([[pow(x,p+n-j-1,mod) for j,p in enumerate(w)] for x in xs],mod)*iv%mod
  shapes=[((n+4,1),()),((1,)*sy,(sy+2,)),((2,)*sy,(2,)*sy),((2,)*sy,())]
  def shp():
    z=rng.randint(0,sy)
    if not z:return ()
    i=1+rng.randrange(2);r=[i]
    for k in range(z-1):i+=rng.randrange(2);r.append(i)
    return tuple(reversed(r))
  shapes.extend((shp() or (1,),shp()) for k in range(75))
  for A,B in shapes:
    H=len(A);Am=tuple(a-1 for a in A if a>1);tot=0;principal=0;D=sum(A)+sum(B)
    for V,u in strips(Am):
     for M,v in strips(B):
      h=H+u-v;ee=e[h] if 0<=h<=n else 0
      term=(-1)**(u+v)*ee*Wey(V,M)
      tot+=term
      if not v:principal+=term
      nterms+=1;nneg+=h<0;nexcess+=h>n;nmixed+=v>0
    req(tot%mod==Wey(A,B),"impure mixed first-column surgery vs actual alternant")
    nnontriv+=principal%mod!=tot%mod;nwey+=1
    for m in (-13,-1,0,3,14):
      w=tuple(x+m for x in A+(0,)*(n-len(A)-len(B))+tuple(-j for j in reversed(B)))
      b=Fraction(sum(A)-sum(B),n);l=max(len(A),len(B))
      low=(m+b)**2+Fraction(D,n)**2+max(Fraction(D,2),D-Fraction(D*D,n),Fraction(n-l,n)*D)
      req(Fraction(ch(n,w),n)>=low,"joint variance + height + size Casimir bound")
      nc+=1
    nm+= min(2/3,n/2)/n>0 # finite index audit count only
# Complex unit-circle actual chirped spectra and the determinant-change rotation on Weyl characters, not phase-independent oracle.
nphase=0;worst=0
for n in (5,9,15):
 zeta=np.exp(2j*np.pi*np.arange(n)/n+1j*.035*np.sin(np.arange(n)*.87));ze=np.linalg.det(zeta[:,None]**np.arange(n-1,-1,-1))
 for d in (-3.13,-1.2,.23,2.95):
  theta=(d-np.angle(np.prod(zeta)))/n;yy=zeta*np.exp(1j*theta)
  req(abs(np.prod(yy)-np.exp(1j*d))<2e-13,"determinant-preserving target")
  for A,B in [((1,),()),((2,),()),((1,1),(1,)),((3,1),(2,1)),((),(2,2)),((2,2),(2,2))]:
   ww=np.array(A+(0,)*(n-len(A)-len(B))+tuple(-p for p in reversed(B)))
   P=np.arange(n-1,-1,-1);t=np.linalg.det(zeta[:,None]**(ww+P))/ze;u=np.linalg.det(yy[:,None]**(ww+P))/np.linalg.det(yy[:,None]**P)
   gap=abs(u-t*np.exp(1j*theta*(sum(A)-sum(B))));worst=max(worst,gap);req(gap<2e-11,"exact charge multiplier by genuine Weyl character");nphase+=1
# Grand norm at cap, split including very small a with delayed onset; second bound relative to N/log N held at large N.
rchecks=0;run=[]
for a in (1.13,1.4,1.91,2.4):
 for lu in (8,16,30,60,90):
  n=math.exp(lu); la=math.log(a); J=int(lu/la); j=np.arange(1,4*J+600);la_c=np.minimum(2*lu,2*j*la)
  for kk,lr in enumerate((-2*la+2/lu,-la,-2*la+(.024*4)*la)):
   if lr>=0:continue
   def mass(t):return np.sum(2*np.exp(la_c+t*j)/((1+np.exp(t*j))*j))-np.sum(np.log1p(-np.exp(2*t*j)))
   lm=mass(lr);req(np.isfinite(lm) and lm>0,"stable grand norm")
   if kk==0: ratio=lm/(1+math.log(lu));req(ratio<4e9,"harmonic log-log normalization")
   elif kk==1:ratio=lm*lu/n;req(ratio<15,"macro critical mass scale")
   else:ratio=lm/(1+n**(.024*4));req(ratio<20,"sublinear long-height cost")
   run.append([a,lu,kk,float(ratio)]);rchecks+=1
req(nnontriv>200 and nneg>0 and nexcess>0,"controls include genuine v correction, both out-of-range e flags")
print(json.dumps(dict(status="PASS; finite scope",exact_Weyl_Bernstein=nwey,exact_Pieri_terms=nterms,cross_annihilator_terms=nmixed,genuinely_changed_if_v_omitted=nnontriv,negative_h=nneg,beyond_N_h=nexcess,joint_Casimir=nc,actual_unitary_phase_and_target=nphase,maximum_Weyl_error=worst,grand_norm_splits=rchecks),indent=2))
