#!/usr/bin/env python3
"""Exact bare even-period mesh and finite paired periodic drift telescope.
Literal nonlinear extension is analytic via the actual Hölder conjugacy, not simulated."""
from fractions import Fraction as F
import math,json
import numpy as np
rng=np.random.default_rng(20270102)
S=((3,4),(2,3)); Si=((3,-4),(-2,3)); I=((1,0),(0,1))
counts={}; maxerr={}
def equal(k,x,y):
    counts[k]=counts.get(k,0)+1
    if x!=y:raise RuntimeError((k,x,y))
def upper(k,x,y,tol=1.e-10):
    counts[k]=counts.get(k,0)+1;maxerr[k]=max(maxerr.get(k,0),float(x-y))
    if x>y+tol:raise RuntimeError((k,x,y))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][k]*x[k] for k in range(2)) for i in range(2))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def power(A,t):
    X=I
    for _ in range(t):X=mm(X,A)
    return X
def mod1(x):return x%1
def distshort(v):return tuple((a+F(1,2))%1-F(1,2) for a in v)
def nearest(x):return (x.numerator*2+x.denominator)//(2*x.denominator)
def meshroot(M,x):
    n=tuple(nearest(z) for z in mv(M,x)); d=det(M)
    return tuple(F(v,d) for v in mv(adj(M),n))
lam=3+2*math.sqrt(2); rows=[]
for n in range(1,8):
    N=41**(2*n); R=41**n; t=math.ceil(.8*math.log(N)/math.log(lam)); m=2*t
    A=power(S,t); B=power(Si,t);M=sub(A,B); C=sub(power(S,m),I)
    equal("unimodular",det(A),1)
    equal("even_mesh_matrix_identity",mm(A,M),C)
    x=(F(3,17),F(5,19)); v=(F(3,4),F(-2,5)); y=tuple(x[i]+v[i]/R for i in range(2))
    xp,yp=meshroot(M,x),meshroot(M,y)
    for p,target in [(xp,x),(yp,y)]:
        check=mv(C,p)
        equal("exact_periodic_root",tuple(z.denominator for z in check),(1,1))
        err=max(abs(p[i]-target[i]) for i in range(2))
        upper("mesh_norm",float(err),4*lam**(-t))
    p0=tuple(mod1(z) for z in xp);q0=tuple(mod1(z) for z in yp)
    dx=distshort(tuple(q0[i]-p0[i] for i in range(2)))
    if dx==(0,0):raise RuntimeError("paired roots not distinct")
    err=float(max(abs(R*dx[i]-v[i]) for i in range(2)))
    upper("scaled_plateau_approach",err,8*R*lam**(-t))
    p,q=p0,q0; mark=[]; drift=[]; bvals=[]
    for d in range(m):
        dif=distshort(tuple(q[i]-p[i] for i in range(2)))
        mark.append(int(max(abs(R*dif[i]-v[i]) for i in range(2))<=F(1,4)))
        # arbitrary bounded scalar on the actual finite pair cycle
        bvals.append(math.sin(2*math.pi*float(p[0]+q[1]))+.3*math.cos(2*math.pi*float(p[1]-q[0])))
        p=tuple(mod1(z) for z in mv(S,p));q=tuple(mod1(z) for z in mv(S,q))
    equal("cycle_closure",(p,q),(p0,q0))
    drift=[bvals[(d+1)%m]-bvals[d] for d in range(m)]
    upper("cycle_telescope",abs(sum(drift)),1e-10)
    if mark[0]!=1:raise RuntimeError((N,t,err))
    eps_required=max(mark[d]-drift[d] for d in range(m))
    upper("drift_cycle_lower",sum(mark)/m,eps_required)
    rows.append({"N":str(N),"period":m,"scaled_relative_error":err,"positive_plateau_visits":sum(mark),"uniform_drift_lower":sum(mark)/m})
print(json.dumps({"checks":counts,"maxerr":maxerr,"actual_bare_exact_mesh":rows},indent=2))
