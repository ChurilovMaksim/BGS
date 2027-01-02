import json, math, random
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=random.Random(260102); alpha=.13
nodes, weights=leggauss(16)
# Actual nonlinear test model: p_s=u-2q; p_u=s+q+alpha*q².
# q solves alpha*q²+3*q+(s-u)=0, chosen small branch.
def q(u,s): return -2*(s-u)/(3+math.sqrt(9-4*alpha*(s-u)))
def rho(u,s): return 1/(3+2*alpha*q(u,s))
def Ss(u,Y): return u*Y-Y*Y
def Su(s,Z): return s*Z+Z*Z/2+alpha*Z**3/3
def gamma(u,s):
 Q=q(u,s); return Ss(u,Q)-Su(s,Q)
def phase(u,s,Y,Z): return Su(s,Z)-Ss(u,Y)+gamma(u,s)
def amp(u,s): return 1/math.sqrt(rho(u,s))
def area(u1,s1,u2,s2):
 return (u2-u1)*(s2-s1)/4*sum(w*v*rho((u1+u2+(u2-u1)*a)/2,(s1+s2+(s2-s1)*b)/2) for a,w in zip(nodes,weights) for b,v in zip(nodes,weights))
errors={k:0. for k in ('gauge','phase','density','complex_kernel','rank_one','correction_shrink')}; checks=0
for _ in range(160):
 u1,s1,u2,s2,Y1,Z1,Y2,Z2=[rng.uniform(-.15,.15) for j in range(8)]
 j=area(u1,s1,u2,s2); g=gamma(u1,s1)+gamma(u2,s2)-gamma(u1,s2)-gamma(u2,s1)
 errors['gauge']=max(errors['gauge'],abs(g+j)); checks+=1
 p=phase(u1,s1,Y1,Z2)+phase(u2,s2,Y2,Z1); pT=phase(u1,s2,Y1,Z1)+phase(u2,s1,Y2,Z2)
 errors['phase']=max(errors['phase'],abs(p-pT+j)); checks+=1
 A=amp(u1,s1)*amp(u2,s2); AT=amp(u1,s2)*amp(u2,s1); jac=rho(u1,s2)*rho(u2,s1)/(rho(u1,s1)*rho(u2,s2))
 errors['density']=max(errors['density'],abs(A-math.sqrt(jac)*AT)); checks+=1
 N=rng.choice([41,101,401]); lhs=A*np.exp(2j*np.pi*N*p); rhs=math.sqrt(jac)*AT*np.exp(2j*np.pi*N*(pT-j))
 errors['complex_kernel']=max(errors['complex_kernel'],abs(lhs-rhs)); checks+=1
 K=lambda a,b:amp(u1,s1)*np.exp(2j*np.pi*N*phase(u1,s1,a,b))
 errors['rank_one']=max(errors['rank_one'],abs(K(Y1,Z1)*K(Y2,Z2)-K(Y1,Z2)*K(Y2,Z1))); checks+=1
 def c(u,s,Y,Z): return math.sin(u+2*s+Y+Z)+u*Z+s*Y+Y*Z
 for r in (.1,.01,.001,.0001):
  a,b,d,e,f,g,h,i=[r*x for x in (u1,s1,u2,s2,Y1,Z1,Y2,Z2)]
  delta=c(a,b,f,i)+c(d,e,h,g)-c(a,e,f,g)-c(d,b,h,i)
  errors['correction_shrink']=max(errors['correction_shrink'],abs(delta)/r); checks+=1
assert all(errors[k]<1e-10 for k in ('gauge','phase','density','complex_kernel','rank_one'))
assert errors['correction_shrink']<10
print(json.dumps({'scope':'finite nonlinear model leaf phases and rank-one/crossed identities only; not native orbit transfer','checks':checks,'max_errors':errors},indent=2))
