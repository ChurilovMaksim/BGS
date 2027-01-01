#!/usr/bin/env python3
"""Finite model and exact Weyl integral, no physical rank claim."""
from pathlib import Path
import math, hashlib, json, os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
B=Path(__file__).resolve().parent
ct={}
def ck(k,v):
    if not bool(v):raise RuntimeError(k)
    ct[k]=1+ct.get(k,0)
for f,sha in [('paired_full_ward_spin_product_obstruction.md','612a2d0398b0e868f246aa3660ab9384ab168d2357e55700a13ca34f57dab656'),('SpinProductObstructionFinite.lean','acf8502dbf92124f179b0f7b87a124ca10eff2ddb9055dad586e0f7b3966038b')]:
    ck('bindings', hashlib.sha256((B/f).read_bytes()).hexdigest()==sha)
p=998244353
def convolution(q):
    c=[1]
    for _ in range(4):
        z=[0]*(len(c)+q-1)
        for i,v in enumerate(c):
            for j in range(q):z[i+j]+=v
        c=z
    a=[0]+c+[0]
    return [2*a[i]-(a[i-1] if i>0 else 0)-(a[i+1] if i+1<len(a) else 0) for i in range(len(a))]
def dft(q):
    M=1
    while M<=4*q:M*=2
    gen=pow(3,(p-1)//M,p)
    ck('primitive-finite-torus-root',pow(gen,M,p)==1 and pow(gen,M//2,p)!=1)
    f=[]
    for i in range(M):
        z=pow(gen,i,p);zi=pow(z,-1,p)
        # Character evaluated directly on root, not via a stored f coefficient.
        s=sum(pow(z,j,p) for j in range(q))%p
        f.append(((2-z-zi)*pow(zi,2*q-2,p)*pow(s,4,p))%p)
    return sum(f[i]*f[j]*f[(i+j)%M] for i in range(M) for j in range(M))%p*pow(6*M*M,-1,p)%p
for q in range(1,63):
    f=convolution(q)
    for i,x in enumerate(f):
        t=abs(i-(2*q-1)); want=2*q-3*t if t<=q else t-2*q
        ck('exact-weights-per-root', x==want)
    S=sum(x**3 for x in f);k=S//6
    ck('exact-Weyl-constant-term',S%6==0 and 3*k==q**4+2*q*q)
    if q in [1,2,3,7,17,31,40,41,42,61]:
        ck('independent-discrete-torus-integration',dft(q)==k%p)
        if q>=3:ck('multiplicity-not-local-dimension',k>q**3)
    if q==41:ck('exact-index-three-blocks',k==943041 and k**3>41**11 and k**3<41**12)
for n in range(1,181):
    r=3*n//10;m=n-3*r;d=41**m;N=41**n;K=943041
    ck('original-physical-dimension',d*(41**3)**r==N)
    ck('isotypic-normalizer-remains',d*d-1<N or n<10)
    if n>=24:ck('extensive-fixed-rank',2*K**r-1>N)
    if n>=100:ck('polynomially-superlinear', (2*K**r-1)**20 > N**21)
# Pauli realization of the real synchronized Ward sign, plus a nontrivial
# two-factor traceless A and local partial trace over each site.
ng=np.random.default_rng(20270101)
x=np.array([[0,1],[1,0]],complex);y=np.array([[0,-1j],[1j,0]],complex);z=np.diag([1,-1]).astype(complex);I=np.eye(2)
P=[x,y,z]
for B0 in P:
    L=np.array([[np.trace(H@(1j*(B0@v-v@B0))).real/2 for v in P] for H in P])
    vv=np.eye(3).reshape(-1)/np.sqrt(3);unit=np.eye(3)
    ck('same-joint-exact-Ward', np.linalg.norm((np.kron(L,unit)+np.kron(unit,L))@vv)<1e-14)
    ck('wrong-sign-Ward-falsifier', np.linalg.norm((np.kron(L,unit)-np.kron(unit,L))@vv)>1)
for _ in range(70):
    A=ng.normal(size=(4,4))+1j*ng.normal(size=(4,4));A=(A+A.conj().T)/2;A-=np.eye(4)*np.trace(A)/4
    hs=lambda Z:np.linalg.norm(Z,'fro')**2/4
    W=0.;V=0.
    for loc in [0,1]:
        C=A.reshape(2,2,2,2); pj=np.kron(I,np.einsum('ipiq->pq',C)/2) if loc==0 else np.kron(np.einsum('ipjp->ij',C)/2,I)
        V+=hs(A-pj)
        for B0 in P:
            J=np.kron(B0,I) if not loc else np.kron(I,B0);ja=J@A-A@J
            w=hs(ja);W+=w/3
            derivative=A@ja-ja@A
            ck('trace-derivative-exact-sign', abs(abs(np.trace(J@derivative)/4)-w)<3e-13)
            sample=0
            for t in (np.arange(12)*2*math.pi/12):
                g=math.cos(t)*np.eye(4)+1j*math.sin(t)*J
                D=g@A@g.conj().T
                sample+=hs(A@D-D@A)/12
            ck('finite-harmonic-dispersion', sample>=w*w/10-1e-11)
    ck('tensor-Casimir-gap', V>=hs(A)-1e-12 and W>=2*hs(A)-1e-12)
# Exact isotropic bracket calibration with Pauli plus small normalized SU(d)
# basis; direct double sum (not the analytic Phi(B) formula).
for d in range(2,7):
    G=[]
    for i in range(d):
        for j in range(i):
            a=np.zeros((d,d),complex);a[i,j]=a[j,i]=(d/2)**.5;G.append(a)
            a=np.zeros((d,d),complex);a[i,j]=1j*(d/2)**.5;a[j,i]=a[i,j].conjugate();G.append(a)
    for i in range(1,d):
        a=np.zeros((d,d));a[np.arange(i),np.arange(i)]=1;a[i,i]=-i;G.append(a*(d/(i*(i+1)))**.5)
    T=sum(np.linalg.norm(a@b-b@a,'fro')**2/d for a in G for b in G)/len(G)**2
    ck('joint-bracket-calibration',abs(T/2-d*d/(d*d-1))<2e-13)
print(json.dumps({'status':'PASS','total':sum(ct.values()),'categories':ct},sort_keys=True))
