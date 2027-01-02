"""Referee tests for sheared normalization, asymmetric parameter margins and linear no-gain."""
import math, json, itertools as it
import numpy as np
from fractions import Fraction as F
g=np.random.default_rng(42); budget=mat=counter=0
for dim in (2,3,5,8):
 for am,ap in it.product([F(1,5),F(2,5),F(3,5),F(4,5)],repeat=2):
  for eps in [F(1,100),F(1,60),F(1,40)]:
   for aa in [F(2,5),F(1,2),F(3,5)]:
    A,B=aa+eps,1-aa+eps; x,y=aa-2*eps,1-aa-2*eps
    for kk in [F(1,200),F(1,100),F(3,200),F(1,50)]:
     if not (A+B>1+kk and ap*A+kk<x<A and am*B+kk<y<B and x+B<1 and y+A<1 and (F(dim,2)+1)*(x+y)+min(x,y)>F(dim,2)+1):continue
     den=1+kk-x-y;qa=(A-x)/den;qb=(B-y)/den
     assert den>0 and 0<qa<1 and 0<qb<1 and qa+qb>1
     assert x*(1-ap)>kk and y*(1-am)>kk and A-kk>ap*A and B-kk>am*B
     budget+=1
for d in (2,3,5):
 for z in (.9,.1,.01,.001):
  for _ in range(50):
   u,_=np.linalg.qr(g.normal(size=(d-1,d-1)));v,_=np.linalg.qr(g.normal(size=(d-1,d-1)))
   dq=np.diag([z]+[1]*(d-2));B=u@dq@v.T
   a=g.normal();b0=v[:,0]+.02*g.normal(size=d-1);c=u[:,0]+.02*g.normal(size=d-1)
   A=np.block([[np.array([[a]]),b0[None,:]],[c[:,None],B]])
   if abs(np.linalg.det(A))<.2:continue
   P=np.linalg.solve(B.T,b0);Q=np.linalg.solve(B,c);schur=a-b0@Q
   X=g.normal(size=d); Y=g.normal(size=d)
   assert abs(X@A@Y-(schur*X[0]*Y[0]+(X[1:]+P*X[0])@B@(Y[1:]+Q*Y[0])))<1e-8
   assert abs(abs(schur*np.linalg.det(B))-abs(np.linalg.det(A)))<1e-10
   assert abs(np.linalg.inv(A).T[0,0]-1/schur)<1e-9;mat+=1
for hm in (F(1,5),F(1,2),F(4,5),F(1)):
 for hp in (F(1,5),F(1,2),F(4,5),F(1)):
  for k in (F(0),F(1,5),F(1,2),F(1)):
   if hm+hp<=1+k:
    assert min(1-hm+k,1)>=hp;counter+=1
print(json.dumps(dict(fully_asymmetric_vanishing_pivot_budgets=budget,
 nonsymmetric_variable_slow_pivot_normalization_and_shear_replays=mat,
 counterexample_linear_strip_resolution_tests=counter),indent=2))
