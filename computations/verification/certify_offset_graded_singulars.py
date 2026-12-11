#!/usr/bin/env python3
"""Independent exact backward jet transfer, rational Schur/LDL and outward algebraic bounds. No diagonalization or float arithmetic."""
from fractions import Fraction as Q
from math import factorial,isqrt
from collections import defaultdict
import json
from replay_offset_leading_rows import dynamic,seed

def check(ok,why):
 if not ok:raise ArithmeticError(why)
def bwd(m):
 if not m:return {-2:1}
 n=4*abs(m);l=1 if m>0 else -1;z=-4+n*l;A={3*m-2:1}
 for _ in range(n):
  B=defaultdict(int)
  for t,a in A.items():
   for p,b in seed.items():B[t-p]+=a*b*(l*t-p*z)
  A=B;z-=l
 return {k:v for k,v in A.items() if v}
def dot(a,b):return sum(v*b.get(k,0) for k,v in a.items())
def gram(rows):return [[Q(dot(a,b)) for b in rows] for a in rows]
def schur(A,n):
 B=[list(row) for row in A]; piv=[]
 for i in range(n):
  p=B[i][i];check(p>0,'nonpositive rational pivot');piv.append(p)
  for j in range(i+1,len(B)):
   for k in range(i+1,len(B)):B[j][k]-=B[j][i]*B[i][k]/p
 return [row[n:] for row in B[n:]],piv
D=10**100
def sqrtQ(x):
 r=isqrt(x.numerator*D*D//x.denominator);return Q(r,D),Q(r+1,D)
def atan(n,k):
 a=sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(k));z=Q(1,(2*k+1)*n**(2*k+1));return a-z,a+z
a,b=atan(5,91);c,d=atan(239,25);PI=(16*a-4*d,16*b-4*c)
def fmt(x,d):s=10**d;f=lambda n:str(n//s)+'.'+str(n%s).zfill(d);return [f(x[0].numerator*s//x[0].denominator),f(-((-x[1].numerator*s)//x[1].denominator))]
def scale(r,pi):return (pi/400)**(4*r)/factorial(4*r)
def pospair(A,r):
 u,v=A[0][0],A[1][1];w=A[0][1];det=u*v-w*w;check(det>0,'projected rank two');disc=(u-v)**2+4*w*w
 d0,d1=sqrtQ(disc);lo=(u+v+d0)/2;hi=(u+v+d1)/2
 return [(sqrtQ(lo)[0]*scale(r,PI[0]),sqrtQ(hi)[1]*scale(r,PI[1])),(sqrtQ(det/hi)[0]*scale(r,PI[0]),sqrtQ(det/lo)[1]*scale(r,PI[1]))]
def main():
 rows=[bwd(0)];idx=[0];out=[];t=Q(1,10**80)
 for r in range(1,6):
  for m in (-r,r):
   A=bwd(m);extreme=(35*r-2 if m>0 else -35*r-2);ev=(35*r-34 if m>0 else 35*r+34)**(4*r)
   check(A[extreme]==ev,'extreme noncancellation of repeated single seed')
   if r<3:check(A==dynamic(m),'independent backwards row vs forwards all sites')
   rows.append(A);idx.append(m)
  G=gram(rows);pgram,_=schur(G,len(G)-2);pair=pospair(pgram,r)
  minlaw=[[v*scale(abs(idx[j]),Q(3))*scale(abs(idx[k]),Q(3))-(Q(1,10**12) if j==k else 0) for k,v in enumerate(row)] for j,row in enumerate(G)]
  _,pivs=schur(minlaw,len(minlaw));check(all(x>0 for x in pivs),'scaled row-family lower singular > 1e-6')
  check((G[-2][-2]+G[-1][-1])*scale(r,Q(22,7))**2<1,'two-row unprojected HS <1')
  # strictly outward integer upper bound sqrt(2r-1) <= 3 at r<=5
  E=3*t*3000**(4*r+1)+4*10**6*3*3*t*3000**(4*r-3)+6*10**6*t**4
  tol=[Q(1,10**62),Q(1,10**48),Q(1,10**34),Q(1,10**20),Q(4,10**7)][r-1]
  check(E<tol,'effective normalized singular error');check(pair[1][0]>tol,'two literal positive singulars')
  out.append(dict(r=r,projected_pair=[fmt(v,30) for v in pair],literal_pin_scaled_analytic_error='+'+str(tol),unprojected_pair_HS_less_than_one=True,full_scaled_row_min_singular_greater_than_one_millionth=True))
 return dict(scope='rational coefficient certificate for the large-N one-step operator, not small finite quantum grids or a long-time form factor',orders=list(range(4,21,4)),methods='independent integer reverse DP; exact unscaled Schur complement; Gaussian rational LDL pivots; outward sqrt by integer root and Machin pi; Cauchy constants certified in companion proof',pairs=out)
if __name__=='__main__':print(json.dumps(main(),indent=2))
