#!/usr/bin/env python3
"""Pure rational Machin/trigonometric/combinatorial certificate, including two small physical grids."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import factorial,isqrt
import json
from replay_binary_shift_exact import ck
D=10**62

def box(a,b=None):return Q(a),Q(a if b is None else b)
def plus(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):s=[a*b for a in x for b in y];return min(s),max(s)
def times(c,x):return mul(box(c),x)
def inv(x):assert x[0]>0;return 1/x[1],1/x[0]
def snap(x):return Q(x[0].numerator*D//x[0].denominator,D),Q(-((-x[1].numerator*D)//x[1].denominator),D)
def sq(x):return mul(x,x)
def atan(m,k):
 a=sum(Q((-1)**j,(2*j+1)*m**(2*j+1)) for j in range(k));z=Q(1,(2*k+1)*m**(2*k+1));return a-z,a+z
pi=snap(plus(times(16,atan(5,60)),times(-4,atan(239,18))))
def trig(q,sine):
 v=times(q,pi);y=(v[0]+v[1])/2;w=(v[1]-v[0])/2;alpha=1 if sine else 0;k=28
 x=sum((-1)**i*y**(2*i+alpha)/factorial(2*i+alpha) for i in range(k+1));R=(abs(y)**(2*k+alpha+1)/factorial(2*k+alpha+1))+w;return snap((x-R,x+R))
def digits(x,d=34):
 S=10**d;a=x[0].numerator*S//x[0].denominator;b=-((-x[1].numerator*S)//x[1].denominator);f=lambda y:('-' if y<0 else '')+str(abs(y)//S)+'.'+str(abs(y)%S).zfill(d);return [f(a),f(b)]
def du(h):
 d,u=1,0
 for _ in range(h):d,u=3*d+8*u,d+3*u
 return d,u
def main():
 c=times(4,inv(sq(pi)));rows=[]
 for m,N in [(5,4*10**16),(23,10**73)]:
  H=4*m;n=2*m+1;D0,U=du(H);ck(N>=2*D0,'bare alias threshold all lags');q=Q(1,4*m+2);cot=mul(trig(q,0),inv(trig(q,1)));lower=times(Q(1,n),plus(box(m),mul(c,cot)));upper=plus(lower,box(Q(1,n)));err=112*Q(U,N)**2+Q(10000,10**80)*(D0+3*U);hull=(lower[0]-err,upper[1]+err)
  if m==5:ck(hull[0]>Q(7016,10000),'universal all odd at least 4e16 >.7016')
  else:ck(hull[0]>Q(74724,10**5) and hull[1]<Q(76859,10**5),'all odd N>=1e73 narrow half-circle window')
  rows.append(dict(m=m,H=H,minimum_N=str(N),D_H=str(D0),u_H=str(U),ideal_lower=digits(lower),ideal_upper=digits(upper),certified_error_upper=digits(box(err),22)[1],literal_uniform_probability_enclosure=digits(hull,20)))
 d5,u5=du(6);d41,u41=du(5);ck(d5%5==1 and u5%5==0 and d41%41==1 and u41%41==0,'actual quadratic periods');ck(du(3)[0]%5==4 and du(3)[1]%5==0,'opposite frequency N5');k,z=11,-4
 for i in range(2):k,z=3*k-2*z,-4*k+3*z
 ck((k,z)==(235,-332) and (k+11)%82==(z+4)%82==0,'exact no midpoint scalar in N41 lag two');S=10**62;r=isqrt(5*S*S);phi=times(Q(1,2),plus(box(1),box(Q(r,S),Q(r+1,S))));C=lambda n:inv(sq(times(n,trig(Q(1,2*n),1))));p5=plus(box(Q(1,2)),times(Q(2,3),C(5)));r2=sq(times(Q(2,41),mul(trig(Q(13,41),1),inv(trig(Q(15,41),1)))));p41=plus(plus(box(Q(3,5)),times(Q(2,5),mul(phi,C(41)))),times(Q(-2,5),mul(inv(phi),r2)));ck(p5[0]>Q(77925,10**5) and p41[0]>Q(86193,10**5),'small exact native boundary-separated grids')
 return dict(method='pure rational outward interval arithmetic, alternating Machin arctans, integer square brackets, bounded Taylor remainders; large dimensions are uniform theorems, not diagonalized',universal=rows,small_N_bare_centers={'5':digits(p5),'41':digits(p41)},additional_literal_error_small_N={'5':'<2e-77','41':'<3e-75'})
if __name__=='__main__':print(json.dumps(main(),indent=2))
