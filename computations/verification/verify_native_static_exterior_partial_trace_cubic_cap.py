#!/usr/bin/env python3
"""Finite toy tensor-unitary partial trace controls, actual midpoint model at small odd N.
No fixed-coupling asymptotic or actual cubic cap is verified by these controls.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from math import pi
import numpy as np


def native(n,t):
    x=np.arange(n,dtype=float); q=x/n
    r=lambda q:(1-np.cos(14*pi*q))*(1+np.cos(2*pi*q))
    V=np.cos(14*pi*q)-.1+r(q)*(.1+np.sin(2*pi*q)/100)
    H=np.diag(V.astype(complex)); hopping=(-3-4j)/5*r(.5+(x+.5)/n)/200
    for j in range(n):
        H[j,(j+1)%n]+=hopping[j]; H[(j+1)%n,j]+=hopping[j].conjugate()
    v,G=np.linalg.eigh(H); K=(G*np.exp(1j*t*v))@G.conj().T
    a=np.arange(n,dtype=np.int64); inv8=pow(8,-1,n)
    M=np.exp(2j*pi*((-inv8*(3*a[:,None]**2-2*a[:,None]*a[None,:]+3*a[None,:]**2))%n)/n)/np.sqrt(n)
    return G.conj().T@K@M@G


def pt(A,n):return np.trace(A.reshape(n,n,n,n),axis1=1,axis2=3)/n

def hnorm(A,n):return np.linalg.norm(A,'fro')/np.sqrt(n)

def hn(A):return np.linalg.norm(A,2)

def mineig(A):return np.linalg.eigvalsh((A+A.conj().T)/2)[0]


def main():
    rng=np.random.default_rng(20261230); cases=flat=blocks=norms=0
    for n in (3,5,7,9):
        I=np.eye(n*n);I1=np.eye(n); scalar=I1.ravel()/np.sqrt(n)
        diag=np.diag(np.isin(np.arange(n*n),np.arange(n)*(n+1)).astype(float))
        P=diag-np.outer(scalar,scalar); E=I-P
        ev,vec=np.linalg.eigh(P); vp=vec[:,ev>.5]; ve=vec[:,ev<.5]
        for variant in range(4):
            if variant<2:U=native(n,(.07,.2)[variant])
            else:
                z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U,_=np.linalg.qr(z)
            Q=np.kron(U,U.conj())
            assert hn(Q.conj().T@Q-I)<1e-8
            if hn(vp.conj().T@Q@vp)>=1-1e-10:continue
            for m in (0,1,2,7):
                Qm=np.linalg.matrix_power(Q,m);assert hn(n*pt(Qm@P@Qm.conj().T,n)-(1-1/n)*I1)<1e-8;flat+=1
            A=vp.conj().T@Q@vp;B=vp.conj().T@Q@ve;C=ve.conj().T@Q@vp;D=ve.conj().T@Q@ve
            X=np.linalg.solve(np.eye(n-1)-A,B);W=D+C@X
            assert hn(W.conj().T@W-np.eye(len(W)))<1e-8
            Q0=P+ve@W@ve.conj().T
            assert hn(Q-Q0-(Q-I)@vp@(vp.conj().T-X@ve.conj().T))<1e-8
            cases+=1
            for r in (.5,.8,.93,.98):
                h=1-r;RQ=np.linalg.inv(I-r*Q); RW=ve@np.linalg.inv(np.eye(len(W))-r*W)@ve.conj().T
                assert hn(RW-E@RQ@E-h*E@RQ@vp@X@ve.conj().T@RW)<1e-7
                Z=h*RQ@P
                assert mineig(I1-n*pt(Z@Z.conj().T,n))>-1e-7
                assert mineig(4*I1-n*pt(E@Z@Z.conj().T@E,n))>-1e-7;blocks+=1
                LQ=np.sqrt(1-r*r)*RQ;LW=np.sqrt(1-r*r)*RW
                f1=P@LQ; f2=E@LQ@P; f3=-E@Z@vp@X@ve.conj().T@LW
                F=LQ-LW;assert hn(F-f1-f2-f3)<1e-7
                Y=pt(F@F.conj().T,n);CQ=pt(LQ@LQ.conj().T,n);CW=pt(LW@LW.conj().T,n)
                e=hnorm(Y,n); x=hnorm(CQ,n);y=hnorm(CW,n)
                assert hnorm(CQ-CW,n)<=e+2*np.sqrt(e*y)+1e-8
                assert hnorm(CQ-CW,n)<=e+2*np.sqrt(e*x)+1e-8
                assert abs(np.sqrt(x)-np.sqrt(y))<=np.sqrt(e)+1e-8
                assert mineig(3*(f1@f1.conj().T+f2@f2.conj().T+f3@f3.conj().T)-F@F.conj().T)>-1e-8
                assert e*e<=hn(Y)*np.trace(Y).real/n+1e-8
                norms+=1
    assert cases>=8
    print(f"PASS: {cases} toy tensor-unitary static apertures, {flat} exact-in-model flat physical partial-trace checks (numeric), {blocks} radial rank-factor and flat resolvent block controls, {norms} symmetric CP trace-ideal comparisons.")
if __name__=='__main__':main()
