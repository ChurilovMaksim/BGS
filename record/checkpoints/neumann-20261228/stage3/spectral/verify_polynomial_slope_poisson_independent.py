#!/usr/bin/env python3
"""Finite modular and probabilistic controls, not proofs of Egorov/nonstationary phase or the physical limit."""
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,isqrt
import json
import numpy as np
if not __debug__: raise RuntimeError("fail closed: run without -O/-OO")
c={}
def ck(b,k):
    if not b: raise ValueError(k)
    c[k]=c.get(k,0)+1
A=((1,0),(0,1),(1,1))
for k,l in combinations(A,2): ck(abs(k[0]*l[1]-k[1]*l[0])==1,"native_anchor_unimodular")
ck(F(10**6,10**80)<F(1,3200),"true_kick_error_margin")
for u,v in product(range(-19,20),repeat=2):
    if (u,v)==(0,0): continue
    a=[h for h in A if 64*(u*h[1]-v*h[0])**2>=u*u+v*v]
    ck(len(a)>=2,"uniform_scalar_anchor_pair")
    for n in (3,5,9):
        for x,y in product(range(n),repeat=2):
            if x or y: ck(any((x*i+y*j)%n for i,j in a),"every_nonzero_cyclic_displacement_detected")
dirs=[k for k in product(range(-5,6),repeat=2) if gcd(*k)==1 and (k[0]>0 or k[0]==0<k[1])]
for n in (3,5,7,9,10,15,21,25,27,33):
    G=list(product(range(n),repeat=2)); lines={}
    for k in dirs:
        a,b=k; ctr=(a+2*b)%n
        L={(x,y) for x,y in G if (x*a+y*b-ctr)%n==0}; lines[k]=L
        x,y=next(iter(L)); trav=[((x+t*b)%n,(y-t*a)%n) for t in range(n)]
        ck(len(L)==n and set(trav)==L,"primitive_line_exact_parameterization")
        p1=n//gcd(n,b);p2=n//gcd(n,a);ck(max(p1,p2)**2>=n and p1*p2//gcd(p1,p2)==n,"unconditional_coordinate_spread")
        g=max(p1,p2); coord=0 if p1>=p2 else 1
        for radius in (0,1,2):
            count=sum(min(w[coord],n-w[coord])<=radius for w in L)
            ck(F(count,n)<=F(2*radius,n)+F(1,g),"near_zero_mass_bound")
        for p,q in ((1,0),(0,1),(1,-1),(2,3),(-1,4)):
            obs=sum(np.exp(2j*np.pi*(p*x+q*y)/n) for x,y in L)/n
            ck(abs(abs(obs)-(1 if (a*q-b*p)%n==0 else 0))<1e-10,"exact_chord_spatial_fourier_character")
        if n>2*max(abs(a),abs(b)) and max(abs(a),abs(b))>2 and abs(a)+abs(b)<n:
            ck((a*0-b*1)%n!=0 and (a*1-b*0)%n!=0,"high_normal_kills_fixed_axis_modes")
    for k,l in combinations(dirs,2):
        det=k[0]*l[1]-k[1]*l[0]
        if det:
            ck(len(lines[k]&lines[l])<=gcd(n,abs(det)),"composite_intersection_smith_bound")
# Fixed independent actual unitary matrix (not a surrogate assumption for the limit).
rng=np.random.default_rng(12872049); n=3
u,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
x=np.roll(np.eye(n,dtype=complex),1,axis=0); z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
W=[np.linalg.matrix_power(x,a)@np.linalg.matrix_power(z,b) for a,b in product(range(n),repeat=2) if a or b]
Q=np.array([[np.trace(V.conj().T@u@U@u.conj().T)/n for U in W] for V in W])
T=np.abs(Q)**2;D=len(W)
ck(np.max(np.abs(Q.conj().T@Q-np.eye(D)))<1e-12 and np.max(np.abs(T.sum(0)-1))<1e-12 and np.max(np.abs(T.sum(1)-1))<1e-12,"true_weyl_adjoint_unitary")
for m in (1,2,3,4):
    total=0;marg=np.zeros(D); first=np.zeros((D,D))
    for word in product(range(D),repeat=m):
        prodmat=np.eye(D,dtype=complex); p=1
        for i,k in enumerate(word):
            A=np.zeros_like(Q); A[k]=Q[k]; prodmat=prodmat@A; p*=T[k,word[(i+1)%m]]
        ck(abs(abs(np.trace(prodmat))**2-p)<3e-13,"rank_one_closed_quantum_product")
        total+=p; marg[word[0]]+=p
        if m>=2:first[word[0],word[1]]+=p
    ck(abs(total-np.trace(np.linalg.matrix_power(T,m)))<1e-11 and np.max(np.abs(marg-np.diag(np.linalg.matrix_power(T,m))))<1e-11,"exact_closed_normalizer_marginal")
    if m>=2: ck(np.max(np.abs(first-T*np.linalg.matrix_power(T,m-1).T))<1e-11,"closed_to_open_single_guard_factor")
ck(np.max(np.abs(T@T-np.abs(Q@Q)**2))>1e-2,"pinched_not_free_power_negative_control")
# Exhaustive rational cylinder check with a nonreversible circulant jump/reset chain.
D=5;p=F(1,3)
def t(h,v,w): return p**h*int((v-w-h)%D==0)+(1-p**h)/D
m=5; Z=sum(t(m,i,i) for i in range(D))
for x,y,z in product(range(D),repeat=3):
    left=sum(t(1,x,y)*t(1,y,z)*t(1,z,a)*t(1,a,b)*t(1,b,x) for a,b in product(range(D),repeat=2))/Z
    openlaw=F(1,D)*t(1,x,y)*t(1,y,z)
    ck(left==openlaw*(D*t(m-2,z,x)/Z),"rational_nonreversible_cut_bridge")
# Genuine negative control: uniform singular gap alone permits local clumps.
# T=pI+(1-p)J/D, rare line mass a~1/n. Closed no-hit formula diverges from exp(-1).
p=F(1,2)
for n in (3,5,9,17,33,65):
    D=n*n-1; rare=n; a=F(rare,D); m=n; normal=1+(D-1)*p**m
    nohit=((1-(1-p)*a)**m+(D-rare-1)*p**m)/normal
    ck(p+(1-p)*a>=p and 0<nohit<1,"clumped_gap_only_negative_control")
    if n>=33:ck(float(nohit)>0.58 and (1-float(a))**m<0.38,"clustered_nohit_not_rate_one")
print(json.dumps({"pass":True,"checks":c,"scope":"finite kernels; no numerical native asymptotic or oscillatory proof"},sort_keys=True))
