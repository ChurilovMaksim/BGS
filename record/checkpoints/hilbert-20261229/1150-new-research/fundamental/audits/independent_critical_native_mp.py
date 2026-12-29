import json, random
from fractions import Fraction as Q
from itertools import product
import sympy as sy
import numpy as np
rng=random.Random(17029108);ng=np.random.default_rng(17029108)
rankone=resolvent=cost=mp=features=geometric=guard=0;worst=0
for d in range(1,7):
 for m in range(1,8):
  A=sy.Matrix(m,d,[rng.randrange(-3,4) for _ in range(m*d)]);S=A.T*A/m
  for l in (sy.Rational(1,3),sy.Rational(5,2)):
   G=(S+l*sy.eye(d)).inv(); summ=0
   for i in range(m):
    row=A.row(i).T; Gi=(S-row*row.T/m+l*sy.eye(d)).inv(); b=(row.T*Gi*row)[0]/m
    assert G==Gi-Gi*row*row.T*Gi/(m*(1+b));rankone+=1
    summ+=b/(1+b)
   assert d-l*G.trace()==summ;resolvent+=1
   x=sy.Matrix([rng.randrange(-2,3) for _ in range(d)])
   if S.det()!=0:
    w=A*S.inv()*x;assert A.T*w/m==x and (w.T*w)[0]/m==(x.T*S.inv()*x)[0];cost+=1
    assert (x.T*(S.inv()-G)*x)[0]>=0
# Actual dependent Haar candidate features F = scaled (Re(U),Im(U)).
# Compare only the regularized trace, no assertion of an iid-entry sharp lower edge.
for n in (3,5,7):
 l=2*n*n
 for alpha in (.78,1.,1.4,2.2):
  m=int(alpha*l)+1; X=[]
  for i in range(m):
   A=ng.normal(size=(n,n))+1j*ng.normal(size=(n,n));q,r=np.linalg.qr(A);q=q*np.exp(-1j*np.angle(np.diag(r)))
   v=np.sqrt(2*n)*np.r_[q.real.flatten(),q.imag.flatten()];assert abs(v@v-l)<1e-10;features+=1;X.append(v)
  X=np.array(X);ev=np.linalg.eigvalsh(X.T@X/m);rho=l/m
  for z in (.1,.45,1.3):
   mean=np.mean(1/(ev+z)); pred=2/((1-rho+z)+np.sqrt((1-rho+z)**2+4*z*rho))
   assert abs(z*rho*pred**2+(z+1-rho)*pred-1)<1e-13
   gap=abs(mean-pred);worst=max(worst,gap);assert gap<.3;mp+=1
# Exact stress of split lower bound over unit circle with both cancellation signs.
for pp in range(1,32):
 z=Q(pp,32);e=(1-z*z)/(1+z*z);y=2*z/(1+z*z)
 for c,B,a,sg in product((Q(1,3),Q(1,2),Q(1)),(Q(1),Q(3),Q(8)),(Q(1,15),Q(1,5)),(-1,1)):
  # lower covariance a*y² + measured second-sample L¹ from a single opposing row
  obs=a*y*y+(c*e+sg*B*y)**2
  threshold=min(Q(1,2),c/(8*(B+1)))
  assert (e*e+y*y)==1 and obs>=min(a*threshold**2,(c/4)**2);geometric+=1
# Isotropy alone with exact row norm near square need not have full rank; even a target direction may be missed.
for L in range(2,30):
 m=2*L;assert Q(L-1,L)**m>Q(1,20);guard+=1
print(json.dumps(dict(exact_rankone_resolvent_updates=rankone,exact_trace_master_relations=resolvent,exact_empirical_minimum_norm_costs=cost,true_dependent_unitary_rows=features,dependent_feature_MP_ridge_checks=mp,largest_ridge_discrepancy=float(worst),two_sample_lower_edge_mixed_cancellation_controls=geometric,isotropy_only_countermodel_dimensions=guard),sort_keys=True,indent=2))
