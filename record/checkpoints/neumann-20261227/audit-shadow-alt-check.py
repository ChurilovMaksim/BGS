#!/usr/bin/env python3
"""Independent finite full-character lift/sign and moving gauge tests.
Finite linearized midpoint steps test algebra only, not the physical asymptotic.
"""
import numpy as np
from itertools import product
import json
S=np.array([[3,4],[2,3]],dtype=np.int64)
A=S.T.copy(); L=np.array([[3,-4],[-2,3]],dtype=np.int64)
J=np.array([[0,1],[-1,0]],dtype=np.int64)
def Mp(B,m):return np.linalg.matrix_power(B,m)
def adjdet(B):
    a,b,c,d=B.ravel()
    return np.array([[d,-b],[-c,a]]),a*d-b*c
def e(x):return np.exp(2j*np.pi*x)
def om(a,b):return int(a@J@b)
def xi(w,k,N):return e(-om(k,w)/N)
def alias(w,N):
    r=w%N;y=(w-r)//N
    return (-1)**int((N*y[0]*y[1]+om(r,y))%2)
def chart(N,m,k):
    I=np.eye(2,dtype=np.int64); BL=Mp(L,m)-I; BA=Mp(A,m)-I; BS=Mp(S,m)-I
    adjL,detL=adjdet(BL); adjA,detA=adjdet(BA); D=abs(detL)
    aD=[np.array(a) for a in product(range(D),repeat=2) if np.all((BL@a)%D==0)]
    yD=[np.array(a) for a in product(range(D),repeat=2) if np.all((BS@a)%D==0)]
    assert len(aD)==len(yD)==D
    def cen(v):return (v+D//2)%D-D//2
    kap=np.array([J@((BL@cen(a))//D) for a in aD]); xa={tuple(a):j for j,a in enumerate(aD)}
    vs=np.array([[0,0],[1,0],[-1,0],[0,1],[0,-1]])
    coeffs=np.array([1.,.04+.03j,.04-.03j,-.05+.01j,-.05-.01j])
    W=np.array(list(product(range(N),repeat=2)))
    def ind(v):return int(N*v[0]+v[1])
    target=np.zeros((N*N,len(vs)),dtype=int);amp=np.zeros(target.shape,dtype=complex)
    for i,w in enumerate(W):
        for j,v in enumerate(vs):
            w1=A@w+v
            target[i,j]=ind(w1%N)
            amp[i,j]=alias(w1,N)*(1 if j==0 else 2*N*coeffs[j]*np.sin(np.pi*om(v,A@w)/N))
    # Direct finite matrices at all twists independently of coefficient relift.
    Fs=[];wrongFs=[]
    for y in yD:
        B=np.eye(N*N,dtype=complex); z=y/(D*N)
        for t in range(m):
            s=Mp(S,m-1-t)@z; Q=np.zeros(B.shape,dtype=complex); ph=e(vs@s)
            for i in range(len(W)):
                np.add.at(Q[:,i],target[i],amp[i]*ph)
            B=Q@B
        kr=(BS@y)//D
        assert np.all(BS@y==D*kr)
        diag=B.diagonal()*np.array([xi(w,k,N) for w in W])
        Fs.append(diag@e(W@kr/N)); wrongFs.append(diag@e(-W@kr/N))
    dft=e(-kap@np.array(yD).T/D)/D
    fourier=dft@Fs;wrongfourier=dft@wrongFs
    # Path sums in each winding class, with original modular midpoint signs.
    pred=np.zeros(D,dtype=complex);nloop=0;nonzero_endpoint_sign=0;integral_reps=0
    for i0,w in enumerate(W):
        for jj in product(range(len(vs)),repeat=m):
            i=i0; vnu=np.zeros(2,dtype=np.int64); amp0=xi(w,k,N)
            for j in jj:
                amp0*=amp[i,j];i=target[i,j];vnu=A@vnu+vs[j]
            if i!=i0:continue
            nloop+=1;b=(vnu+BA@w)//N; assert np.all(N*b==vnu+BA@w)
            AN=(adjL@(-J)@b*np.sign(detL))%D; ai=xa[tuple(AN)]
            pred[ai]+=amp0
            lift=adjA@(kap[ai]-b);assert np.all(lift%detA==0)
            wlift=w+N*(lift//detA); wstart=wlift.copy(); ac=cen(AN);a0=ac.copy(); lstart=None
            for t in range(m+1):
                # nearest integer ties away/interpreted consistently; only uniform bound matters
                d=((N*J@ac*2+D)//(2*D))
                av=ac-Mp(L,t)@a0
                assert np.all(av%D==0)
                c=N*J@(av//D)-d;ll=wlift+c
                assert np.all((ll+d-wlift)%N==0)
                if t==0:lstart=ll.copy()
                if t<m:wlift=A@wlift+vs[jj[t]]; ac=cen(L@ac)
            assert np.all(ll==lstart) and np.all(wlift-wstart==N*kap[ai])
            nonzero_endpoint_sign+=int(alias(wlift,N)!=alias(wstart,N))
            integral_reps+=int(np.any(lift))
    err=np.max(abs(fourier-pred));wrong=np.max(abs(wrongfourier-pred))
    assert err<2e-11
    return {"N":N,"m":m,"char_group":int(D),"marked":k.tolist(),"loops":nloop,
        "max_true_error":float(err),"max_wrong_terminal_sign_error":float(wrong),
        "nontrivial_integer_relifts":integral_reps,"unequal_endpoint_alias_signs":nonzero_endpoint_sign}
def gauge():
    N=41; r=np.array([40,40]); P=np.array(list(product([-1,0,1],repeat=2)))
    s=np.array([.193,-.069]); sm1=S@s; rp=A@r%N; worst=0.; deliberate=0.
    for p in P:
        for pp in P:
            v=pp-A@p; w=(r+p)%N; out=(A@w+v)%N
            assert np.all(out==(rp+pp)%N)
            pin=alias(A@w+v,N)*e((om(v,A@w)+3*int(w[0]))/(2*N))
            twisted=pin*e(v@s); local=e(pp@s)*pin*e(-p@sm1)
            worst=max(worst,abs(twisted-local));deliberate=max(deliberate,abs(twisted-e(pp@s)*pin*e(p@sm1)))
    assert worst<1e-13 and deliberate>.01
    return {"N":N,"r":r.tolist(),"worst_gauge_error":float(worst),"wrong_incoming_sign_error":float(deliberate)}
if __name__=="__main__":
    cases=[chart(7,3,np.array([1,2])),chart(5,2,np.array([2,-1])),chart(5,3,np.array([2,-1])),chart(3,3,np.array([0,0]))]
    assert max(x["max_wrong_terminal_sign_error"] for x in cases)>0.1
    assert np.all(Mp(L,5)%41==np.eye(2,dtype=np.int64))
    print(json.dumps({"characters":cases,"gauge":gauge(),"L5_mod41":"identity"},indent=2))

