#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import schur, solve_sylvester
import mpmath as mp
mp.mp.dps=80

def norm(a): return float(np.linalg.norm(a,2))

def soft_checks():
    cases=0
    for n in (4,6,9,13):
        for trial in range(12):
            rg=np.random.default_rng(n*100+trial)
            U=np.roll(np.eye(n),1,axis=0).astype(complex)
            P=np.diag([1]*(n-1)+[0]).astype(complex)
            X=rg.normal(size=(n-1,n-1))+1j*rg.normal(size=(n-1,n-1))
            H=X@X.conj().T; H*=.9/norm(H)
            M=np.zeros((n,n),complex); M[:-1,:-1]=H
            L=n
            assert norm(np.linalg.matrix_power(P@U,L)@P)<1e-12
            for _ in range(5):
                f=np.r_[rg.normal(size=n-1)+1j*rg.normal(size=n-1),0]; f/=np.linalg.norm(f)
                g=f.copy(); loss=0
                for j in range(L):
                    old=f.copy()
                    err=(P-M)@U@f
                    f=M@U@f; g=P@U@g
                    assert np.linalg.norm(err)**2<=np.linalg.norm(old)**2-np.linalg.norm(f)**2+1e-12
                    loss+=np.linalg.norm(err)**2
                assert np.linalg.norm(f-g)<=np.sqrt(L*max(0,1-np.linalg.norm(f)**2))+1e-12
                assert np.linalg.norm(f)**2<=1-1/(4*L)+1e-12
                cases+=1
    return cases

def synthetic_feshbach():
    cases=0; renewals=0; worst=0
    for n in (2,3,5,7):
        for case in range(6):
            rg=np.random.default_rng(864+n*100+case)
            k=3; d=n+2*k
            M=np.diag([1]+[.65+.03*j/n for j in range(n-1)]).astype(complex)
            def rand(shape,scale):
                X=rg.normal(size=shape)+1j*rg.normal(size=shape)
                return X*scale/norm(X)
            B=rand((n,k),.1); C=rand((k,n),.1)
            N1=rand((k,k),.18); N2=rand((k,k),.2)
            X=rand((k,k),.12)
            for h in (.01,.003,.001):
                # Nontrivial zero-degree excursions vanish because C enters
                # inner block1, while B leaves block2. The bridge is O(h).
                Q=np.block([[N1,np.zeros((k,k))],[h*X,N2]])
                B2=np.hstack((np.zeros((n,k)),B)); C2=np.vstack((C,np.zeros((k,n))))
                S=np.block([[M,B2],[C2,Q]])
                # Exact finite first-return renewal through power j.
                moment=[np.linalg.matrix_power(S,j)[:n,:n] for j in range(10)]
                exc=[B2@np.linalg.matrix_power(Q,j)@C2 for j in range(8)]
                for j in range(2,10):
                    rhs=M@moment[j-1]+sum(exc[k0]@moment[j-k0-2] for k0 in range(j-1))
                    assert norm(moment[j]-rhs)<1e-12
                    renewals+=1
                for z in (0.82,1.1,0.9+0.3j):
                    L=z*np.eye(n)-M-B2@np.linalg.solve(z*np.eye(2*k)-Q,C2)
                    assert norm(L-(z*np.eye(n)-M))<h
                    R=np.linalg.inv(z*np.eye(d)-S)[:n,:n]
                    assert norm(R-np.linalg.inv(L))<1e-11
                A,Z,sdim=schur(S,output='complex',sort=lambda z: abs(z)>.8)
                assert sdim==1
                Xp=solve_sylvester(A[:1,:1],-A[1:,1:],A[:1,1:])
                P2=np.zeros_like(A);P2[:1,:1]=1;P2[:1,1:]=Xp
                P=Z@P2@Z.conj().T
                scalar=np.diag([1]+[0]*(n-1))
                error=norm(P[:n,:n]-scalar)
                assert error<2*h
                assert abs(A[0,0]-1)<2*h
                worst=max(worst,error/h)
                cases+=1
    return cases,renewals,worst

def conjugacy_guards():
    # Exact linear shadow/closing scale, evaluated in high precision; no
    # claim of simulating the actual nonlinear map or its Gibbs law.
    L=mp.matrix([[3,-4],[-2,3]])
    I=mp.eye(2); checks=0
    for d in range(1,81):
        C=(L**d-I)**-1
        for j in (0,d//2,d-1,d):
            M=(L**j)*C
            bound=max(sum(abs(M[i,k]) for k in range(2)) for i in range(2))
            assert bound<6
            checks+=1
        # The two-sided geometric summation absorbs every d-spaced chain.
        lam=3+2*mp.sqrt(2); r=2*d+70; cut=7
        a=[lam**(-j)+lam**(-(r-1-j)) for j in range(cut,r-cut)]
        total=sum(a)
        assert total<=2*lam**(-cut)/(1-1/lam)+mp.mpf("1e-70")
        checks+=1
    return checks

if __name__=='__main__':
    s=soft_checks(); f,r,w=synthetic_feshbach(); c=conjugacy_guards()
    print(f'PASS {s} soft hard-block loss controls, {f} noncommuting Feshbach scalar checks, {r} renewal identities, {c} exact-linear closing/geometric guards; max projected error/h {w:.6g}')
