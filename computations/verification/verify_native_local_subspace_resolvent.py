#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
import math
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import schur

def circ(x,y,L):
    d=abs(x-y)%L
    return min(d,L-d)

def exact_controls():
    pair_tests=0
    bin_tests=0
    for N in range(3,34,2):
        pts=[Q(i,2) for i in range(2*N)]
        for t in pts:
            s=Q(0)
            for x in pts:
                a,b=circ(x,0,N),circ(x,t,N)
                d=circ(t,0,N)
                assert a+b>=d
                assert a*2>=d or b*2>=d
                s+=1/((1+a)**2*(1+b)**2)
                pair_tests+=1
            # Riemann-grid counterpart only; exact rational weights.
            assert s/(2*N)<=Q(24,N)/(1+circ(t,0,N))**2
        for L in range(1,max(2,N//10+1)):
            q=N//L
            width=Q(N,q)
            assert L<=width<=2*L
            w=width+2*L
            adj=[set() for _ in range(q)]
            mids=[width*(Q(i)+Q(1,2)) for i in range(q)]
            for i in range(q):
                for j in range(q):
                    if i!=j and circ(mids[i],mids[j],N)<=w:
                        adj[i].add(j)
                assert len(adj[i])<=8
            colors=[]
            for i in range(q):
                prohibited={colors[j] for j in adj[i] if j<i}
                colors.append(next(c for c in range(9) if c not in prohibited))
            for i in range(q):
                for j in range(i):
                    if colors[i]==colors[j]:
                        assert circ(mids[i],mids[j],N)>w
                    bin_tests+=1
            for i in range(q):
                # Any tested origin in the base bin and any spectral label
                # at distance <= L lies in the enlarged closed bin.
                for origin in [i*width,mids[i],(i+1)*width]:
                    for label in pts:
                        if circ(origin,label,N)<=L:
                            assert circ(mids[i],label,N)<=w/2
                        bin_tests+=1
    return pair_tests,bin_tests

def hsn(a):
    return float(np.linalg.norm(a,'fro'))

def exp_herm(a,t):
    e,v=np.linalg.eigh(a)
    return (v*np.exp(1j*t*e))@v.conj().T

def phases(w,n):
    return n*np.angle(w)/(2*np.pi)

def ftest(t):
    return np.maximum(0.,1.-np.abs(t)/1.4) + .3j*np.maximum(0.,1.-np.abs(t+.3)/.65)

def fixture(N,seed):
    rng=np.random.default_rng(seed)
    M=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
    Qm,_=np.linalg.qr(M)
    theta=np.linspace(-np.pi,np.pi,N,endpoint=False)
    if seed%2:
        # Degenerate spectrum: no fixed selection of its eigenvectors is used.
        theta[1]=theta[0]
        theta[N//2]=theta[N//2-1]
    U=(Qm*np.exp(1j*theta))@Qm.conj().T
    G=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
    H=(G+G.conj().T)/(5*np.sqrt(N))
    H-=np.trace(H).real/N*np.eye(N)
    ident=np.eye(N)
    z=1.3
    max_id=max_mixed=max_lip=max_taylor=0.
    checks=0
    for s in (-.7,.0,.35,1.1):
        V=exp_herm(H,s/N)@U
        Dsch,W=schur(V,output='complex')
        ev=np.diag(Dsch)
        assert np.linalg.norm(Dsch-np.diag(ev),'fro')<1e-10
        ov=np.abs(Qm.conj().T@W)**2
        for X in (0.,.08,.27,.5,.77,.99):
            a=np.exp(1j*(theta-2*np.pi*X))
            b=np.exp(-2j*np.pi*X)*ev
            A=N*(np.exp(-2j*np.pi*X)*U-ident)
            B=N*(np.exp(-2j*np.pi*X)*V-ident)
            D=B-A
            RA=np.linalg.inv(A-z*ident)
            RB=np.linalg.inv(B-z*ident)
            max_id=max(max_id,hsn((ident-RB@D)@(ident+RA@D)-ident),
                       hsn(RB-RA+(ident-RB@D)@RA@D@RA))
            assert max_id<1e-10
            bound=(1+np.linalg.norm(D,2)/z)*hsn(RA@D@RA)
            assert hsn(RB-RA)<=bound+1e-10
            p=1/(N*(a-1)-z)
            q=1/(N*(b-1)-z)
            ta,tb=phases(a,N),phases(b,N)
            fa,fb=ftest(ta),ftest(tb)
            E=(Qm*fa)@Qm.conj().T
            F=(W*fb)@W.conj().T
            mixed=np.sum(np.abs(fa[:,None]-fb[None,:])**2*ov)
            max_mixed=max(max_mixed,abs(hsn(E-F)**2-mixed))
            assert max_mixed<1e-10
            assert abs(hsn(RB-RA)**2-np.sum(np.abs(p[:,None]-q[None,:])**2*ov))<1e-10
            dp=np.abs(p[:,None]-q[None,:])
            df=np.abs(fa[:,None]-fb[None,:])
            ratios=df[dp>1e-10]/dp[dp>1e-10]
            if len(ratios):
                max_lip=max(max_lip,float(np.max(ratios)))
            assert np.all(df<=100*dp+1e-10)
            rlin=1/(2j*np.pi*ta-z)
            max_taylor=max(max_taylor,float(np.max(N*np.abs(p-rlin))))
            assert np.max(N*np.abs(p-rlin))<=10.
            checks+=1
    return checks,max_id,max_mixed,max_lip,max_taylor

def main():
    a,b=exact_controls()
    rows=[fixture(n,100*n+i) for n in (5,9,17,25) for i in range(4)]
    print(json.dumps(dict(status='PASS',scope='exact finite circle/weight/bin controls; finite normal-matrix fixtures with degeneracies, not an actual native asymptotic or occupancy law',
      exact_pair_controls=a,exact_bin_controls=b,matrix_controls=sum(r[0] for r in rows),
      max_resolvent_identity_error=max(r[1] for r in rows),
      max_mixed_spectral_HS_error=max(r[2] for r in rows),
      max_sample_effect_lipschitz_ratio=max(r[3] for r in rows),
      max_scaled_linear_resolvent_error=max(r[4] for r in rows))))
if __name__=='__main__':
    main()
