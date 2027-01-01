#!/usr/bin/env python3
import json,math
from fractions import Fraction as Q
from pathlib import Path

def w(p,N):return 16*max(Q(0),1-4*abs(Q(p,N)-Q(3,2)))**2
checks=0;ratios=[]
for N in (10001,100001,1000001):
 for p in (math.ceil(1.73*N),round(1.735*N),math.floor(1.74*N)):
  for pp in (math.ceil(1.741*N),round(1.7425*N),math.floor(1.744*N)):
   L=pp-p;A=round(.45*L);B=L-A
   assert pp>math.floor(1.74*N) and L>0 and A!=B and min(A,B)>=.0004*N
   for a in (math.ceil(.42*N),math.floor(.45*N)):
    for b in (math.ceil(.42*N),math.floor(.45*N)):
     h1=p-a;h2=p-b;P1=a+L;P2=b+L;g=Q(7*N,4)-pp
     assert h1+P1==h2+P2==pp and h1>N and h2>N and min(P1,P2)>g
     assert P1+P2+2*g<N
     assert pp+N-P1-P2-g>Q(7*N,4)
     ratio=Q(P1*P2,N*N)*w(pp,N)/w(p,N)
     assert ratio>0
     ratios.append(float(ratio));checks+=1
out={'status':'PASS','exact_support_clock_controls':checks,'geometric_ratio_without_kappa_M_range':[min(ratios),max(ratios)],'scope':'finite period support and ratio only; linked Wiener/guard/multiplicity analytic proof separate'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
