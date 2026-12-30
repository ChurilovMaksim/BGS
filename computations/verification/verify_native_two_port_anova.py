#!/usr/bin/env python3
"""Finite two-port rational inner, polarized covariance and weighted resolvent tests.
Native all-odd asymptotics are analytic, not verified by these finite examples.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from fractions import Fraction as Q

def norm(m):return np.linalg.norm(m,2)
def herm(m):return (m+m.conj().T)/2
def cj(z):return np.conjugate(z)
def mk(M,t):
    g=np.linalg.inv(np.eye(2)-t*M)
    return (M-t*np.eye(2))@g,g

def diaggreen(M,w1,w2):
    a,b,c,d=M[0,0],M[0,1],M[1,0],M[1,1]
    den=(1-w1*a)*(1-w2*d)-w1*w2*b*c
    return (1-w2*d)/den,(1-w1*a)/den,w1*b/den,w2*c/den

def paircov(M,t,wj,which=0):
    # swap labels if varying second variable
    if which:
        M=M[::-1,::-1]
    a,b,c,d=M[0,0],M[0,1],M[1,0],M[1,1]
    mu=a+b*wj*c/(1-wj*d)
    g_i,g_j,gij,gji=diaggreen(M,t,wj)
    cov=(1-t*t)*mu*(g_i/cj(g_i))*cj(gij*gji)/(t*(1-abs(mu)**2))
    return cov,mu

def exact_algebra():
    cnt=0
    for A in map(Q,range(1,8)):
        for B in map(Q,range(1,8)):
            A0=A/10; B0=B/10; a=1-A0;b=1-B0
            for x in (Q(-3,19),Q(0),Q(2,13)):
                for D in (Q(0),Q(1,17),Q(6,23)):
                    j=1-(A0*B0-2*x+D)-(a*B0+2*x+A0*D/a)-(b*A0+2*x+B0*D/b)
                    assert j==a*b-2*x-(1+A0/a+B0/b)*D
                    cnt+=1
    return cnt

def main():
    rng=np.random.default_rng(20261230);ninner=ncov=nfull=ngap=nself=nsign=0; neg=pos=0
    ngrid=512
    zeta=np.exp(2j*np.pi*np.arange(ngrid)/ngrid);x=zeta[:,None];y=zeta[None,:]
    zlong=np.exp(2j*np.pi*np.arange(4096)/4096)
    for k in range(10):
        M=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));M=M*(.25+.045*k)/norm(M)
        gamma=1-norm(M)**2
        for t in (.15,.45,.75):
            h=1-t*t;K,G=mk(M,t)
            assert norm(K)<1
            assert np.max(np.abs(K-(h*G-np.eye(2))/t))<1e-10
            assert np.max(np.abs(np.eye(2)-K.conj().T@K-h*G.conj().T@(np.eye(2)-M.conj().T@M)@G))<1e-10
            A,B=K[0,0],K[1,1];delta=K[0,1]*K[1,0];d1=1-abs(A)**2;d2=1-abs(B)**2
            D=A*B-delta
            f=(x*y-cj(A)*y-cj(B)*x+cj(D))/(1-A*x-B*y+D*x*y)
            mixed=f-f.mean(axis=0)[None,:]-f.mean(axis=1)[:,None]+f.mean()
            jquad=np.mean(np.abs(mixed)**2)
            jformula=d1*d2-2*np.real(A*B*cj(delta))-(1+abs(A)**2/d1+abs(B)**2/d2)*abs(delta)**2
            assert np.max(np.abs(np.abs(f)-1))<1e-9
            assert abs(jquad-jformula)<5e-8, (jquad,jformula)
            assert jformula>=-1e-12
            assert jformula<=d1*d2+abs(K[0,1])**2+abs(K[1,0])**2+1e-12
            ninner+=1
            H=G+G.conj().T-np.eye(2)
            assert np.max(np.abs(H-G.conj().T@(np.eye(2)-t*t*M.conj().T@M)@G))<1e-10
            for q in range(2):
                dv=(d1,d2)[q];gdiag=G[q,q]
                assert abs(dv-h/t**2*(H[q,q].real-h*abs(gdiag)**2))<1e-10
                assert dv<=h/t**2*H[q,q].real+1e-10
                assert abs(K[1-q,q])**2<=h/(t*t*gamma)*dv+1e-10
            nself+=1
            w=(t+zlong)/(1+t*zlong)
            for wj in (t,np.exp(.37j),np.exp(2.07j)):
                for v in (0,1):
                    C,mu=paircov(M,t,wj,v)
                    Mq=M if v==0 else M[::-1,::-1]
                    fi,fj,_,_=diaggreen(Mq,w,wj)
                    cov=np.mean((fi-fi.mean())*cj(fj-fj.mean()))
                    assert abs(cov-C)<1e-10, (cov,C)
                    assert 1-abs(mu)**2>=gamma-1e-10
                    ncov+=1;ngap+=1
            w1=(t+x)/(1+t*x);w2=(t+y)/(1+t*y)
            fi,fj,_,_=diaggreen(M,w1,w2)
            cov2=np.mean((fi-fi.mean())*cj(fj-fj.mean()))
            first=np.mean(paircov(M,t,w2[0,:],0)[0])
            second=cj(paircov(M,t,t,1)[0]) # swapped covariance is conjugate
            assert abs(cov2-first-second)<5e-8, (cov2,first,second)
            assert np.abs(np.mean((fi-fi.mean())*(fj-fj.mean())))<5e-8
            hp=2*fi.real-1;hq=2*fj.real-1
            assert abs(np.mean((hp-hp.mean())*(hq-hq.mean()))-2*cov2.real)<5e-8
            nfull+=1
            if cov2.real<-1e-8:neg+=1
            if cov2.real>1e-8:pos+=1
    # finite integrated row/column and reset Jensen on common full phase extension
    nrows=nbad=0
    for n in (3,5,7):
        U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        for r in (.35,.62,.83):
            for v in (0,1):
                W=np.diag(np.exp(2j*np.pi*rng.random(n)))
                V=W@U
                z=np.exp(2j*np.pi*np.arange(512)/512)
                G=np.linalg.inv(np.eye(n)[None,:,:]-r*z[:,None,None]*V[None,:,:])
                rows=np.mean(np.sum(np.abs(G)**2,axis=2),axis=0)
                cols=np.mean(np.sum(np.abs(G)**2,axis=1),axis=0)
                assert np.max(np.abs(rows-1/(1-r*r)))<1e-9
                assert np.max(np.abs(cols-1/(1-r*r)))<1e-9
                nrows+=2*n
                B=np.arange(n)<max(1,n//3)
                weight=np.mean(np.abs(G)**2,axis=0)
                assert np.sum(weight[B[:,None]|B[None,:]])<=2*B.sum()/(1-r*r)+1e-9
                nbad+=1
    assert ninner==30 and ncov==180 and nfull==30
    print(f"PASS: {exact_algebra()} exact rational two-port expansions; {ninner} inner/ANOVA Parseval; {nself} matrix gap and diagonal identities; {ncov} polarized one-port covariances; {ngap} effective scalar gaps; {nfull} full two-port covariance decompositions; signs real covariance positive={pos}, negative={neg} (no sign used); {nrows} integrated unitary row/column controls; {nbad} weighted bad label controls.")
if __name__=="__main__":main()
