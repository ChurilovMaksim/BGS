#!/usr/bin/env python3
"""Finite algebra and inequality controls for fixed-seed polynomial diffusion.
No claim to simulate literal BGS asymptotics. Fails independently of -O.
"""
import json
from math import sqrt, log
import numpy as np
from scipy.linalg import expm
from scipy.special import xlogy

rng=np.random.default_rng(20270101)
counts={}; errors={}
def ck(label,ok,err=0.):
    counts[label]=counts.get(label,0)+1
    errors[label]=max(errors.get(label,0.),float(err))
    if not ok: raise ArithmeticError(f'{label}: residual {err}')
def close(label,a,b,tol=2e-8):
    r=np.linalg.norm(a-b); ck(label,r<=tol*(1+np.linalg.norm(a)+np.linalg.norm(b)),r)
def basis(n):
    out=[]
    for i in range(n):
        for j in range(i+1,n):
            X=np.zeros((n,n),complex); X[i,j]=X[j,i]=sqrt(n/2); out.append(X)
            X=np.zeros((n,n),complex); X[i,j]=1j*sqrt(n/2); X[j,i]=-1j*sqrt(n/2); out.append(X)
    for k in range(1,n):
        X=np.diag([1]*k+[-k]+[0]*(n-k-1))*sqrt(n/(k*(k+1)))
        out.append(X.astype(complex))
    return np.array(out)
def hs(x): return np.linalg.norm(x)
def ad(A,H,n): return np.einsum('aij,bji->ab',H,1j*(A@H-H@A)).real/n
def urep(U,H,n): return np.einsum('aij,bji->ab',H,U@H@U.conj().T).real/n
def f(s):
    y=(-2*np.log(np.maximum(s,1e-300))-.05)/3
    return s*np.maximum(0,np.minimum(1,np.minimum(4*y,4*(1-y))))
for n in (2,3,4):
    H=basis(n); d=len(H); I=np.eye(d)
    close('basis',np.einsum('aij,bji->ab',H,H)/n,I)
    for j in range(4):
        R=rng.normal(size=(d,d)); X0=R@R.T; X0/=np.trace(X0)
        lam,W=np.linalg.eigh(X0); A=np.einsum('ij,ikl->jkl',W,H)
        B=np.array([ad(x,H,n) for x in A]); J=-1j*B
        close('skew',B+B.transpose(0,2,1),np.zeros_like(B))
        M=0.3+2*rng.random(); hsamp=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); hsamp=hsamp+hsamp.conj().T
        U=expm(0.35j*hsamp); V=urep(U,H,n)
        close('orthogonal',V@V.T,I)
        def LB(Y): return sum(p*(b@b@Y-2*b@Y@b+Y@b@b)/2 for p,b in zip(lam,B))
        def LG(Y): return (V@Y@V.T+V.T@Y@V)/2-Y
        def L(Y):return LB(Y)+M*LG(Y)
        K=np.zeros((d*d,d*d))
        for p,b in zip(lam,B):
            D=np.kron(I,b)-np.kron(b.T,I)
            K+=p*(D@D)/2
        K+=M*((np.kron(V,V)+np.kron(V.T,V.T))/2-np.eye(d*d))
        close('generator',K@X0.ravel(order='F'),L(X0).ravel(order='F'))
        t=.03+1.5*rng.random(); E=expm(t*K)
        X=(E@X0.ravel(order='F')).reshape((d,d),order='F'); X=(X+X.T)/2
        ev,Q=np.linalg.eigh(X); ck('positive_trace',min(ev)>-1e-11 and abs(sum(ev)-1)<1e-11)
        ck('operator_contraction',max(ev)<=max(lam)+1e-10)
        def S(Y):
            l,w=np.linalg.eigh(Y); c=np.einsum('ij,ikl->jkl',w,H)
            jd=np.array([-1j*ad(z,H,n) for z in c]); return sum(p*(z@z) for p,z in zip(l,jd))
        S0=S(X0); St=S(X)
        close('covariant_Casimir',St,(E@S0.ravel(order='F')).reshape((d,d),order='F'))
        C=S0/2+M*(I-(V+V.T)/2)
        ck('positive_collective_generator',np.linalg.eigvalsh(C)[0]>=-1e-12)
        for _ in range(12):
            psi=rng.normal(size=d)+1j*rng.normal(size=d); psi/=hs(psi)
            theta0=(psi.conj()@S0@psi).real; theta=(psi.conj()@St@psi).real
            delta=hs(V@psi-psi)**2/2+hs(V.T@psi-psi)**2/2
            disp=2*(1-(psi.conj()@expm(-t*C)@psi).real)
            ck('linear_displacement',disp<=t*(theta0+M*delta)+1e-11)
            bound=2*theta0+2*np.linalg.norm(S0,2)*disp
            ck('linear_Ward',theta<=bound+1e-10)
        w0=sum(p*(Q.T@b@Q)**2 for p,b in zip(lam,B)); wg=((Q.T@V@Q)**2+(Q.T@V.T@Q)**2)/2
        z=ev[:,None]-ev[None,:]; l=np.log(ev); zl=l[:,None]-l[None,:]
        D0=np.sum(w0*z*zl)/2; Dg=np.sum(wg*z*zl)/2
        close('entropy_derivative',D0+M*Dg,-np.trace(L(X)@(Q@np.diag(l)@Q.T)))
        ck('nonnegative_entropy',D0>=-1e-12 and Dg>=-1e-12)
        SX=(Q*np.sqrt(ev))@Q.T; FX=(Q*f(np.sqrt(ev)))@Q.T
        E0=sum(p*hs(b@SX-SX@b)**2 for p,b in zip(lam,B))
        Eg=(hs(V@SX@V.T-SX)**2+hs(V.T@SX@V-SX)**2)/2
        ck('Hellinger_entropy',E0<=D0/2+1e-10 and Eg<=Dg/2+1e-10)
        E0f=sum(p*hs(b@FX-FX@b)**2 for p,b in zip(lam,B))
        Egf=(hs(V@FX@V.T-FX)**2+hs(V.T@FX@V-FX)**2)/2
        ck('soft_infinitesimal_taper',E0f<=16*E0+1e-10)
        ck('soft_winding_taper',Egf<=16*Eg+1e-10)
        P=(Q*(ev>=np.median(ev)))@Q.T; PX=P@X
        L0=sum(p*np.trace((I-P)@b@PX@b.T@(I-P)) for p,b in zip(lam,B))
        Lg=(np.trace((I-P)@V@PX@V.T@(I-P))+np.trace((I-P)@V.T@PX@V@(I-P)))/2
        mask=ev>=np.median(ev)
        close('mixed_crossing',L0,np.sum(w0[np.ix_(~mask,mask)]*ev[mask]))
        close('winding_crossing',Lg,np.sum(wg[np.ix_(~mask,mask)]*ev[mask]))
# Directed native exponent margins; sign adverse control outside graph regime.
a=.4999; eta=1e-8; K=.0001; delta=1-2*a
margins={'log_branch':delta-eta,'rare_fourier':delta-2*eta-K,'graph_Duhamel':a-.41,'all_base':.99+a-1,'frame_Ward':1-2*delta,'design_rotation':2*delta-2*eta,'intrinsic_time':1-2*delta-.9995}
for k,v in margins.items(): ck('native_margin_'+k,v>0)
ck('native_margin_adverse',.40-.41<0 and 1-2*.5-eta<0)
print(json.dumps({'checks':counts,'total':sum(counts.values()),'max_absolute_residual':errors,'native_exponent_margins':margins},sort_keys=True,indent=2))
