#!/usr/bin/env python3
"""Independent exact Pell-cone, finite-Fourier and mixed-routing tests of the r=2 transport uncertainty."""
import os
for v in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[v]='1'
from itertools import product
from fractions import Fraction as Q
from math import isqrt,pi,sin
from random import Random
import numpy as np
from scipy import sparse
from scipy.linalg import eigvalsh
import json
S=[(1,0),(-1,0),(0,1),(0,-1),(6,1),(-6,-1),(7,1),(-7,-1)]
def ck(x,s):
    if not x:raise ArithmeticError(s)
def T(v,sign=1):a,b=v;return 3*a+2*sign*b,4*sign*a+3*b
def sg(x):return int(x>0)-int(x<0)
def surd(a,b):
    if not a:return sg(b)
    if not b or sg(a)==sg(b):return sg(a)
    return sg(a)*sg(a*a-2*b*b)
def pyr(k):
    u,v=1,0
    for _ in range(k):u,v=3*u+4*v,2*u+3*v
    return u,v
def ceil_sqrt(x):return isqrt(x-1)+1 if x else 0
def times(K,small):
    j=0
    while True:
        u,v=pyr(j)
        if small:
            if surd(u-4*K,v)>=0:return j
        elif surd(u*u+2*v*v-9*K,2*u*v)>=0:return j
        j+=1
def test_point(N,K,R,v):
    m=max(map(abs,v));ck(1<=m<=R,'initial screened radius');side=1 if v[0]*v[1]>=0 else -1;j=times(K,m<=K);w=v
    for _ in range(j):w=T(w,side)
    h=max(map(abs,w));ck(K<=h and 8*h<=N,'Pell transport reaches true cone annulus before reduction, either sign')
    # small coordinate after forward = x−y/sqrt2; after inverse =x+y/sqrt2.
    a=2*K*w[0];b=-side*K*w[1];ck(surd(2*h-a,-b)>=0 and surd(2*h+a,b)>=0,'exact irrational cone aperture')
    ck(h==abs(w[1]),'transverse row equals sup radius in angular strip');return j
