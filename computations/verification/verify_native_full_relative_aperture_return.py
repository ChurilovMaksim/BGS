#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import eigvalsh
from fractions import Fraction as F
import math,json
def req(b,tag):
    if not b: raise RuntimeError(tag)
def weyl(n,u,l):
    W=np.zeros((n,n),complex);q=np.arange(n)
    W[q,(q+l)%n]=np.exp(2j*np.pi*u*(q+l/2)/n)
    return W
def weights(n,r):
    # 1D folded a(x)=exp(-pi x^2/2); 2D product. Use full aliases.
    zs=np.arange(-math.ceil(6*r/n)-2,math.ceil(6*r/n)+3)
    v=np.exp(-np.pi/2*((np.arange(n)[:,None]+n*zs[None,:])/r)**2).sum(axis=1)
    return (v[:,None]*v[None,:]).ravel()
def randomU(n,key):
    gen=np.random.default_rng(key);Z=gen.normal(size=(n,n))+1j*gen.normal(size=(n,n));return np.linalg.qr(Z)[0]
def wor(n):return np.array([weyl(n,u,l) for u in range(n) for l in range(n)])
def data(n,r,U):
    Ws=wor(n);basis=Ws.reshape(n*n,-1).T/np.sqrt(n);a=weights(n,r);MU=basis.conj().T@np.kron(U,U.conj())@basis
    H=float(a@(np.abs(MU)**2)@a/r**2)
    s=n/r
    # Inverse transformed Gaussian has width s/2 in convention of a(.).
    ft=2/s**2*weights(n,s/2)
    u=np.array([(u,l) for u in range(n) for l in range(n)])
    phase=np.exp(2j*np.pi*(u[:,1,None]*u[:,0]-u[:,0,None]*u[:,1])/n)
    req(np.max(abs(ft@phase-a))<1e-12,"Gaussian DFT normalization")
    return Ws,a,MU,H,phase
def trace_case():
    maxerr=0;bad=0;cases=0
    for n in (3,5,7,9):
        U=randomU(n,n)
        for r in (.8,1.9,3.8):
            Ws,a,P,H,phase=data(n,r,U);f=2/(n/r)**2*weights(n,(n/r)/2);HH=0
            for d,W in enumerate(Ws):
                V=U@W@U.conj().T
                # True physical group commutator for all terminal observations.
                Z=np.einsum("ab,jbc,cd,jda->j",V.conj().T,Ws,V,Ws.conj().transpose(0,2,1),optimize=True)/n
                ex=phase@(np.abs(P[:,d])**2)
                maxerr=max(maxerr,float(np.max(abs(Z-ex))))
                need=np.max(abs(Z-ex.conj()));bad+=int(need>1e-3)
                for t in (0,1,n+1,n*n-1):
                    Spr=U.conj().T@Ws[t]@U
                    rec=np.trace(Spr.conj().T@W@Spr@W.conj().T)/n
                    req(abs(Z[t]-rec.conjugate())<2e-12,"wrong reciprocal echo conjugation")
                    cases+=1
                HH+=a[d]*(f@Z).real/r**2
            req(abs(H-HH)<3e-12,"four-Weyl trace equals raw squared aperture")
    req(maxerr<2e-12 and bad>100,"direct commutator/opposite-phase control")
    return {"reciprocal_identities":cases,"wrong_orientations_detected":bad,"max_transition_error":maxerr}
def pair_case(N,M,r):
    K=N-M;g=np.pi/(2*r*r);req(g+1e-12>=np.pi*K/(2*N*M),"test needs positive gamma")
    L=math.lcm(N,M);a=weights(L,r);C=a.sum();E=np.zeros((N*M,N*M),complex)
    for k in range(L):
        for l in range(L):
            E+=a[k*L+l]/C*np.kron(weyl(N,k,l),weyl(M,k,l).conj())
    E=(E+E.conj().T)/2;D=N*M;den=(abs(E)**2).sum();R=E.trace().real
    I=np.eye(D);B=R*R/(D*den);Pinv=R/D*I;bell=0.
    if K==0:
        q=np.eye(N).ravel()/np.sqrt(N);X=np.outer(q,q)-I/D;bell=(1-R/D)**2/((1-1/D)*den)
        Pinv=Pinv+(1-R/D)/(1-1/D)*X
    B+=bell
    U=randomU(N,11+N);V=U if N==M else randomU(M,13+M);Q=np.kron(U,V.conj())
    req(np.max(abs(Pinv@Q-Q@Pinv))<2e-12,"invariant-direction projection")
    req(abs((np.abs(Pinv)**2).sum()/den-B)<2e-12,"plateau normalization")
    req(abs(np.vdot(E-Pinv,Pinv))<3e-12,"projection not orthogonal")
    slack=[];centered_error=0
    for t in (0,1,3,-4,9):
        X=np.linalg.matrix_power(U,t);Z=np.linalg.matrix_power(V,t)
        A=np.kron(X,Z.conj());Y=float((np.vdot(E,A@E@A.conj().T)/den).real)
        req(Y>=-1e-12 and Y<=1+1e-12,"positive return")
        rem=E-Pinv
        centered_error=max(centered_error,float(abs(np.vdot(rem,A@rem@A.conj().T)/den-(Y-B))))
        H1=data(N,r,X)[3];H2=data(M,r,Z)[3];cap=D*r*r/(C*C*den)*math.sqrt(H1*H2)
        req(Y<=cap+2e-10,"separate-shore Cauchy bound")
        slack.append(cap-Y)
    req(centered_error<3e-12,"centered atom contribution")
    return {"N":N,"M":M,"r":r,"Y_bound_slacks":slack,"plateau":B,"bell_extra":bell}
