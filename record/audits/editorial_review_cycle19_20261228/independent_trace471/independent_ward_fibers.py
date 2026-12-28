#!/usr/bin/env python3
"""Direct cyclic-matrix Smith and exact character orthogonality, not source recurrence."""
from itertools import product
from fractions import Fraction as F
from collections import defaultdict
from math import gcd,prod
from functools import lru_cache
import argparse,json
from sympy import Matrix, Poly, symbols, ZZ, cyclotomic_poly
from sympy.matrices.normalforms import smith_normal_form
p=argparse.ArgumentParser()
p.add_argument('--bad-diagonal',type=int,default=-6)
a=p.parse_args()
def ck(x,msg):
    if not x: raise ArithmeticError(msg)
def matrix(m):
    A=[[0]*m for _ in range(m)]
    for j in range(m):
        A[j][j]+=a.bad_diagonal
        A[j][(j-1)%m]+=1
        A[j][(j+1)%m]+=1
    return A
def pell(m):
    u,v=0,1
    for _ in range(m//2):u,v=v,6*v-u
    if m%2==0:return u
    # t_odd = u_{k+1}+u_k as follows from sum traced powers identities.
    return v+u
smith=[]
for m in range(1,81):
    A=Matrix(matrix(m))
    S=smith_normal_form(A,domain=ZZ)
    ds=[abs(int(S[i,i])) for i in range(m)]
    t=pell(m)
    ck(prod(ds)==abs(int(A.det(method='domain-ge'))),'direct determinant / Smith')
    ck(all(ds[i+1]%ds[i]==0 for i in range(m-1)),'Smith divisibility')
    hit=0
    for N in range(3,202,2):
        K=prod(gcd(d,N) for d in ds)
        ck(K==gcd(N,t)**2,f'cyclic L Smith count for N={N}, m={m}')
        hit+=K>1
    smith.append({'m':m,'smith':ds,'pell':t,'nontrivial_moduli':hit})
def L(A,x,N):return tuple(sum(i*j for i,j in zip(row,x))%N for row in A)
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def phaseh(A,x,N):return dot(x,L(A,x,N))*pow(8,-1,N)%N
@lru_cache(None)
def phi(N):
    return tuple(reversed([int(c) for c in Poly(cyclotomic_poly(N,symbols('z'))).all_coeffs()]))
def reduc(hist,N):
    b=list(hist);d=len(phi(N))-1
    for j in range(len(b)-1,d-1,-1):
        h=b[j]
        for k,c in enumerate(phi(N)):b[j-d+k]-=h*c
    return tuple(b[:d])
def rot(h,k):return tuple(h[(i-k)%len(h)] for i in range(len(h)))
def conv(h,j):return [sum(h[(i+k)%len(h)]*v for k,v in enumerate(j)) for i in range(len(h))]
rows=[]
for N,m in ((3,1),(5,1),(7,2),(9,2),(7,3),(3,4),(3,5),(5,3),(21,2),(15,2),(27,2)):
    A=matrix(m);V=list(product(range(N),repeat=m));i4=pow(4,-1,N)
    fs=defaultdict(list)
    for x in V:fs[L(A,x,N)].append(x)
    z=(0,)*m;ker=fs[z]
    K=gcd(N,pell(m))**2
    ck(len(ker)==K and all(len(v)==K for v in fs.values()),'all directly enumerated L fibres')
    G0=[0]*N;Q=[phaseh(A,x,N) for x in V]
    for q in Q:G0[q]+=1
    ck(reduc(conv(G0,G0),N)==reduc([len(V)*K]+[0]*(N-1),N),'exact bare trace square')
    hchecks=cchecks=0
    # Every source checked via exact dot-product orthogonality on kernel,
    # independent of recurrence and source membership detector.
    for h in V:
        annih=all(dot(h,k)%N==0 for k in ker)
        ck(annih==(h in fs),'direct annihilator equality')
        hchecks+=1
        hist=[0]*N
        for q,x in zip(Q,V):hist[(q+i4*dot(h,x))%N]+=1
        expected=rot(G0,-phaseh(A,fs[h][0],N)) if annih else [0]*N
        ck(reduc(hist,N)==reduc(expected,N),'exact quadratic source transform')
        cchecks+=1
    rows.append({'N':N,'m':m,'kernel':K,'sources':hchecks,'exact_transforms':cchecks})
# force zero but not annihilating source: exact whole fiber cancels, singleton remains
N,m=7,3;A=matrix(m);V=list(product(range(N),repeat=m));h=(1,0,0);z=(0,)*m
kr=[d for d in V if L(A,d,N)==z];hist=[0]*N
for d in kr:hist[(pow(4,-1,N)*dot(h,d))%N]+=1
ck(len(kr)==49 and reduc(hist,N)==(0,)*(len(phi(N))-1) and dot(h,z)==0,'singleton vs force-only distinction')
delta=F(1,10**75);tau=F(1,10**80)
# Taylor upper e(1)<3 elementary ratio bound
E=sum(F(1,prod(range(1,j+1))) for j in range(10))+F(1,prod(range(1,11)))/(1-F(1,11))
ck(E<3 and delta/36-2*tau*52*E>delta/50,'strict tail margin')
print(json.dumps({'smith_rows':smith,'odd_moduli_per_row':100,'exact_finite_fixtures':rows,'force_zero_counterexample_histogram':hist,'scope':'Direct L Smith, exact cyclotomic finite source transforms, force-only distinction and rational pruning constant. Not an asymptotic BGS proof.'},indent=2))