def transport():
    rng=Random(601399);data=[]
    for N in [10**18+3,10**24+1,10**45+1,10**80+1,10**170+3]:
        for B in sorted({0,1,(N//10**18)//2,N//10**18}):
            K=ceil_sqrt(1000**2*(1+B));R=isqrt(N*N//(500**2*K));ck(72*K*K*8<=N and 1000**2*R*R*K>=N*N,'literal screen radii')
            samples=set()
            for h in sorted({1,2,7,K-1,K,K+1,2*K,R//100,R//2,R}):
                if not 1<=h<=R:continue
                q=isqrt(h*h//2)
                for k in [0,1,h,q-1,q,q+1]:
                    for sx,sy in product([-1,1],repeat=2):
                        if 0<=k<=h:samples.update([(sx*k,sy*h),(sx*h,sy*k)])
                for _ in range(10):samples.add((rng.randrange(-h,h+1),h*rng.choice([-1,1])))
            jj=[test_point(N,K,R,v) for v in samples]
            data.append(dict(N_digits=len(str(N)),B_digits=len(str(B)),K_digits=len(str(K)),number_of_tests=len(samples),largest_tested_clock=max(jj)))
    return data
def fourier():
    counts=0;ws=0
    for N in [3,5,7,9,15,21]:
        V=list(product(range(N),repeat=2));rng=Random(513+N);sample=list(product(V,V)) if N<=9 else [(rng.choice(V),rng.choice(V)) for _ in range(5000)]
        sig=lambda a,b:a[0]*b[1]-a[1]*b[0]
        for v,w in sample:
            ck((sig(T(w),T(v))-sig(w,v))%N==0,'metaplectic Fourier commutation exact exponent')
            for n in S:
                vn=(v[0]-n[0],v[1]-n[1]);wn=(w[0]-n[0],w[1]-n[1]);ck((-sig(w,vn)+sig(w,v)-sig(w,n))%N==0 and (-sig(w,v)+sig(n,v)+sig(wn,v))%N==0,'exact Fourier transport of a shift and a modulation');counts+=1
        for n in S:
            f=np.array([complex(rng.randrange(-7,8),rng.randrange(-7,8)) for _ in V]).reshape(N,N);mesh=np.arange(N)[:,None],np.arange(N)[None,:]
            Z=lambda U:np.exp(2j*np.pi*(n[0]*mesh[1]-n[1]*mesh[0])/N)*U
            X=lambda U:np.roll(U,(-n[0],-n[1]),axis=(0,1))
            energy=lambda U:np.linalg.norm(X(Z(U)-U)-(Z(U)-U))**2
            # e^(−2πi σ(w,v)/N), axes permuted and one axis reflected.
            FF=np.fft.fft2(f)/N;FF=FF[(-np.arange(N))%N,:].T
            ck(abs(energy(FF)-energy(f))<2e-8,'numeric exact-dual energy in independently transformed array');ws+=1
    return counts,ws
def routing():
    rows=[]
    for N in [401,551,811]:
        s=[abs(sin(pi*j/N)) for j in range(N)];at=lambda j:s[j%N];cnt=0;edges=0;mn=1.
        for x,y in product(range(N),repeat=2):
            h=max(s[x],s[y])
            if h<100*pi/N:continue
            for n in (0,1):
                if n==0:path=[(1,0)] if s[y]>=h/20 else [(7,1),(-6,-1)]
                elif s[x]>=h/20:path=[(0,1)]
                else:
                    j=6 if at(6*y-x)>=h/2 else 7;path=[(j,1)]+[(-1,0)]*j
                k,c=x,y
                for a,b in path:
                    ck((a,b) in S and 20*at(a*c-b*k)>=h-1e-14,'mixed native singleton weight on explicit unit-edge route')
                    mn=min(mn,at(a*c-b*k)/h);k+=a;c+=b
                    ck(abs(k-x)<=7 and abs(c-y)<=7,'congestion displacement bound')
                ck((k-x,c-y)==((1,0) if n==0 else (0,1)) and len(path)<=8,'endpoint restoration');cnt+=1;edges+=len(path)
        rows.append(dict(N=N,directed_unit_routes=cnt,summed_steps=edges,smallest_observed_used_weight_ratio=format(mn,'.12g')))
    return rows
def spectral(N):
    n=N*N;v=np.arange(n);x=v//N;y=v%N;ii=[];jj=[];ww=[]
    for a,b in S:
        J=((x+a)%N)*N+(y+b)%N;w=4*np.sin(np.pi*((a*y-b*x)%N)/N)**2
        for i,j,c in [(v,v,1),(J,J,1),(v,J,-1),(J,v,-1)]:ii.append(i);jj.append(j);ww.append(c*w)
    L=sparse.coo_matrix((np.concatenate(ww),(np.concatenate(ii),np.concatenate(jj))),shape=(n,n)).tocsr()
    perm=((3*x+2*y)%N)*N+(4*x+3*y)%N;h=set();D={}
    for i in v:
        if i in h:continue
        C=[];k=i
        while k not in h:h.add(k);C.append(k);k=perm[k]
        ck(k==i,'complete bare carrier permutation cycle')
        for j in range(len(C)):D.setdefault(Q(j,len(C)),[]).append((C,np.exp(-2j*np.pi*j*np.arange(len(C))/len(C))/np.sqrt(len(C))))
    eig=[];non=0
    for r,cs in D.items():
        I=[];J=[];F=[]
        for i,(l,q) in enumerate(cs):I.extend(l);J.extend([i]*len(l));F.extend(q)
        X=sparse.csr_matrix((F,(I,J)),shape=(n,len(cs)));Z=(X.conj().T@L@X).toarray();A=eigvalsh(Z)
        if r==0:ck(max(abs(A[:2]))<2e-11,'identity/constant exact sector zeros');A=A[2:]
        eig.extend(A.tolist())
    ck(len(eig)==n-2 and min(eig)>1e-4/N,'sanity strict nonpermanent dissipation')
    return dict(N=N,bare_phase_count=len(D),nonpermanent_directions=len(eig),smallest_compressed_A=format(min(eig),'.12g'),N_times_gap=format(N*min(eig),'.12g'))
def run():
    N0=10**18
    ck(1001**2*2*10**(-0)<2010000 and 8*72*2010000<10**18,'integer K/radius constants')
    ck(2*15**2*8*8*20**2<=4*(3*10**6),'singleton congestion')
    ck(Q(13,10)*10**24*Q(2,10**18)**2<Q(1,10**10),'filtered Fourier tail ceiling')
    ck(4*(Q(225,100000)+Q(2,1000))<Q(1,50),'probability screening')
    ck(640000*4*10**18<10**27 and 8*10**21*10**6<=8*10**27,'relative nonpermanent score budget')
    t=transport();c,w=fourier();return dict(supported_scope='actual compatible fourth moment, no pinned Heisenberg estimate',exact_quadratic_surd_rays=t,total_Pell_rays=sum(z['number_of_tests'] for z in t),exact_dual_pairs=c,independent_numeric_DFT_checks=w,singleton_routings=routing(),small_native_bare_eigenspace_controls=[spectral(n) for n in [3,5,7,9,15,21,31,41,49,63]])
if __name__=='__main__':print(json.dumps(run(),indent=2))
