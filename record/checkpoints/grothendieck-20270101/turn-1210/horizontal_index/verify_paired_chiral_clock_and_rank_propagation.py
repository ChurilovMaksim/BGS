#!/usr/bin/env python3
"""Finite arithmetic, Gram, alignment and Fourier controls, not actual BGS simulation."""
import json, math
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(20270101)
counts={}; maxima={}
def ck(name,ok,err=0.):
    counts[name]=counts.get(name,0)+1; maxima[name]=max(maxima.get(name,0.),float(err))
    if not ok: raise ArithmeticError(f'{name} {err}')
def close(name,a,b,tol=1e-10):
    err=np.linalg.norm(a-b);ck(name,err<=tol*(1+np.linalg.norm(a)+np.linalg.norm(b)),err)
B=np.array([[3,4],[2,3]],dtype=object) # L^(-T)
I2=np.eye(2,dtype=object)
def mpow(a,k,n):
    z=I2.copy(); a=a%n
    while k:
        if k&1:z=z@a%n
        a=a@a%n;k//=2
    return z
for n in [41**j for j in range(1,10)]:
    for m in [0,1,2,3,4,5,7,10,41,41**2,10**6+37,10**18+3]:
        A=mpow(B,m,n)+I2; det=int(A[0,0]*A[1,1]-A[0,1]*A[1,0]);ck('native_plus_fixed_only_scalar',math.gcd(det,n)==1)
for n in [3,5,7,9,13,41]:
    pts=np.array([(i,j) for i in range(n) for j in range(n)],dtype=int)
    for m in [0,1,2,3,5,6]:
        BM=np.asarray(mpow(B,m,n),dtype=int)
        plus=np.sum(np.all((pts@BM.T+pts)%n==0,axis=1)); minus=np.sum(np.all((pts@BM.T-pts)%n==0,axis=1))
        perm=((pts@BM.T)%n); idx=perm[:,0]*n+perm[:,1]; inv=((-pts)%n); inv_idx=inv[:,0]*n+inv[:,1]
        ck('same_fiber_swap_label',int(np.sum(inv_idx[idx]==np.arange(n*n)))==plus)
        ck('opposite_fiber_swap_label',int(np.sum(idx==np.arange(n*n)))==minus)
        if n==41:ck('native_mod41_phase_free_same',plus==1)
for n in [3,5,7]:
    d=n*n; pts=np.array([(i,j) for i in range(n) for j in range(n)],dtype=int)
    idx=(pts@np.asarray(B,int).T)%n; idx=idx[:,0]*n+idx[:,1]; P=np.eye(d)[:,idx]
    inv=(-pts)%n; inv=inv[:,0]*n+inv[:,1]; S=np.eye(d)[:,inv]
    Z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); G=Z.conj().T@Z+np.eye(d); G=(G+S@G@S)/2
    G1=P@G@P.T
    def root(G):la,Q=eigh(G); return (Q*np.sqrt(la))@Q.conj().T
    close('Gram_intertwines',root(G1)@P,P@root(G));close('Gram_swap',G@S,S@G)
    close('Gram_permutation_commutes_swap',S@P,P@S)
# Actual quadratic P_s Fourier, test factorized sum and analytic uniform constants.
PS=np.array([[.5,1/(2*math.sqrt(2))],[1/math.sqrt(2),.5]])
BR=np.array([[3.,-2.],[-4.,3.]])
close('stable_projector',PS@PS,PS);close('stable_eigenvalue',BR@PS,(3-2*math.sqrt(2))*PS)
def absdt(T,t):
    t=np.asarray(t); dist=np.abs(t-np.rint(t)); out=np.ones_like(t,float); mask=dist>1e-12
    out[mask]=np.abs(np.sin((2*T+1)*np.pi*t[mask]))/((2*T+1)*np.abs(np.sin(np.pi*t[mask])));return out
for T in [17,43,127,503,1009,10007]:
    for K in [1,2,4,8,16,32,64,127]:
        k=np.arange(-K,K+1); X,Y=np.meshgrid(k,k,indexing='ij'); vals=absdt(T,X/2+Y/math.sqrt(2))*absdt(T,X/(2*math.sqrt(2))+Y/2); total=float(np.sum(vals)-1)
        factor=0.
        for p in (0,1):
            for q in (0,1):
                k1=k[k%2==p];k2=k[k%2==q]
                factor+=float(np.sum(absdt(T,p/2+k2/math.sqrt(2)))*np.sum(absdt(T,k1/(2*math.sqrt(2))+q/2)))
        close('parity_factorization',total,factor-1)
        a=(K+1)*math.log(2+K)/T
        ratio=total/(a+a*a); ck('Fourier_sum_bound',ratio<10,ratio)
# Pell product at genuine stable/unstable eigen covectors: choose v_s=(1,sqrt2),v_u=(1,-sqrt2).
for N in [3,41,1681]:
    for i in range(-20,21):
        for j in range(-20,21):
            if i==j==0:continue
            ks=(i+math.sqrt(2)*j)/N;ku=(i-math.sqrt(2)*j)/N
            ck('Pell_integer_product',abs(ks*ku)*N*N>=1-1e-9)
            for a in [1e-8,1e-4,1,1e4]:ck('flat_elliptic_gap',math.hypot(ks,a*ku)>=math.sqrt(2*a)/N-1e-10)
# Synthetic exact product alignment/center recentering finite proof, weighted law.
def unitary(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));q,r=np.linalg.qr(z);return q
for T in [2,3,5]:
    d=6; r=3; V=unitary(d)[:,:r]; L=unitary(d); W=L@V
    pts=[(i,j) for i in range(-2*T,2*T+1) for j in range(-2*T,2*T+1)]
    gates={}; e={}
    for z in pts:
        H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(H+H.conj().T)/2;la,Q=eigh(H); U=(Q*np.exp(.02j*la))@Q.conj().T@L
        gates[z]=U;e[z]=np.linalg.norm(U@V-W)**2/r
    M=sum(gates.values())/len(gates); close('singular_alignment_identity',sum(e.values())/len(e),2-2*np.trace(W.conj().T@M@V).real/r)
    # true k=0 must be identity on recentered pair; choose S=U_c and T=I
    inner=[(i,j) for i in range(-T,T+1) for j in range(-T,T+1)]; w=rng.random(len(inner));w/=sum(w)
    rhs=[];lhs=[]
    for c in inner:
        Wc=gates[c].conj().T@W
        E=0.; F=0.
        for k,wk in zip(inner,w):
            z=(c[0]+k[0],c[1]+k[1]); Up=gates[c].conj().T@gates[z]
            close('center_aligned_defect',np.linalg.norm(Up@V-Wc)**2/r,e[z]); E+=wk*e[z]; F+=wk*np.linalg.norm((Up-np.eye(d))@V)**2/r
        bound=2*(e[c]+E);ck('center_near_fixed',F<=bound+1e-12);rhs.append(bound);lhs.append(F)
    ck('center_average',np.mean(rhs)<=4*len(pts)/len(inner)*np.mean(list(e.values()))+1e-12)
print(json.dumps({'total':sum(counts.values()),'checks':counts,'max_residual_or_test_ratio':maxima},sort_keys=True,indent=2))
