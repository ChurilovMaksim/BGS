#!/usr/bin/env python3
"""Independent matrix-level Schur and radial contour fixtures; not a native proof."""
import json
import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import gammaln

def check(x):
    if not x:
        raise ArithmeticError("independent parity Schur/radial check failed")

rng=np.random.default_rng(10282026)
def block(n,k,limit):
    A=np.zeros((n,n))
    B=np.zeros((n,k))
    deg=np.zeros(n,dtype=int); dsel=np.zeros(k,dtype=int)
    for _ in range(5*(n+k)):
        i=rng.integers(n)
        if rng.integers(2):
            j=rng.integers(k)
            if deg[i]<4 and dsel[j]<limit:
                B[i,j]+=1
                deg[i]+=1
                dsel[j]+=1
        else:
            j=rng.integers(n)
            if i==j:
                if deg[i]<=2:
                    A[i,j]+=2
                    deg[i]+=2
            elif deg[i]<4 and deg[j]<4:
                A[i,j]+=1
                A[j,i]+=1
                deg[i]+=1
                deg[j]+=1
    return 3*np.eye(n)-A/4,B/4

def combined(Pp,Bp,Pm,Bm,D):
    j=len(Pp)
    k=len(Pm)
    s=len(D)
    return np.block([[D,Bp.T,-Bm.T],[Bp,-Pp,np.zeros((j,k))],
                     [-Bm,np.zeros((k,j)),Pm]])

count=0; shift_count=0; min_schur=np.inf; min_full=np.inf
for _ in range(1320):
    j,k=[int(x) for x in rng.integers(1,31,size=2)]
    s=2*int(rng.integers(1,19))
    Pp,Bp=block(j,s,1);Pm,Bm=block(k,s,2)
    D=np.zeros((s,s))
    for i in range(0,s,2):
        D[i,i+1]=D[i+1,i]=rng.choice((-1,1))/4
    Kp=Bp.T@np.linalg.solve(Pp,Bp)
    Km=Bm.T@np.linalg.solve(Pm,Bm)
    check(eigvalsh(Kp)[-1]<=1/12+1e-12 and eigvalsh(Km)[-1]<=1/6+1e-12)
    check(eigvalsh(Kp)[0]>-1e-12 and eigvalsh(Km)[0]>-1e-12)
    S=D+Kp-Km
    sg=np.min(np.abs(eigvalsh(S))); min_schur=min(min_schur,sg)
    H=combined(Pp,Bp,Pm,Bm,D)
    fg=np.min(np.abs(eigvalsh(H))); min_full=min(min_full,fg)
    check(sg>=1/12-1e-12 and fg>=1/100)
    for mag in (0.002,0.16,1.,12.):
        t=rng.normal(size=j+k+s)
        t=t*mag/np.linalg.norm(t)
        delta=.003
        s0=delta/np.sqrt(delta**2+mag**2)
        y=s0*np.linalg.solve(H,t)
        z=t+1j*y
        check(np.linalg.norm(y)<=100*delta+1e-12)
        val=(z@H@z/2).imag
        check(abs(val-s0*mag**2)<1e-11*max(1,mag))
        shift_count+=1
    count+=1

# Saturated Schur graph in the admissible degree class, no native realization assumed:
# all four selected vertices have two minus incidences; both pure rows have four.
D=np.zeros((4,4))
for i in (0,2):D[i,i+1]=D[i+1,i]=.25
B=np.ones((2,4))*.25
S=D-B.T@np.linalg.solve(3*np.eye(2),B)
check(abs(np.min(np.abs(eigvalsh(S)))-1/12)<1e-14)

checks=0
for n in (1,2,3,4,16,64,127,500,1000):
    # normalized gamma formula check with a conservative dimension-independent constant
    L=np.log(2)+(n/2)*np.log(np.pi)-gammaln(n/2)+gammaln(n)
    check(L<=n*(np.log(10)+np.log(n)/2))
    checks+=1

print(json.dumps(dict(joint_schur_graph_controls=count,radial_shift_controls=shift_count,
    sharp_degree_class_schur_witness='1/12',radial_gamma_controls=checks,
    scope='Independent real matrix and radial identities; not a full continuum or native signed-trace proof.'),indent=2))
