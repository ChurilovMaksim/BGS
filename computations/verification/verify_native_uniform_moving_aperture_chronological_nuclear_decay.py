#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite moving mixed boundary, slope ratio, and amplitude product controls only."""
from fractions import Fraction as Q
import json
import math
import random
import numpy as np

rng=random.Random(20261230)
lam=3+math.sqrt(8)
# Exact mixed endpoint linearized fixtures in fixed bare eigenframe, with
# time-dependent tiny perturbations and two independent endpoints.
linear_checks=0
max_weight=0.0
for n in (1,2,4,8,16,32,64,100):
    weights=np.array([.5**j+.5**(n-j) for j in range(n+1)])
    for _ in range(5):
        A=np.zeros((2*(n+1),2*(n+1))); b=np.zeros(2*(n+1))
        A[0,0]=1; A[0,1]=1; b[0]=rng.uniform(-1,1)
        A[1,2*n]=1; A[1,2*n+1]=-2; b[1]=rng.uniform(-1,1)
        for j in range(n):
            mat=np.diag([lam,1/lam])+np.array([[rng.uniform(-1e-5,1e-5) for _ in range(2)] for _ in range(2)])
            A[2+2*j:4+2*j,2*j:2*j+2]=-mat
            A[2+2*j:4+2*j,2*j+2:2*j+4]=np.eye(2)
        z=np.linalg.solve(A,b).reshape(n+1,2)
        assert np.linalg.norm(A@z.ravel()-b,np.inf)<1e-11
        val=float(np.max(np.abs(z)/weights[:,None])); assert val<10
        max_weight=max(max_weight,val); linear_checks+=1

# Exact rational moving slope recurrences for symplectic near-cat shear fixtures.
def step(s,u):
    # [[1,u],[0,1]] L, determinant one
    a=3-2*u; b=-4+3*u; c=-2; d=3
    den=a+b*s
    return (c+d*s)/den, den
slope_checks=0
for n in (4,8,16,32,64):
    for _ in range(6):
        s=Q(0); ss=Q(0); ratio=Q(1); dif=Q(0); perturb=Q(0)
        for j in range(n):
            u=Q(rng.randint(-5,5),100000)
            delta=Q(rng.randint(-5,5),100000)*(Q(1,2)**j+Q(1,2)**(n-j))
            s,H=step(s,u); ss,Hs=step(ss,u+delta)
            assert Q(-73,100)<=s<=Q(-65,100) and Q(-73,100)<=ss<=Q(-65,100)
            if j: assert H>Q(11,2) and Hs>Q(11,2)
            ratio*=Hs/H; dif+=abs(s-ss); perturb+=abs(delta)
        assert dif<=2*perturb and Q(99,100)<ratio<Q(101,100)
        slope_checks+=n

# Derivative-distribution controls: encode all derivatives divided by factorial
# in a polynomial; the product bound is independent of the number of dates.
product_checks=0
for n in (2,10,50,100,300):
    for k in range(1,6):
        p=[Q(1)]+[Q(0)]*k
        for j in range(n+1):
            w=Q(1,2)**j+Q(1,2)**(n-j)
            # a_j<=1, every positive-order derivative <= w.
            f=[Q(rng.randint(0,10),10)]+[w/Q(math.factorial(s)) for s in range(1,k+1)]
            p=[sum(p[i]*f[s-i] for i in range(s+1)) for s in range(k+1)]
        assert p[k]*math.factorial(k) <= (1+Q(4))**k
        product_checks+=1

assert Q(299,100)+Q(399,100)*Q(65,100)>Q(11,2)
assert Q(4,10)**2*Q(11,2)<1
assert Q(95,100)/Q(29,10)>Q(32,100)
print(json.dumps({'moving_linear_boundary_checks':linear_checks,'max_normalized_boundary_displacement':round(max_weight,8),
 'exact_rational_slope_steps':slope_checks,'moving_amplitude_product_derivative_checks':product_checks,
 'scale_margins':'PASS','scope':'finite moving linear, slope, and derivative controls; not the analytic theorem'},sort_keys=True, indent=2))
