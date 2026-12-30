#!/usr/bin/env python3
"""Independent hyperbolic coarea, determinant at literal coupling and order bookkeeping."""
import json,itertools
from collections import Counter
import numpy as np,mpmath as mp
r=np.random.default_rng(501138);counts=Counter();errors={}
def ok(b,k):
 if not b:raise ArithmeticError(k)
 counts[k]+=1
def err(x,k,t=1e-9):
 errors[k]=max(abs(float(x)),errors.get(k,0));ok(abs(x)<t,k)
mp.mp.dps=145;t=mp.mpf('1e-80');J=mp.matrix([[0,1],[-1,0]]);L=mp.matrix([[3,-4],[-2,3]]);alpha=mp.mpf('.37')
def G(q,p):
 z=lambda q:(1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
 return mp.cos(14*mp.pi*q)+z(q)/10+z(q)*mp.sin(2*mp.pi*q)/100+z(q+mp.mpf('.5'))*mp.cos(2*mp.pi*p-alpha)/100-mp.mpf('.1')
res=[]
for q,p in itertools.product([mp.mpf(0),mp.mpf('.5')],repeat=2):
 H=mp.matrix([[mp.diff(lambda v:G(v,p),q,2),mp.diff(lambda x:mp.diff(lambda y:G(x,y),p),q)],[mp.diff(lambda x:mp.diff(lambda y:G(x,y),p),q),mp.diff(lambda v:G(q,v),p,2)]])
 DX=-J*H/(2*mp.pi);F=DX*L;res.append(F[0,0]+F[1,1])
der=-sum(res)/16;err(abs(der-10*mp.pi),'analytic_literal_Hessian_coefficient',1e-100);approx=sum(1/(4+t*v) for v in res);ok(-16*t<-(approx-1)/2<-15*t,'linearized_literal_negative_interval')
S=np.array([[3.,4.],[2.,3.]]);I=np.eye(2)
def prod(Z):
 A=I
 for T in Z: A=T@A
 return A
for m in range(1,7):
 for bits in itertools.product([0,1],repeat=m-1):
  dates=np.diff([0]+[i+1 for i,b in enumerate(bits) if b]+[m]);k=len(dates)
  for rep in range(2):
   AA=[prod([np.array([[1,.016*np.cos(r.normal())],[0,1.]])@S for _ in range(p)]) for p in dates];P=prod(AA);D=np.zeros((2*k,2*k))
   for i in range(k):
    D[2*i:2*i+2,2*i:2*i+2]+=AA[i];j=(i+1)%k;D[2*i:2*i+2,2*j:2*j+2]-=I
   rel=abs(abs(np.linalg.det(D))/abs(np.linalg.det(P-I))-1);err(rel,'all_positive_partition_cyclic_determinant',3e-7);ok(abs(np.linalg.det(P-I))>=(1-1/5)**2*5**m,'arbitrary_centers_uniform_positive_cone')
 for nm in range(1,m+1):
  S0=sum((-0.5)**len(A) for k in range(1,nm+1) for A in itertools.combinations(range(nm),k));err(S0-(.5**nm-1),'signed_all_complete_subsets')
for H in range(1,6):
 for h in range(H+1):
  ok(3*h+2*(H-h)+3<=3*H+3,'hierarchy_derivative_orders')
print(json.dumps({'counts':dict(counts),'errors':errors,'scope':'stable actual Hamiltonian sign and independent complex trace ingredients; not an asymptotic proof from numerical propagation'},indent=2))
