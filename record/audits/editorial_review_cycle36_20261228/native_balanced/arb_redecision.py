#!/usr/bin/env python3
"""Independent Arb quadrature and contact comparison at exact literal finite n30/31."""
from fractions import Fraction as Q
import argparse,json
from flint import arb,ctx
from arb_input import gauge,A,ck,ce
def run():
 pi=arb.pi();k=A(Q(5,41));r=(-k).exp();J=A(0)
 for j in range(5000):
  l=A(Q(j,100));right=A(Q(j+1,100));y=l.union(right)
  W=min(A(16),(1153/(1+l*l)+4801/(1+l*l)**A(Q(3,2))).upper())
  # Direct interval sine over each complete cell, with upper absolute sine.
  G=min(A(Q(97,50))**2,((1+right*right)/64).upper(),((A(Q(41,40))**2)*((1-r)**2+4*r*(k*y/2).sin().abs_upper()**2)).upper())
  J+=W*G/100
 R=A(50);fp=2*1153/R**3+3*4801/R**4
 tail=A(Q(41,40))**2*((1+r*r)*(1153/R+4801/(2*R*R))+2*r*fp/(k*k))+A('.04')
 J=(J+tail)/pi
 ck(J<A('123.47'),'independent Arb J')
 rows=[]
 for n in (30,31):
  N=41**n;T=5*N//41;s=A(Q(N,10**80));E,g,delta=gauge(n);L=10**({30:19,31:22}[n]);kap=s*s*T
  u=A(Q(82,5))*pi*E/4;v2=(A(Q(41,5))*g)**2;Y=A(Q(41,5))*180*kap/A(L).sqrt()
  lin=2*((1+8*n)*(u+Y)+A('1.151')*s);rem=A('16.8')*(8*n+1)*(u+v2);D=lin+rem;H=J*D/(1-A('1.94')*D)+A('1e-13')
  ck(H<A({30:'1.773e-8',31:'.001428822'}[n]),'independent Arb first return')
  rows.append({'n':n,'linear_upper_e18':ce(lin,18),'remainder_upper_e18':ce(rem,18),'D_upper_e18':ce(D,18),'H_upper_e12':ce(H,12)})
 return {'J_upper_e12':ce(J,12),'levels':rows}
p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=256);args=p.parse_args();ctx.prec=args.bits
print(json.dumps(run(),sort_keys=True,indent=2))
