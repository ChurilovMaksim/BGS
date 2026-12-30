if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Actual colored finite covariance and every-rank mechanisms; uses no fitted BGS statistic."""
import numpy as np,itertools as it,math,json
from collections import Counter
CC=Counter();Emax={};rng=np.random.default_rng(41312196)
def ck(v,k):
    if not bool(v):raise RuntimeError(k)
    CC[k]+=1
def same(x,y,k,tol=4e-9):
    e=np.max(abs(np.asarray(x)-np.asarray(y)));Emax[k]=max(Emax.get(k,0.),float(e));ck(e<=tol*(1+np.max(abs(y))),k)
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/abs(np.diag(r)))
def adj(q):return q.conj().T
def expi(s,x):
    l,q=np.linalg.eigh(x);return (q*np.exp(1j*s*l)[None,:])@adj(q)
def kt(n,X,t):
    c=(np.arange(n)+n//2)%n-n//2;u=sum(np.exp(-np.pi*t*(c+n*m)**2/n) for m in range(-5,6));return np.outer(u,u).ravel()
def base(n):
    X=list(it.product(range(n),repeat=2));j=np.arange(n)
    W=np.array([np.diag(np.exp(2j*np.pi*b*j/n))@np.roll(np.eye(n),a,axis=0) for a,b in X])
    g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-6,7));g/=np.linalg.norm(g);G=W@g
    a=abs(np.einsum('i,aij,j->a',g.conj(),W,g))**2;F=np.array([[np.exp(2j*np.pi*(v*p-u*q)/n)/n for u,v in X] for p,q in X]);return X,W,G,a,F
def run(n,rho):
    X,W,G,a,F=base(n);omega=kt(n,X,rho);K1=kt(n,X,1);Kp=kt(n,X,1+rho)
    same(F@K1,K1,'exact-periodized-discrete-Gaussian-self-dual')
    same(F@Kp,kt(n,X,1/(1+rho))/(1+rho),'reciprocal-Gaussian-thermal-scale')
    ck(min((F@Kp).real-K1/(1+rho))>=-1e-8,'thermal-pointwise-dual-lower')
    val=n*omega.copy(); val[0]=0
    C=adj(F)@(val[:,None]*F);same(C,C.real,'real-colored-coefficient-field');C=C.real
    same(max(abs(C.sum(axis=1))),0.0,'strict-null-common-scalar')
    lv,buf=np.linalg.eigh(C);B=(buf*np.sqrt(np.maximum(lv,0))[None,:]).T
    E=np.array([np.outer(x,x.conj()) for x in G])/n
    directions=np.einsum('xy,yij->xij',B,E)
    checkPh=haar(n)
    for r in range(2,n+1):
        for kind in ['coordinate','haar','wide-packet']:
            if kind=='coordinate':Q=np.eye(n,dtype=complex)[:,:r]
            elif kind=='haar':Q=checkPh[:,:r]
            else: Q=np.linalg.qr(np.array([G[((i*n//r)%n)*n] for i in range(r)]).T)[0]
            P=Q@adj(Q);mu=np.trace(P@W@P@W.conj().transpose(0,2,1),axis1=-1,axis2=-2).real
            nu=abs(np.trace(P@W,axis1=-1,axis2=-2))**2; same(F@mu,nu,'projector-Moyal-swaps-mu-and-nu');same(F@nu,mu,'reverse-Moyal-identity')
            T=mu-nu/r;ck(min(T)>-1e-8 and abs(T[0])<1e-8,'traceless-mode-is-not-assumed-positive-definite')
            H=adj(Q)@directions@Q
            H=H-np.trace(H,axis1=-1,axis2=-2)[:,None,None]*np.eye(r)[None,:,:]/r
            direct=np.sum(abs(H)**2);four=np.sum(a*omega*T)/n
            same(direct,four,'every-rank-real-compression-vs-Fourier-response')
            h=np.array([np.trace(P@e).real*n for e in E])
            same(sum(a*mu),h@h,'rank-one-Husimi-projection-purity')
            ck(h@h>=r*r-1e-8,'dimension-free-Husimi-Jensen')
            ck(Kp@mu>=(K1@mu)/(1+rho)-1e-8 and Kp@nu<=K1@nu+1e-8,'dual-physical-pair-comparison-retains-prefactor')
            # Exactly bounded alias error in this finite run, not asymptotic replacement.
            d0=max(abs(a*omega-Kp));d1=max(abs(a-K1))
            certified=(1/(1+rho)-1/r)*r*r/n -(d0*np.sum(T)+d1*np.sum(mu))/n
            ck(direct+1e-7>=certified,'positive-rank-lower-including-finite-image-error')
            # Real Hermitian covariance as a Gram on the real tangent directions.
            S=np.real(H.reshape(len(X),-1)@adj(H.reshape(len(X),-1)))
            top=np.max(np.linalg.eigvalsh(S));ck(top+1e-8>=direct/(r*r-1),'centered-small-ball-direction-not-all-directions')
            if kind=='wide-packet' and r==2 and n>=7:
                off=sum(abs(H[:,0,1])**2);diagvar=sum(abs(H[:,0,0]-H[:,1,1])**2)
                ck(off<diagvar/8,'far-cat-no-Dyson-ellipticity')
    # Independent Hermite quadrature of the exactly pinched true Lorentzian and direct physical derivative.
    th=np.linspace(.05,5.6,n);Q=checkPh;U=(Q*np.exp(1j*th)[None,:])@adj(Q);hvar=np.array([np.sum(abs((adj(Q)@directions@Q)[:,i,i])**2) for i in range(n)])
    h,w=np.polynomial.hermite.hermgauss(48);w/=math.sqrt(math.pi);lam=.2;s=math.sqrt(lam/n);r0=math.exp(-.4/n);hh=1-r0
    for i in range(n):
        S=(np.abs(np.sqrt(2)*h*s*math.sqrt(hvar[i]))>=.05/n)
        true=np.dot(w,hh**2/(hh**2+4*r0*np.sin(np.sqrt(2)*h*s*math.sqrt(hvar[i])/2)**2))
        ck(0<true<1-1e-4 and hvar[i]>0,'pinched-native-comparator-true-peak-loss')
        z=r0*np.exp(-1j*th[i]);R=np.linalg.inv(np.eye(n)-z*U)
        for T0 in [1,3,7]:
            pows=[np.linalg.matrix_power(U,j) for j in range(T0)];Avg=sum(p@directions@adj(p) for p in pows)/T0
            slopes=1j*z*np.einsum('i,bij,j->b',Q[:,i].conj(),R@Avg@U@R,Q[:,i])
            same(sum(abs(slopes*hh)**2),r0**2*hvar[i]/hh**2,'time-averaging-never-changes-true-diagonal-susceptibility')
for n in [3,5,7,9]:
    for r in [.25,.5,.75]:run(n,r)
print(json.dumps({'status':'PASS','construction':'direct finite Gaussians, covariance eigenmodes vs aperture projectors, dual theta sums, pinched Lorentzian','total':sum(CC.values()),'checks':dict(CC),'max_errors':Emax},sort_keys=True,indent=2))
