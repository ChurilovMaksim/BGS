#!/usr/bin/env python3
"""Exhaustive integer paths + independent punctured weighted-Laplacian controls."""
import os
for v in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[v]='1'
from collections import Counter
from itertools import product
from fractions import Fraction as Q
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
def ck(x,s):
    if not x:raise ArithmeticError(s)
def segment(u,v):
    x,y=u;a,b=v;ck(x==a or y==b,'axis step segment');dx=(a>x)-(a<x);dy=(b>y)-(b<y)
    while (x,y)!=(a,b):
        A=x,y;x+=dx;y+=dy;B=x,y;yield (A,B) if A<B else (B,A)
def ann(R,q):
    occ=Counter();first=Counter();second=Counter();nr=0;edcnt=0;B=[v for v in product(range(-R,R+1),repeat=2) if max(abs(x) for x in v)>q];a0=R//2+1;anchors=list(product(range(a0,R+1),repeat=2));BS=set(B)
    for x,y in B:
        for a,b in anchors:
            mid=(a,y) if abs(y)>=abs(x) else (x,b);p=list(segment((x,y),mid));z=list(segment(mid,(a,b)));ck(len(p)+len(z)<=4*R,'short anchored route')
            for (A,D) in p+z:
                ck(A in BS and D in BS,'no excursion outside annulus');t=A[0] if A[0]==D[0] else A[1];ck(4*abs(t)>R,'true transverse edge bound')
            first.update(p);second.update(z);nr+=1;edcnt+=len(p)+len(z)
    occ=first+second;den=len(anchors);ck(max(first.values(),default=0)<=3*R*den and max(second.values(),default=0)<=18*R*den and max(occ.values(),default=0)<=21*R*den,'exact finite mean edge loads')
    return nr,edcnt,Q(max(occ.values(),default=0),den*R)
def allroutes():
    cache={};rows=[];shells=0
    for N in range(3,28,2):
        R=(N-1)//2;path=0;edge=0;ratio=Q(0)
        while R:
            qs=[R//2]+([R//4] if R//2 else [])
            for q in qs:
                if (R,q) not in cache:cache[R,q]=ann(R,q)
                x,y,z=cache[R,q];path+=x;edge+=y;ratio=max(ratio,z)
            R//=2
        rows.append(dict(N=N,anchor_trajectory_count=path,edge_visits=edge,maximum_expected_load_over_outer_radius=str(ratio)))
    for b0 in range(1,10001):
        R=b0
        while R//2:
            t=R//2;u=t//2;wa=(2*R+1)**2-(2*t+1)**2;wb=(2*t+1)**2-(2*u+1)**2;ck(2*wb<=wa,'geometric shell weights');R=t;shells+=1
    return rows,shells
def graph(N):
    n=N*N;v=np.arange(n);x=v//N;y=v%N;ii=[];jj=[];ww=[]
    for a,b,w in [(1,0,4*np.sin(np.pi*y/N)**2),(0,1,4*np.sin(np.pi*x/N)**2)]:
        u=((x+a)%N)*N+(y+b)%N
        for A,B,s in [(v,v,1),(u,u,1),(v,u,-1),(u,v,-1)]:ii.append(A);jj.append(B);ww.append(s*w)
    L=sparse.coo_matrix((np.concatenate(ww),(np.concatenate(ii),np.concatenate(jj))),shape=(n,n)).tocsr()[1:,1:];f=np.sin(2*np.pi*x[1:]/N);ray=np.dot(f,L@f)/np.dot(f,f);ck(abs(ray-8*np.sin(np.pi/N)**2)<3e-13,'true sin trial Rayleigh quotient')
    ev=eigsh(L,k=3,sigma=-1e-8,return_eigenvectors=False,which='LM',v0=np.random.default_rng(413+N).normal(size=n-1));ev.sort();gap=ev[1];ck(abs(ev[0])<1e-12 and 1/(3108*N*N)<gap<=ray+2e-10,'independent graph spectral controls')
    return dict(N=N,gap=format(gap,'.11g'),N_squared_times_gap=format(gap*N*N,'.11g'),sine_trial=format(ray,'.11g'))
def run():
    rows,weight=allroutes();beta=Q(1,10**32);eta=beta**2/(10**9*9);pert=2*10**21*(30000*eta+2*10**6*beta+4*10**8*beta**2);ck(pert<Q(1,2) and Q(2,10**9)<Q(1,128000000),'relative Schur annular gap exponent')
    rem=14*10**6*128000000*Q(1,10**15)+(5000+7*10**6*Q(1,10**15))**2*128000000*Q(1,10**30);ck(rem<Q(1793,1000)<2,'stronger absolute window')
    return dict(annular_budget=84,fundamental_dyadic_constant=84*(1+2*18),weighted_Hardy_shell_pairs=weight,distinct_enumerated_dimension_routes=rows,spectral_sanity=[graph(N) for N in [3,5,7,9,15,21,31,45,63,81,101]],relative_remainder_bound=str(pert),stronger_absolute_normalized_remainder_bound=str(rem))
if __name__=='__main__':print(json.dumps(run(),indent=2))
