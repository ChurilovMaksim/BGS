#!/usr/bin/env python3
"""Independent floating geometric Gram and finite exact structural checks."""
import math,cmath,itertools,json
from collections import Counter
import numpy as np
from fractions import Fraction as Q
C=Counter(); worst_gap=1e16;worst_row=0.;worst_reco=0.
def req(x,s):
    if not x:raise ArithmeticError(s)
    C[s]+=1
for n in range(3,62,2):
    j=np.arange(n);D=np.cos(2*np.pi*(j+1/8)/n);delta=D-np.roll(D,-1)
    diff=delta[:,None]-delta[None,:]
    gap=min(abs(diff[a,b]) for a in range(n) for b in range(a))
    req(gap*n**3>=8-1.e-7,"resolved_cyclic_gap")
    worst_gap=min(worst_gap,gap*n**3)
    M=3*n**4
    G=np.eye(n,dtype=complex);mask=~np.eye(n,dtype=bool)
    # G[j,k]=mean conjugate V_j V_k; choose negative of diff.
    G[mask]=np.expm1(-1j*M*diff[mask])/(M*np.expm1(-1j*diff[mask]))
    rows=np.max(np.sum(abs(G-np.eye(n)),axis=1));worst_row=max(worst_row,float(rows))
    req(rows<.5 and np.linalg.norm(G-G.conj().T)<1.e-11,"normalized_Gershgorin")
    req(np.min(np.linalg.eigvalsh(G))>.5,"sampling_frame_lower")
    if n<=11:
        l=np.arange(M)
        U=np.exp(1j*delta[:,None]*l[None,:])
        A=np.linalg.solve(G,U.conj()/M)
        e=np.linalg.norm(A@U.T-np.eye(n),ord=np.inf)
        worst_reco=max(worst_reco,float(e))
        req(e<2.e-8 and np.max(np.sum(abs(A),axis=1))<2,"explicit_edge_filter_and_l1")
        req(abs(np.sum(D))<1e-12 and abs(D@D-n/2)<1e-12,"true_diagonal_HS")
# Exact signed Givens telescoping in a noncommuting rational subgroup:
A=((Q(3,5),Q(-4,5)),(Q(4,5),Q(3,5)))
B=((Q(1),Q(0)),(Q(0),Q(-1)))
I=((Q(1),Q(0)),(Q(0),Q(1)))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def vv(a,v):return tuple(sum(a[i][j]*v[j] for j in range(2)) for i in range(2))
v=(Q(7,25),Q(24,25))
for n in range(1,8):
    for word in itertools.product((A,B),repeat=n):
        z=[Q(0),Q(0)];p=I
        for g in word:
            w=vv(g,v);d=vv(p,tuple(w[j]-v[j] for j in range(2)));z=[a+b for a,b in zip(z,d)];p=mm(p,g)
        pv=vv(p,v)
        req(tuple(z)==tuple(pv[j]-v[j] for j in range(2)),"telescoping_original_vector_not_transported")
# Exact quotient domination on arbitrary sampled subsets finite finite-fiber analog.
for mask in range(1<<12):
    E=[k for k in range(12) if (mask>>k)&1]
    req(Q(len({k%4 for k in E}),4)<=3*Q(len(E),12),"finite_fiber_Haar_domination")
print(json.dumps({'scope':'independent geometric numerical control with explicitly recomputed sampling and exact rational telescope/fibre stress tests; not a universal proof','checks':dict(C),'total':sum(C.values()),'scaled_minimum_gap':worst_gap,'largest_Gram_row_error':worst_row,'max_explicit_reconstruction_error':worst_reco},sort_keys=True))
