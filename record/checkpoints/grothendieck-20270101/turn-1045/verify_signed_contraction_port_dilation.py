#!/usr/bin/env python3
"""Finite block-trace, parity, rank and Hardy/RS controls; not asymptotic."""
if not __debug__: raise SystemExit('Refuse optimized run')
import json, math
import numpy as np
rng=np.random.default_rng(20270101)
def op(A): return np.linalg.norm(A,2)
def sqrt_psd(A):
    s,v=np.linalg.eigh(A); return (v*np.sqrt(np.maximum(s,0)))@v.conj().T

def dilation(T,L):
    d=len(T);I=np.eye(d);U=np.zeros(((L+1)*d,(L+1)*d),complex)
    U[:d,:d]=T;U[:d,-d:]=sqrt_psd(I-T@T.conj().T);U[d:2*d,:d]=sqrt_psd(I-T.conj().T@T);U[d:2*d,-d:]=-T.conj().T
    for j in range(1,L):U[(j+1)*d:(j+2)*d,j*d:(j+1)*d]=I
    return U
records=[]
for j in range(8):
    d=6; L=7; T=np.zeros((d,d),complex);S=np.diag([1,1,1,-1,-1,-1]);
    for i in [0,3]:
        A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));T[i:i+3,i:i+3]=(.7+.03*j)*A/op(A)
    p=np.array([1,0,0,1,0,0]);P=np.diag(p);Q=np.eye(d)-P;U=dilation(T,L);SS=np.kron(np.eye(L+1),S);pp=np.r_[p,np.zeros(L*d)];PP=np.diag(pp)
    unitarity=op(U@U.conj().T-np.eye(len(U)));assert unitarity<1e-10
    assert op(SS@U-U@SS)<1e-10
    errs=[];rankmax=0
    for z in [0,1,-1,1j, .37+.11j]:
        Tz=(Q+z*P)@T;Uz=(np.eye(len(U))+(z-1)*PP)@U
        if abs(abs(z)-1)<1e-10:assert op(Uz@Uz.conj().T-np.eye(len(U)))<1e-10;rankmax=max(rankmax,np.linalg.matrix_rank(Uz-U,tol=1e-9))
        for m in range(1,L):
            v=np.trace(np.linalg.matrix_power(Uz,m));w=np.trace(np.linalg.matrix_power(Tz,m));Vs=np.trace(SS@np.linalg.matrix_power(Uz,m));Ws=np.trace(S@np.linalg.matrix_power(Tz,m));errs += [abs(v-w),abs(Vs-Ws)]
    assert max(errs)<1e-10 and rankmax<=sum(p)
    hs=[];A=np.eye(d);B=A.copy();R=Q@T
    for m in range(1,151):
        A=A@T;B=B@R;hs.append(abs(np.trace(S@(A-B)))**2/m**2)
    energy=sum(hs);assert energy<=math.pi**2*sum(p)**2/6+1e-10
    records.append({'case':j,'unitarity_error':float(unitarity),'rank_max':int(rankmax),'max_clocks_trace_error':float(max(errs)),'signed_Hardy_partial_energy':float(energy)})
# At L itself an all-exterior cycle exists, showing why horizon restriction is necessary.
T=np.zeros((1,1),complex);U=dilation(T,5);assert abs(np.trace(np.linalg.matrix_power(U,5)))<1e-10 # T*=0 blocks exterior closure
T=np.array([[.37]],complex);U=dilation(T,5);adverse=float(abs(np.trace(np.linalg.matrix_power(U,5))-.37**5));assert adverse>1
# Exact algebraic RS support and coefficient strength, and numeric q-root reconstruction.
rs_records=[]
for q in (400,800,1681):
    k=1
    while 2*k<=q/50:k*=2
    assert q/100<k<=q/50
    R=np.array([1.]);S=R.copy()
    while len(R)<k:R,S=np.r_[R,S],np.r_[R,-S]
    a0=q//10;a=2*q//5;p0=np.zeros(q+1);p0[a0]=1;p0[a:a+k]=R/np.sqrt(k);p=p0+p0[::-1]
    target=np.array([(q-a0)+(q-a)-l for l in range(k)]);assert np.allclose(p[target[target<=q]],0) if np.any(target<=q) else True
    p2=np.convolve(p,p);assert np.max(np.abs(np.abs(p2[target])-2/np.sqrt(k)))<1e-14
    # Root-grid measure and generating function moments, exact structure numerically.
    omega=np.exp(2j*np.pi*np.arange(q)/q);eps=.001;pp=np.polynomial.polynomial.polyval(omega.conj(),p);assert np.max(np.abs(pp.imag))<1e-9 and np.min(1+eps*pp.real)>0
    mu=(1+eps*pp.real)/q;assert abs(mu.sum()-1)<1e-10
    moment=np.array([np.sum(mu*omega**m) for m in range(q)]);p_exp=p[:q]*eps;p_exp[0]=1
    assert np.max(np.abs(moment-p_exp))<1e-10
    rs_records.append({'q':q,'k':k,'target_count':len(target),'moment_error':float(np.max(np.abs(moment-p_exp))),'target_coefficient_error':float(np.max(np.abs(np.abs(p2[target])-2/np.sqrt(k))))})
print(json.dumps({'dilation_cases':records,'outside_cycle_at_L_adverse':adverse,'RS_controls':rs_records,'scope':'Finite abstract signed contractions, exact horizon trace structure, modular-polynomial/RS coefficient controls. Not actual BGS.'},indent=2,sort_keys=True))
