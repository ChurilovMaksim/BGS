#!/usr/bin/env python3
"""Finite floating diagnostics, including nontrivial fibre signs in analytic
bare Gaussian overlaps. Exact compact-time bounds and asymptotic proof
are separate. The literal kick comparator is resolved with mpmath."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import json
import numpy as np
from itertools import product
import mpmath as mp
L=np.array([[3,-4],[-2,3]],dtype=int)
def frame(n,theta):
    h=1/(2*np.pi*n);z=np.array(list(product(np.arange(n)/n,repeat=2)))
    alpha,delta=theta
    sj=(np.arange(n)+delta)/n
    vec=np.zeros((n*n,n),complex)
    for a in range(-4,5):
        x=sj-a;q=z[:,0,None];p=z[:,1,None]
        vec+=np.exp(-2j*np.pi*alpha*a)*np.exp(-(x-q)**2/(2*h)+1j*p*(x-q/2)/h)
    vec*=(np.pi*h)**(-.25)/np.sqrt(n)
    ss=np.linalg.norm(vec,axis=1)
    assert np.max(np.abs(ss-ss[0]))<1e-12
    return vec.conj()/(np.sqrt(n)*ss[0]),z,ss[0]
def bare(n):
    x=np.arange(n,dtype=int);r=(3*x[:,None]**2-2*x[:,None]*x+3*x**2)%n
    return np.exp(2j*np.pi*((-pow(8,-1,n)*r)%n)/n)/np.sqrt(n)
def decompose(n,m):
    J,z,_=frame(n,(0.,0.));M=bare(n);K=J@M@J.conj().T
    unit=np.linalg.norm(J.conj().T@J-np.eye(n));target=np.trace(np.linalg.matrix_power(M,m))
    delta=z[:,None,:]-(z@L.T)[None,:,:]
    delta-=np.rint(delta)
    bad=np.linalg.norm(delta,axis=2)>.28
    B=K*bad;G=K-B;tot=0j;sums={}
    for bits in product(range(2),repeat=m):
        C=np.eye(n*n,dtype=complex)
        for i in bits:C=(B if i else G)@C
        tr=np.trace(C);tot+=tr;sums[sum(bits)]=sums.get(sum(bits),0j)+tr
    assert unit<1e-12 and abs(tot-target)<1e-11
    schur=np.sqrt(np.max(np.sum(abs(B),axis=0))*np.max(np.sum(abs(B),axis=1)))
    assert np.linalg.norm(B,2)<=schur+1e-11
    return dict(N=n,clock=m,frame_tight_residual=float(unit),full_profile_sum_error=float(abs(tot-target)),bad_schur=float(schur),absolute_profile_traces_by_count=[float(abs(sums[r])) for r in range(m+1)])
def lift_transfer(n,B,inc,out,lim=15):
    Jin,z,si=frame(n,inc);Jout,_,so=frame(n,out)
    h=1/(2*np.pi*n);a,b=B[0];c,d=B[1]
    gam=(c+1j*d)/(a+1j*b);A=1-1j*gam;C0=(a+1j*b)**(-.5)*np.sqrt(2/A)
    v=z@B.T;X=v[None,:,0];P=v[None,:,1];qx=z[:,0,None];py=z[:,1,None]
    K=np.zeros((n*n,n*n),complex)
    # Centre w+n near Bz, rather than a fixed small image range for B^2.
    n0q=np.rint(X-qx);n0p=np.rint(P-py)
    for u,vv in product(range(-lim,lim+1),repeat=2):
        uq=n0q+u;vp=n0p+vv;x=qx+uq;p=py+vp
        # Integrate at t=X+y for numerical stability.
        linear=(x-X)+1j*(P-p)
        const=-.5*(X-x)**2+1j*(P*X/2-p*(X-x/2))
        e=(const+linear**2/(2*A))/h
        val=C0*np.exp(e)
        ph=np.exp(2j*np.pi*(out[0]*uq+out[1]*vp))
        ph*=np.exp(1j*np.pi*((uq*vp)%2)-1j*(vp*qx-uq*py)/(2*h))
        K+=ph*val
    return K/(n*si*so),Jin,Jout
def fibre_check(n):
    K0,J,_=lift_transfer(n,L,(0.,0.),(0.,0.))
    zeta=np.exp(2j*np.pi*(3*n-1)/8)
    base=np.linalg.norm(K0-J@bare(n)@J.conj().T/zeta)
    assert base<1e-10
    eta=np.array([.2,2/7]);eta2=np.linalg.solve(L.T,eta)%1
    K,Ji,Jo=lift_transfer(n,L,eta,eta2)
    a=np.linalg.norm(K.conj().T@K-Ji@Ji.conj().T)
    b=np.linalg.norm(K@K.conj().T-Jo@Jo.conj().T)
    assert max(a,b)<1e-10
    # Invariant for L^2, not required invariant under L itself.
    D=L@L-np.eye(2);chi=np.linalg.solve(D.T,[1,0])%1
    chi1=np.linalg.solve(L.T,chi)%1
    H,_,_=lift_transfer(n,L,chi,chi1);K,_,_=lift_transfer(n,L,chi1,chi)
    # Wide conjugated Gaussian, use full 100-image support for p-space widths.
    S,_,_=lift_transfer(n,L@L,chi,chi,lim=70)
    close=np.linalg.norm(K@H-S)
    assert close<2e-8
    return dict(N=n,trivial_bare_comb_scalar_residual=float(base),nontrivial_intertwiner_source_Gram=float(a),nontrivial_intertwiner_target_Gram=float(b),transported_two_clock_return_residual=float(close))
def physical(n,m):
    with mp.workdps(110):
        hbar=1/(2*mp.pi*n);tau=mp.mpf('1e-80');h=(n+1)//2
        A=mp.matrix(n);M=mp.matrix(n);j=mp.j
        def rr(q):return (1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
        for x in range(n):
            q=mp.mpf(x)/n;A[x,x]=mp.cos(14*mp.pi*q)+(rr(q)-1)/10+rr(q)*mp.sin(2*mp.pi*q)/100
            y=(x+1)%n;v=(-3-4*j)*rr(mp.mpf((x+h)%n)/n)/1000;A[x,y]=v;A[y,x]=mp.conj(v)
        for x,y in product(range(n),repeat=2):M[x,y]=mp.exp(2*j*mp.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n)
        U=mp.expm(j*tau*n*A)*M;g=mp.matrix([sum(mp.exp(-(mp.mpf(x)/n-k)**2/(2*hbar)) for k in range(-9,10)) for x in range(n)])
        g/=mp.norm(g);true=(g.H*(U**m)*g)[0];bareval=(g.H*(M**m)*g)[0]
        d=abs(true-bareval)
        assert mp.mpf('1e-82')<d<mp.mpf('1e-76')
        return dict(N=n,clock=m,absolute_literal_central_coherent_kicked_minus_bare=mp.nstr(d,32),arithmetic='110 digits, finite diagnostic not interval proof')
if __name__=='__main__':
    data=dict(tight_and_profile=[decompose(n,m)for n,m in [(7,3),(11,3),(17,2)]],twisted=fibre_check(5),literal=physical(9,3))
    print(json.dumps(data,indent=2))
