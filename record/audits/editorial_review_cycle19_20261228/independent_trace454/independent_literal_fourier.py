#!/usr/bin/env python3
"""Directed Arb recertification of literal N=3 phase-noise Fourier identity."""
import argparse,json
from itertools import product
from collections import defaultdict
from flint import acb,arb,acb_mat,ctx
ctx.prec=640
p=argparse.ArgumentParser();p.add_argument('--wrong-charge',action='store_true');a=p.parse_args()
def ck(x,m):
    if not x:raise ArithmeticError(m)
def q(a,b=1):return arb(a)/b
I=acb(0,1);N=3;root3=arb(3).sqrt()
# Exact literal native A_N from trig at three points, no imported author construction.
A=acb_mat(3,3)
A[0,0]=q(9,10)
A[1,1]=-q(21,40)+q(3,800)*root3
A[2,2]=-q(21,40)-q(3,800)*root3
for j in (0,2):
    z=acb(-q(9,4000),-q(3,1000));A[j,(j+1)%3]=z;A[(j+1)%3,j]=z.conjugate()
ck(all(sum(abs(A[j,k]) for k in range(N))<2 for j in range(N)),'native row norm')
zeta=[acb(1),acb(-q(1,2),root3/2),acb(-q(1,2),-root3/2)]
# Explicit degree-two Taylor for literal kick. ||X||_infty <= 6e-80,
# entire omitted exponential tail < 1e-235 (direct rational inequality).
X=A*(I*arb('3e-80'));E=acb_mat(N,N)
for j in range(N):E[j,j]=1
E=E+X+X*X*q(1,2)
ck(2*arb('6e-80')**3<arb('1e-235'),'Taylor remainder')
err=acb(arb(0,arb('1e-235')),arb(0,arb('1e-235')))
for j,k in product(range(N),repeat=2):E[j,k]=E[j,k]+err
M=acb_mat(N,N,[zeta[(-pow(8,-1,N)*(3*j*j-2*j*k+3*k*k))%N]/root3 for j,k in product(range(N),repeat=2)])
U=E*M;P=U*U.conjugate().transpose()
ck(all(abs(P[j,k]-int(j==k))<arb('1e-185') for j,k in product(range(N),repeat=2)),'actual enclosure unitarity')
def sq(z):return z.real*z.real+z.imag*z.imag
data=[]
for m in (3,4):
    K=2*m+1;ph=[(I*arb.pi()*q(2*j,K)).exp() for j in range(K)];grid=list(product(range(K),repeat=N))
    # Closed path coefficients via polynomial transfer recursion on endpoint and occupation,
    # not author enumeration of complete words.
    T=defaultdict(acb)
    for s in range(N):
        D={(s,(0,)*N):acb(1)}
        for _ in range(m):
            E=defaultdict(acb)
            for (v,occ),w in D.items():
                for u in range(N):
                    o=tuple(x+int(j==u) for j,x in enumerate(occ))
                    E[u,o]+=U[u,v]*w
            D=E
        for (v,o),w in D.items():
            if v==s:T[o]+=w
    F=defaultdict(acb)
    for na,nb in product(T,repeat=2):
        e=tuple(x-y for x,y in zip(na,nb));F[e]+=T[na]*T[nb].conjugate()
    # Independent full K^3 grid via matrix powers, retaining common phase.
    values={}
    for v in grid:
        B=acb_mat(N,N,[ph[v[j]]*U[j,k] for j,k in product(range(N),repeat=2)])
        W=B**m;values[v]=sq(sum(W[j,j] for j in range(N)))
    # All per-charge Fourier coefficients via separable DFT over three coordinates.
    C={e:acb(v) for e,v in values.items()}
    for j in range(N):
        D=defaultdict(acb)
        for v,w in C.items():
            for a0 in range(K):
                z=tuple(a0 if i==j else x for i,x in enumerate(v))
                D[z]+=w*ph[(-a0*v[j])%K]/K
        C=D
    maxres=arb(0)
    for v,z in C.items():
        e=tuple(x if x<=m else x-K for x in v)
        w=F.get(e,acb(0));d=abs(z-w)
        ck(d<arb('1e-180'),'direct DFT coefficient vs occupation transfer')
        if d.upper()>maxres.upper():maxres=d
    # Conditional averaging for each kept mask: exact quadrature of F(x)F(y)
    # by first averaging all refreshed site coordinates, no paired grid loop.
    lams=[];direct=arb(0);expected=arb(0)
    for mask in product((0,1),repeat=N):
        free=N-sum(mask);means=defaultdict(arb)
        for v,y in values.items():
            key=tuple(v[j] for j in range(N) if mask[j]);means[key]+=y/K**free
        a1=sum(z*z for z in means.values())/K**sum(mask)
        b1=sum(sq(z) for e,z in F.items() if all(flag or t==0 for flag,t in zip(mask,e)))
        ck(abs(a1-b1)<arb('1e-179'),'each mask conditional average')
        w=q(1,3)**sum(mask)*q(2,3)**free
        direct+=w*a1
        lams.append({'mask':mask,'direct':str(a1),'power':str(b1)})
    for e,z in F.items():
        k=sum(abs(y) if a.wrong_charge else y!=0 for y in e)
        expected+=q(1,3)**k*sq(z)
    ck(abs(direct-expected)<arb('1e-179'),'strict noise support weight')
    data.append({'m':m,'root_grid':len(grid),'occupation_coefficients':len(T),'signed_charge_coefficients':len(F),'dft_coefficients':len(C),'max_DFT_residual':str(maxres),'masks':lams,'direct_noise':str(direct),'weighted_noise':str(expected),'noise_residual':str(abs(direct-expected))})
print(json.dumps({'precision_bits':ctx.prec,'literal_tau':'1e-80','matrixTaylor_tail':'1e-235','fixtures':data,'scope':'Finite native N=3 m3,4 occupancy/Fourier/noise identities with directed Arb intervals. No long-time result.'},indent=2))
