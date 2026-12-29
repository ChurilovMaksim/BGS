#!/usr/bin/env python3
"""Independent Arb trig/phase quadrature redecision on same exact rational hybrid moments."""
from fractions import Fraction as Q
import argparse,runpy,contextlib,io,json
from flint import arb,ctx
from arb_input import A,ce,flo,ck
p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=256);args=p.parse_args();ctx.prec=args.bits
with contextlib.redirect_stdout(io.StringIO()):
 x=runpy.run_path('n32_balanced.py')
pi=arb.pi();lobe=A(x['lobe']);step=A(Q(1,1000));I=A(0);on=A(0);den_on=A(0);s=A(Q(7,2));M=A(Q(133,50));rr=A('1.0001')
def P(y):return 2*s/(s*s+y*y)
for j in range(1750):
 l=Q(21,20)+Q(j,1000);r=l+Q(1,1000);g=A(x['gg'](r));ck(g>0 and (l>=Q('2.1') or g>2),'endpoint geometry')
 a=3*A(l)/2;co=a.cos();sn=a.sin();den=g*g+A(Q(1,4));hr=(g*g-A(Q(1,4)))/den;hn=g/den
 top=max(co.upper(),(hr*co+hn*sn).upper())+3*step/2
 I+=step*max(A(0),(1-top).lower())
 on+=step*P(A(l))*(1-co+3*step/2)
 den_on+=step*P(A(r))**2*(1+A(l)**2/80)/M
inside=A('2.60')*(I-lobe/A('.7'))/pi
N=41**32;C=A('.5')+A('7.6105')*s*(1-s/N)/(s*s+A('.01'));H0=1-1/C;mis=H0-A('.0053')-2*A('.00223')-A('.0002');J0=rr**2*(1/s+s/80)/M
on=rr*on/pi;outside_den=rr**2*((1/s+s/80)/M-den_on/pi);gap=mis-on;ck(gap>0 and outside_den>0,'disjoint')
outside=gap**2/(2*outside_den);abs_gain=mis**2/(2*J0)
Hu=16-inside-outside;Ha=16-abs_gain;ck(Hu<A('13.464143') and Ha<A('14.469093'),'actual n32 bounds')
print(json.dumps({'inside_gain_lower_e12':flo(inside),'outside_gain_lower_e12':flo(outside),'radial_absolute_gain_lower_e12':flo(abs_gain),'H_signed_upper_e12':ce(Hu),'H_absolute_upper_e12':ce(Ha)},sort_keys=True,indent=2))