def bare_linear():
    # Keep memory subquadratic: requirement a=outer can be evaluated separably.
    tests=[];n=20011
    for r in (16.,77.,190.,310.):
        q=np.arange(n);v=np.exp(-.5*np.pi*(np.minimum(q,n-q)/r)**2)
        for m in (1,2):
            S=np.linalg.matrix_power(np.array([[3,2],[4,3]],dtype=np.int64),m)
            sc=math.ceil(5.4*r);d=np.arange(-sc,sc+1);J=d.reshape(1,-1);total=0.
            for p in np.array_split(d,max(1,len(d)//40)):
                I=p[:,None];A=S[0,0]*I+S[0,1]*J;B=S[1,0]*I+S[1,1]*J
                total+=(np.exp(-np.pi*(I*I+J*J)/(2*r*r))*v[A%n]*v[B%n]).sum()
            true=float(total/r**2);target=2/math.sqrt(2+int(np.vdot(S,S)))
            # At small r the higher iterate's skinny ellipse is not yet resolved.
            if r>=77 or m==1:req(abs(true-target)<2e-6,"exact arithmetic-cat tangent corridor")
            tests.append((r,m,true,target))
    return tests
def nonlinear():
    # Explicit nonnative sinusoidal kick control: a genuinely varying derivative.
    # Exact mixed finite differences vs directional linearization on unequal dual scales.
    n=100003;q=np.arange(n)/n;f=lambda x:.21*np.cos(2*np.pi*x)/(2*np.pi)**2
    cp=lambda x:np.exp(2j*np.pi*x)
    out=[]
    for r in (n**.32,n**.5,n**.68):
        s=n/r;d,l=round(.8*r),round(1.1*r);u,t=round(.7*s),round(.9*s)
        ph=(d*t-u*l)/n
        z=cp(ph+n*(f(q+t/n)-f(q+t/n+l/n)-f(q)+f(q+l/n))).mean()
        jac=cp(ph+(l*t/n)*.21*np.cos(2*np.pi*q)).mean()
        no=cp(ph)
        # Exact finite cosine bracket and rigorous signed contrast; derivatives are not exact at finite mesh.
        zz=cp(ph+(l*t/n)*.21*np.sinc(l/n)*np.sinc(t/n)*np.cos(2*np.pi*(q+(l+t)/(2*n)))).mean()
        shifted=cp(ph+(l*t/n)*.21*np.cos(2*np.pi*(q+(l+t)/(2*n)))).mean()
        bound=2*np.pi*(l*t/n)*.21*np.pi**2*(l*l+t*t)/(6*n*n)
        req(abs(z-zz)<2e-10 and abs(zz-shifted)<=bound+1e-12 and abs(shifted-jac)<1e-11
            and abs(z-no)>.3,"nonlinear derivative controls")
        out.append((r,s,float(abs(z-jac)),float(abs(z-no))))
    return out
def adverse():
    P=np.diag([1.,1.,0.,0.]);Q=np.diag([1.,-1.,1j,-1j])
    req(abs(np.trace(P@Q))<1e-12 and abs(np.trace(P@Q@P@Q.conj().T)/2-1)<1e-12,"internal cancellation cannot certify escape")
    I=np.eye(2);J=np.array([[0,1],[-1,0]])
    for A in [np.array([[2,1],[3,2]]),np.array([[3,-1],[-2,1]]),np.array([[1,7],[0,1]])]:
        req(abs(np.linalg.det(A)-1)<1e-12 and np.max(abs(np.linalg.inv(A)@J-J@A.T))<1e-12,"unexpected symplectic transpose convention")
    return True
if __name__=="__main__":
    print(json.dumps({"weyl":trace_case(),"pairs":[pair_case(N,M,r) for N,M,r in [(5,3,1.1),(9,3,1.6),(9,9,1.1),(7,7,5.3),(15,9,2.1),(11,5,2.5)]],"bare":bare_linear(),"nonlinear_shear":nonlinear(),"adverse":adverse(),"scope":"Finite algebra, four-Weyl DFT, true bare permutation and independent nonlinear/adjoint controls; not the native limiting theorem."},indent=2))
