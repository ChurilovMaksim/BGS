#!/usr/bin/env python3
"""Finite affine Fourier orbit blocks, fixed closed-word moments and continuum orbit quadrature."""
import itertools, json, math
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def equal(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr[k]=max(maxerr.get(k,0),err)
    if not np.allclose(x,y,atol=tol,rtol=tol):raise RuntimeError((k,err))
S=((3,2),(4,3)); Si=((3,-2),(-4,3))
def mv(A,k):return (A[0][0]*k[0]+A[0][1]*k[1],A[1][0]*k[0]+A[1][1]*k[1])
def w(x,y):
    # finite smoothness profile for finite check, annulus away identity
    u=(x*x+y*y-.16)/(.9**2-.16)
    return (16*u*u*(1-u)*(1-u))**4 if 0<u<1 else 0.
def orbit(k,R,L=28):
    out={0:w(k[0]/R,k[1]/R)}
    for sign,A in [(1,S),(-1,Si)]:
        z=k
        for d in range(1,L+1):
            z=mv(A,z); out[sign*d]=w(z[0]/R,z[1]/R)
    return out
def fun(x):
    return x*x/(1+x*x)
rows=[]
for R in [8,16,32,64,96]:
    weights={(x,y):w(x/R,y/R) for x in range(-R,R+1) for y in range(-R,R+1) if w(x/R,y/R)>0}
    remaining=set(weights); eigenvalues=[]
    groups=[]
    while remaining:
        k=remaining.pop(); group={0:k}
        for sg,A in [(1,S),(-1,Si)]:
            z=k
            for d in range(1,28):
                z=mv(A,z)
                if z in remaining:group[sg*d]=z;remaining.remove(z)
        ids=sorted(group)
        vals=np.array([weights[group[i]] for i in ids])
        eigenvalues.append(vals.sum());groups.append((ids,vals))
    direct=sum(fun(x) for x in eigenvalues)
    fiber=0.
    for k,v in weights.items():
        sw=sum(orbit(k,R).values())
        fiber+=v/sw*fun(sw)
    equal("infinite_rankone_fiber",direct,fiber)
    data={"R":R,"normalized_bounded_trace":direct/R**2,"orbit_count":len(groups)}
    if R<=16:
      for L in [0,1,2,4,8]:
        for p in [1,2,3,4]:
          matrix_moment=0.
          for ids,vals in groups:
            B=np.sqrt(vals[:,None]*vals[None,:])*(abs(np.array(ids)[:,None]-np.array(ids)[None,:])<=L)
            matrix_moment+=np.trace(np.linalg.matrix_power(B,p))
          walk=0.
          for k,v in weights.items():
            orb=orbit(k,R)
            for ds in itertools.product(range(-L,L+1),repeat=max(0,p-1)):
              if abs(sum(ds))>L:continue
              pos=0; term=v
              for d in ds:pos+=d;term*=orb.get(pos,0.)
              walk+=term
          equal("fixed_closed_word_moment",matrix_moment,walk)
    rows.append(data)
# Literal discrete orbit integral converges by frequency Riemann sum; check
# comparison at increasing R (no claim of evaluating actual nonlinear law).
print(json.dumps({"checks":counts,"maxerr":maxerr,"affine_orbit_law":rows},indent=2))
