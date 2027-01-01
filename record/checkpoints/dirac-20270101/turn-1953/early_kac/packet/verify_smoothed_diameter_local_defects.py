"""Independent exact continuous-uniform layer representation (piecewise-linear test profile),
and endpoint-conditioned nonnormal signed matrix chain controls. Physical application uses smooth logconcave densities, not this discrete check."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import numpy as np
import json
from functools import lru_cache
from math import prod

B=F(1,12)
def polymul(A,B):
 C=[F(0)]*(len(A)+len(B)-1)
 for i,a in enumerate(A):
  for j,b in enumerate(B):C[i+j]+=a*b
 return C

def boxintegral(U,t):
 # ∫_x product continuous-uniform CDF(U_i−x) CDF(x+t−U_i) dx, exact polynomial per breakpoint cell.
 # Every gate is 0 or 1 or a linear polynomial of x on each piece.
 gam=[(-1,u) for u in U]+[(1,t-u) for u in U];br=sorted(set((z-c)/a for a,c in gam for z in (-B,B)));ans=F(0)
 for l,r in zip(br,br[1:]):
  mid=(l+r)/2;P=[F(1)]
  for a,c in gam:
   m=a*mid+c
   if m<=-B:P=[F(0)];break
   if m<B:P=polymul(P,[(c+B)/(2*B),F(a)/(2*B)])
  ans+=sum(x*(r**(i+1)-l**(i+1))/F(i+1) for i,x in enumerate(P))
 return ans
@lru_cache(None)
def Q(U):return boxintegral(U,F(2))-boxintegral(U,F(1))

def main():
 qcount=plateau=mono=symm=jac=chains=multi=0;worst=0.
 # φ(r)=(2−r)_+−(1−r)_+ is the finite test's log-concave plateau profile, exact continuous jitter.
 for q in (2,3,4,5):
  count=0
  for U0 in product((F(-3,4),F(-1,4),F(0),F(1,4),F(3,4)),repeat=q-1):
   if count>=130:break
   U=(F(0),)+tuple(U0);count+=1
   val=Q(U);assert 0<=val<=1;qcount+=1
   assert val==Q(tuple(-u for u in U));symm+=1
   if max(U)-min(U)<=1-2*B:assert val==1;plateau+=1
   if max(U)-min(U)>=2+2*B:assert val==0;plateau+=1
   prev=val
   for lam in (F(6,5),F(2),F(5),F(6)):
    cur=Q(tuple(lam*u for u in U));assert 0<=cur<=prev;prev=cur;mono+=1
   # exact finite pulse telescope along genuine multiplicative scales.
   V=tuple(u/F(36) for u in U);vv=Q(V);S=F(0)
   for _ in range(5):
    z=Q(tuple(6*u for u in V));assert z<=vv;S+=vv-z;V=tuple(6*u for u in V);vv=z
   assert S==Q(tuple(u/36 for u in U))-Q(V)
 # Monotone nonlinear coordinate and independent endpoint change: exact rational inverse inequalities.
 for s,v,a,b,x,t,mu in product((F(-1,5),F(1,7)),(F(-1,4),F(1,8)),(F(-1,2),F(1,6)),(F(1,5),F(1,2)),(F(-2,3),F(1,4)),(F(1),F(7,4)),(F(1),F(11,2))):
  q=lambda u:1+s/11+u/9;xi=lambda u:(1+s/11)*u+u*u/18;norm=1+s/13+v/17
  zm=x-(mu/norm)*(xi(a)-xi(v));zp=x+t-(mu/norm)*(xi(b)-xi(v));J=(mu/norm)**2*q(a)*q(b);assert J>0
  for u in (F(-3,4),F(-1,5),F(0),F(1,3),F(2,3)):
   U=(xi(u)-xi(v))/norm;assert ((mu*U+zm>=x) and (mu*U+zp<=x+t))==(a<=u<=b);jac+=1
 rng=np.random.default_rng(998441)
 for n in (4,8,13,22):
  # Nonnormal signed kernels with deterministic arbitrary masks; fixed endpoint chain bound using measured row/col norms.
  for q in range(2,12):
   mats=[]
   for _ in range(q):
    A=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/np.sqrt(n);A/=max(1,np.linalg.norm(A,ord=2));A*=rng.choice([0,.5,1.],size=n)[None,:];mats.append(A)
   ii,jj=rng.integers(0,n,size=2);P=np.eye(n,dtype=complex)
   for A in mats:P=P@A
   cap=np.linalg.norm(mats[0][ii,:])*np.linalg.norm(mats[-1][:,jj])*prod(np.linalg.norm(A,ord=2) for A in mats[1:-1]);assert abs(P[ii,jj])<=cap+1e-10;chains+=1
   if cap>1e-14:worst=max(worst,float(abs(P[ii,jj])/cap))
   # multiple fixed vertices split the actual full signed circular word into chains.
   marks=sorted(set([0]+[int(rng.integers(0,q)) for _ in range(q//2)]));vals={a:int(rng.integers(0,n)) for a in marks};got=1+0j
   for left,right in zip(marks,marks[1:]+[q]):
    M=np.eye(n,dtype=complex)
    for t in range(left,right):M=M@mats[t]
    got*=M[vals[left],vals[right%q]]
   exact=np.eye(n,dtype=complex)
   for t,A in enumerate(mats):
    if t in vals:
     mask=np.zeros(n);mask[vals[t]]=1;A=mask[:,None]*A
    exact=exact@A
   assert abs(np.trace(exact)-got)<1e-10;multi+=1
 print(json.dumps(dict(exact_continuous_smoothed_radii=qcount,exact_evenness=symm,exact_plateau=plateau,exact_radial_monotonicity_and_telescoping=mono,nonlinear_independent_endpoint_constraints=jac,marked_endpoint_chain_bounds=chains,multiple_marked_exact_cycle_recovery=multi,worst_normalized_chain_entry=worst),sort_keys=True))
if __name__=='__main__':main()
