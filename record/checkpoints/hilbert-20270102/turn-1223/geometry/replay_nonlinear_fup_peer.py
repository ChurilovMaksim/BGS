"""Exact slow Schur/Poisson, genuine nonlinear freezing, slanted hard holes, and singular-pivot packet controls."""
import itertools,random,math,json,collections
from fractions import Fraction as F
import numpy as np
import sympy as sp
r=random.Random(921909);cnt=collections.Counter()
for d in range(2,7):
 for k in range(43):
  while True:
   A=sp.Matrix(d,d,[r.randrange(-3,4) for _ in range(d*d)])
   if A.det()!=0 and A[1:,1:].det()!=0:break
  a=A[0,0];b=A[0,1:].T;c=A[1:,0];B=A[1:,1:]
  S1=sp.eye(d);S2=sp.eye(d)
  S1[1:,0]=B.T.inv()*b;S2[1:,0]=B.inv()*c
  T=sp.diag(a-(b.T*B.inv()*c)[0],B);assert S1.T*T*S2==A
  J=sp.zeros(2*d);J[:d,d:]=A;J[d:,:d]=-A.T;K=J.inv()
  assert K[d:,:d]==A.inv() and K[:d,d:]==-A.T.inv()
  assert A.inv()[0,0]==B.det()/A.det()
  cnt['exact_slow_schur_and_bracket_matrices']+=1
# Exact mixed Hessian freezing for genuine cross-channel quartic phase on dyadic cells.
for d in (2,3,5,7):
 for k in range(160):
  u=[r.randrange(-2,3) for _ in range(d)];v=[r.randrange(-2,3) for _ in range(d)]
  x,y=([F(r.randrange(-9,10),10) for _ in range(d)] for z in range(2))
  eta=F(1,2**r.randrange(3,10));dx,dy=([r.choice([-eta,0,eta]) for _ in range(d)] for z in range(2))
  dot=lambda a,b:sum(c*z for c,z in zip(a,b))
  a,b,s,t=dot(u,x),dot(v,y),dot(u,dx),dot(v,dy)
  rem=(a+s)**2*(b+t)**2-(a+s)**2*b*b-a*a*(b+t)**2+a*a*b*b-4*a*b*s*t
  assert rem==2*a*s*t*t+2*b*t*s*s+s*s*t*t
  assert abs(rem)<=10*(2*d)**4*eta**3;cnt['true_cross_phase_cubic_remnants']+=1
for d in (2,3,10,31,100,999):
 for alpha in (F(1,3),F(2,3),F(99,100),F(999,1000)):
  for sigma in (F(501,1000),F(3,4),F(1),F(8)):
   A=F(1,2)+min((sigma-F(1,2))/4,(1-alpha)/(16*(1+alpha)),F(1,16*(d+3)))
   B=alpha*A;theta=(max(B,F(d+2,2*(d+3)))+1-A)/2
   q=(F(1,2)+min(1,(A-theta)/(1-2*theta)))/2
   assert A<sigma and theta>B and 1-A-theta>0
   assert (d+3)*theta>F(d,2)+1 and (d+1)*theta>F(d,2)
   assert F(1,2)<q<1 and q*(1-2*theta)<A-theta
   cnt['strict_DJN_HS_Cotlar_budgets']+=1
# Shear can move the requested query-line, yet a sufficiently small subsegment recovers a genuine box.
for den in (2,3,4,7):
 alpha=F(den-1,den)
 for u,v in itertools.product(range(1,9),repeat=2):
  slope=F(u,3);nu=F(1,v+2);z=nu/(20*(1+slope));eta=z**den
  for x in range(1,8):
   w=F(x,8);l=w**den
   original=(nu*eta*l,nu*(z*w)**(den-1))
   width=original[0]/4;height=original[1]/4
   for pos in (-1,1):
    for fx in (-1,1):
     for fy in (-1,1):
      delta=pos*slope*eta*l/2+fx*slope*width/2+fy*height/2
      assert abs(delta)<original[1]/2
      cnt['exact_slanted_line_subbox_corners']+=1
# Actual Gaussian packet covariance under a nonseparable invertible bilinear transform with singular slow block.
for z in (-3,-1,1,3):
 A=np.array([[z,2.],[-1.,0.]]);Ai=np.linalg.inv(A).T;assert Ai[0,0]==0
 for sigma in (.55,.75,.91,1.15):
  for h in (1e-3,1e-5,1e-8,1e-12):
   G=Ai@np.diag([h**(2-2*sigma),h*h])@Ai.T
   sd=math.sqrt(G[0,0]);assert abs(sd/h-.5)<1e-12
   prob=math.erf(h**sigma/(math.sqrt(2)*sd))
   if sigma<1:assert prob>.98
   else:assert prob<.53
   cnt['actual_Fourier_Gaussian_crossed_pivot_guards']+=1
print(json.dumps(dict(sorted(cnt.items())),indent=2))
