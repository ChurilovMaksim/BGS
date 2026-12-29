#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import schur, solve_sylvester

def norm(a):
    return float(np.linalg.norm(a,2))

def run_case(n,k,case):
    rg=np.random.default_rng(99172+n*100+k*10+case)
    d=n+2; P=np.vstack((np.eye(n),np.zeros((2,n))))
    Eo=np.diag(np.exp(1j*rg.uniform(-np.pi,np.pi,n)))
    perturb=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n))
    Eo+=.001*perturb/norm(perturb)
    Ei=rg.normal(size=(2,2))+1j*rg.normal(size=(2,2)); Ei*=.15/norm(Ei)
    E=np.zeros((d,d),complex); E[:n,:n]=Eo; E[n:,n:]=Ei
    T=[]
    for i in range(k):
        a=rg.normal(size=(d,d))+1j*rg.normal(size=(d,d))
        T.append((.19+.03*i)*a/norm(a))
    F0=E-sum(T)
    rr=[5+(case+i)%4 for i in range(k)]
    states=[None]+[(i,j) for i in range(k) for j in range(1,rr[i])]
    loc={s:i for i,s in enumerate(states)}
    A=np.zeros((len(states)*d,len(states)*d),complex)
    for l,state in enumerate(states):
        A[0:d,l*d:(l+1)*d]=F0
        for i in range(k):
            if state is None or state[0]!=i:
                target=(i,1)
            elif state[1]<rr[i]-1:
                target=(i,state[1]+1)
            else:
                continue
            h=loc[target]
            A[h*d:(h+1)*d,l*d:(l+1)*d]=T[i]
    V=np.tile(np.eye(d),(1,len(states)))
    Ei_inv=np.linalg.inv(Eo)
    tails=[np.linalg.matrix_power(T[i],rr[i])@P@np.linalg.matrix_power(Ei_inv,rr[i]) for i in range(k)]
    J=np.zeros((len(states)*d,n),complex)
    J[:d]=F0@P@Ei_inv
    for i,j in states[1:]:
        h=loc[i,j]
        J[h*d:(h+1)*d]=np.linalg.matrix_power(T[i],j)@P@np.linalg.matrix_power(Ei_inv,j)-np.linalg.matrix_power(T[i],j+1)@P@np.linalg.matrix_power(Ei_inv,j+1)
    assert norm(V@J-P+sum(tails))<1e-12
    R=A@J-J@Eo
    expected=np.zeros_like(R)
    expected[:d]=-F0@sum(tails)
    for i in range(k):
        h=loc[i,1]
        expect=sum(tails[j] for j in range(k) if j!=i) if k>1 else np.zeros_like(P)
        expected[h*d:(h+1)*d]=-T[i]@expect
    assert norm(R-expected)<1e-12
    # Actual matrix Riesz projection via ordered complex Schur and Sylvester.
    S,Z,sdim=schur(A,output='complex',sort=lambda z: abs(z)>.6)
    assert sdim==n
    So,Si,C=S[:n,:n],S[n:,n:],S[:n,n:]
    X=solve_sylvester(So,-Si,C)
    R0=np.zeros_like(A); R0[:n,:n]=np.eye(n); R0[:n,n:]=X
    Po=Z@R0@Z.conj().T
    assert norm(Po@Po-Po)<1e-10
    assert norm(Po@A-A@Po)<1e-10
    Js=Po@J; G=Z[:,:n].conj().T@Js
    assert norm(V@Js-P)<.05
    assert np.linalg.svd(G,compute_uv=False)[-1]>.05
    aligned=np.linalg.solve(G,So@G)
    assert norm(aligned-Eo)<=norm(np.linalg.inv(G))*norm(Po)*norm(R)+1e-11
    # exact outer spectral similarity verification; radial bound from unitary norm defect.
    eig=np.linalg.eigvals(So)
    radial=max(abs(abs(eig)-1))
    deviation=norm(aligned-Eo)+.001
    assert radial<=deviation+1e-10
    return len(states),norm(aligned-Eo)

if __name__=='__main__':
    states=0; worst=0
    for n in (2,3,4):
        for k in (1,2,3):
            for case in range(3):
                ss,e=run_case(n,k,case)
                states+=ss; worst=max(worst,e)
    print(f'PASS 27 noncommuting safe automata, {states} state blocks; exact row/telescope, Riesz rank and intertwining checks; largest finite aligned-band error {worst:.6g}')
