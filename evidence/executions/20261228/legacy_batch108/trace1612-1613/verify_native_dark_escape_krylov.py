#!/usr/bin/env python3
"""Finite normalized-matrix sanity checks; all clustered fixtures are NONNATIVE. Actual large-n statements are analytic and conditional."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
from scipy.linalg import null_space
from numpy.linalg import eigvals,eigvalsh,norm,matrix_power
rng=np.random.default_rng(411084)
N=41; D=41/5
# Twenty isolated close pairs, with one further label. Positions have period N.
x=np.array(sorted([2*j+z for j in range(20) for z in (0,.01)]+[40.])); roots=np.exp(2j*np.pi*x/N); U=np.diag(roots)
width=np.diff(np.r_[x,x[0]+N]); L=1/64
m=int(N/(320*L**2)); good_total=found_total=0; S=[]
for j in range(40):
    v=rng.normal(size=N)+1j*rng.normal(size=N);v/=norm(v);Q=null_space(v.conj()[None,:]);A=Q.conj().T@U@Q
    z=eigvals(A); ys=np.angle(z)*N/(2*np.pi)%N;depth=N*(1-np.abs(z));w=np.abs(v)**2
    for i in range(N):
        if width[i]<L and min(w[i],w[(i+1)%N])>=1/(4*N):
            good_total+=1
            found=np.any(((ys-x[i])%N<width[i])&(depth<80*L**2))
            assert found;found_total+=1
    S.append(norm(matrix_power(A,m),'fro')**2/N)
    # Check exact Clark formula from two independently computed sides, avoiding pole frequencies.
    for t in ((j+.319)*2*np.pi/41,(j+.731)*2*np.pi/41):
        h=(t-2*np.pi*x/N)/2;y=np.dot(w,1/np.tan(h));J=np.dot(w,1/np.sin(h)**2)/(1+y*y)
        zz=np.exp(1j*t);Jz=1+np.sum((1-np.abs(z)**2)/np.abs(zz-z)**2)
        assert abs(J-Jz)/(1+J)<5.e-7
assert np.mean(width<L)<2*np.e*np.mean(S) # 40-port finite random check, not an expectation proof.
# Generic aperture rank 1 to 7, finite dark-cluster upper bounds, exact cyclic hinge formula.
for r in (1,2,4,7):
    W=rng.normal(size=(N,r))+1j*rng.normal(size=(N,r));Q=null_space(W.conj().T);A=Q.conj().T@U@Q
    gap=x[(np.arange(N)+r)%N]+((np.arange(N)+r)//N)*N-x
    for L0 in (.5,1.3,3.8,6.2):
        k=max(1,int(N/(4*np.pi*L0)));s=norm(matrix_power(A,k),'fro')**2/N
        assert np.mean(np.maximum(0,L0-gap))<=L0*s/(1-np.pi*L0*k/N)**2+1.e-12
# Physical Steinhaus sampling of full time-Krylov Gram, on an independent position basis.
V,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))); Up=V@U@V.conj().T
d=8; pows=np.array([matrix_power(Up,k) for k in range(d)]); q=np.trace(pows,axis1=1,axis2=2)/N
G=sum(np.outer(np.exp(2j*np.pi*np.arange(d)*s/N),np.exp(2j*np.pi*np.arange(d)*s/N).conj()) for s in x)/N
err=[]
for _ in range(150):
    v=np.exp(2j*np.pi*rng.random(N))/np.sqrt(N);mom=np.einsum('i,kij,j->k',v.conj(),pows,v)
    Gv=np.array([[mom[k-l] if k>=l else np.conj(mom[l-k]) for l in range(d)] for k in range(d)])
    err.append(np.sum(np.abs(eigvalsh(Gv-G)))/d)
assert np.mean(err)<np.sqrt(d/N)
print('PASS: 40 compressed complex operators; all',found_total,'good near pairs have assigned shallow poles; 80 Clark derivative checks, 16 dark-sector tests, 150 physical Krylov draws; fixture mean survival',float(np.mean(S)),'mean Gram trace distance',float(np.mean(err)))
