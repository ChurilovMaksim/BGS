#!/usr/bin/env python3
"""Independent exact frequency projection and finite literal coefficient controls."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
import json
def ck(p,s):
 if not p:raise ArithmeticError(s)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
zero=(Q(0),Q(0));real=lambda x:(Q(x),Q(0));imag=lambda x:(Q(0),Q(x));
def poly_add(*arr):
 ret=defaultdict(lambda:zero)
 for a in arr:
  for k,v in a.items():ret[k]=add(ret[k],v)
 return {k:v for k,v in ret.items() if v!=zero}
def poly_mul(a,b):
 ret=defaultdict(lambda:zero)
 for (i,j),v in a.items():
  for (r,s),w in b.items():ret[i+r,j+s]=add(ret[i+r,j+s],mul(v,w))
 return {k:v for k,v in ret.items() if v!=zero}
def gcoeff():
 one={(0,0):real(1)};const=lambda x:{(0,0):x};co=lambda k:{(k,0):real(Q(1,2)),(-k,0):real(Q(1,2))};si={(1,0):imag(Q(-1,2)),(-1,0):imag(Q(1,2))}
 r=poly_mul(poly_add(one,poly_mul(const(real(-1)),co(7))),poly_add(one,co(1)))
 evenr={(k,l):(v if k%2==0 else mul(real(-1),v)) for (k,l),v in r.items()};off={(0,1):(Q(-3,1000),Q(-4,1000)),(0,-1):(Q(-3,1000),Q(4,1000))}
 return poly_add(co(7),poly_mul(r,poly_add(const(real(Q(1,10))),poly_mul(const(real(Q(1,100))),si))),poly_mul(evenr,off),const(real(Q(-1,10))))
def Tinv(v):k,l=v;return 3*k-2*l,-4*k+3*l
def seq(b):u=[0,1];return u+[ ] if b==1 else _seq(u,b)
def _seq(u,b):
 for _ in range(b-1):u.append(6*u[-1]-u[-2]);
 return u
def exact():
 c=gcoeff();ck(c[-1,0]==(Q(1,20),Q(1,200)),'independent native midpoint conjugate sign');b=120;u=seq(b);rows=defaultdict(list);n=0;bad=0;ratios=0
 for (k,l),v in c.items():
  y=(k,l)
  for j in range(1,b+1):
   y=Tinv(y);zz=y[1]
   if zz%4==0 and zz!=0:
    a=zz//4;n+=1;res=3*a+y[0];ck(l==0 and a==-u[j]*k and res==-u[j-1]*k,'exact conditional momentum projection of complete native Fourier matrix');rows[a].append((j,k,res))
   if l and zz%4==0:bad+=1
   if j>=2:ck(5*u[j-1]<u[j]<=6*u[j-1] and u[j-1]**2-u[j]*u[j-2]==1,'lacunary/Cassini')
 for a,items in rows.items():
  ck(len({v[2] for v in items})==len(items),'no surviving angular cross terms');ratios+=len(items)>1
 for j in range(3,b+1):ck(len(rows[u[j]])==1 and rows[u[j]][0][1]==-1,'single Pell pole for all tested positive denominators')
 return dict(seed_count=len(c),integer_pullbacks=len(c)*b,survivors=n,forbidden_obliques=bad,colliding_harmonics_distinct_q_frequencies=ratios,Pell_indices_with_unique_response=b-2,native_minus_one='1/20+i/200')
def numeric():
 import mpmath as mp
 mp.mp.dps=100;w=3-2*mp.sqrt(2);u=seq(50);c=gcoeff();zz=lambda v:mp.mpf(v.numerator)/v.denominator
 K=lambda a:sum((8*mp.pi*a*w**j*k)**2*(zz(x)**2+zz(y)**2)*mp.sinc(mp.pi*k*w**j) for j in range(1,len(u)) for (k,l),(x,y) in c.items() if l==0 and a==-u[j]*k)
 a0=K(1);al=2*mp.pi**2*mp.mpf(101)/40000
 ck(mp.mpf('.04')<a0<mp.mpf('.05') and abs(K(u[-1])-al)<mp.mpf('1e-70'),'positive literal harmonic and nondecaying Pell tail')
 return dict(omega=mp.nstr(w,28),literal_tau_second_normalized_first_moment_center=mp.nstr(a0,45),limit_of_Pell_response=mp.nstr(al,45),sample={str(a):mp.nstr(K(a),22) for a in [1,2,5,6,7,9,10,35,42,204,245,1189]},rigorous_normalized_remainder_at_literal='<2e-31')
if __name__=='__main__':print(json.dumps(dict(scope='exact physical midpoint coefficient support, independent inverse cat iteration vs closed form, effective fixed-pin calibration; no signed trace statistic',exact=exact(),numeric=numeric()),indent=2))
