#!/usr/bin/env python3
"""Independent reference coefficients, exact prefix cancellation and actual finite Blaschke heat cap."""
import json
from collections import Counter
import mpmath as mp
mp.mp.dps=75;C=Counter();E={}
def ck(b,k):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def err(x,k,t=mp.mpf('1e-55')):
 E[k]=max(abs(float(x)),E.get(k,0));ck(abs(x)<t,k)
def conv(a,b,m):
 return [sum(a[i]*b[j-i] for i in range(max(0,j-len(b)+1),min(j,len(a)-1)+1)) for j in range(m+1)]
for n in [5,11,23,41]:
 for beta in [mp.mpf(1)/2,mp.mpf(2),mp.mpf(5),mp.mpf(10)]:
  R=2*n;d=4*mp.sinh(beta/(2*n))**2;G=[mp.exp(-beta)*mp.sinh(beta*j/n)/mp.sinh(beta/n) for j in range(R+1)];M=[mp.exp(-beta)]+[d*g for g in G[1:]]
  num=[1,-2,1];x=mp.exp(beta/n);D=conv([x**j for j in range(R+1)],[x**(-j) for j in range(R+1)],R);ref=conv(num,D,R)
  for j in range(1,R+1):
   err(ref[j]*mp.exp(-beta)-M[j],'exterior_pointwise_reference');err(M[j]/d-sum((j-k)*M[k] for k in range(j)),'prefix_including_origin_cancels');ck(abs(M[j]/d-sum((j-k)*M[k] for k in range(1,j)))>mp.mpf('1e-5'),'dropping_b0_fails')
  for typ in range(3):
   th=[[mp.mpf(2)*mp.pi*j/n for j in range(n)],[mp.sqrt(3)*j**2 for j in range(n)],[mp.mpf(0)]*n][typ];A=mp.exp(beta/(2*n));q=1/A;g=[mp.exp(-beta/2)]+[mp.mpf(0)]*R
   for v in th:
    e=mp.exp(1j*v);one=[1]+[(q-A)*q**(j-1)*e**j for j in range(1,R+1)];g=conv(g,one,R)
   b=[abs(x)**2 for x in g]; ck(sum(b)<1+mp.mpf('1e-50') and sum(j*v for j,v in enumerate(b))<n+mp.mpf('1e-50'),'true_partial_mass_and_winding')
   H=lambda j:j+b[j]/d-sum((j-k)*b[k] for k in range(j))
   w=lambda j:16*max(mp.mpf(0),1-4*abs(mp.mpf(j)/n-mp.mpf(3)/2))**2
   HV=sum(w(j)*H(j) for j in range(R+1))/n**2; cap=sum(w(j) for j in range(R+1))/n+mp.mpf(64)/(5*beta**2)
   ck(HV>=-mp.mpf('1e-48') and HV<=cap+mp.mpf('1e-48'),'positive_actual_heat_canonical_upper')
   J=[b[k]-M[k] for k in range(R+1)];rem=sum(w(j)*(J[j]/d-sum((j-k)*J[k] for k in range(j))) for j in range(R+1))/n**2;err(HV-(sum(j*w(j) for j in range(R+1))/n**2+rem),'raw_prefix_reference_identity',mp.mpf('1e-55'))
print(json.dumps({'counts':dict(C),'errors':E,'scope':'Blaschke/Green transfer and matched reference exact finite controls; not a computation of the W6 monodromies'},indent=2))
