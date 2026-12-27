#!/usr/bin/env python3
"""Independent numerical stress tests for finite-dimensional mechanisms, not a native tower simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from math import pi
import json
import numpy as np


def main():
    rng=np.random.default_rng(183435)
    eye=np.eye
    def unitary(n):
        u,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        return u
    def near(a,b,tol=2e-10):
        assert np.linalg.norm(np.asarray(a)-np.asarray(b))<=tol*(1+np.linalg.norm(np.asarray(b)))
    def sv(A):return np.linalg.svd(A,compute_uv=False)
    def nsq(v):return float(np.vdot(v,v).real)
    def sq(H):
        w,U=np.linalg.eigh((H+H.conj().T)/2)
        assert w.min()>-2e-12
        return (U*(np.maximum(0,w)**.5))@U.conj().T
    cnt=dict(complex_dense_energy=0,complex_dense_intertwining=0,interior_minmax_nontrivial=0,edge_minmax_nontrivial=0,complex_mixed_tail_quasimodes=0,nonorthogonal_late_gram=0,mixed_boundary_roundings=0,noncommuting_trace_projectors=0,unit_edge_negative_controls=0)
    phases=[1, np.exp(.37j),-1j,np.exp(1.71j),np.exp(2.932j)]
    for n in (3,5,8,11):
        for trial in range(5):
            U,V=unitary(n),unitary(n)
            diag=np.linspace(.03,1,n);rng.shuffle(diag)
            A=(U*diag)@V.conj().T; I=eye(n);F=sq(I-A.conj().T@A)
            assert np.linalg.norm(A@A.conj().T-A.conj().T@A)>1e-3
            powers=[I]
            for T in range(1,9):
                powers.append(powers[-1]@A);B=powers[T]
                O=np.vstack([F@powers[j] for j in range(T)])
                J=np.diag(np.ones(T-1),k=1) if T>1 else np.zeros((1,1))
                term=np.zeros_like(O);term[-n:]=F@B
                near(O.conj().T@O,I-B.conj().T@B);cnt['complex_dense_energy']+=1
                st=2*np.sin(pi/(4*T+2));approxerr=sv(B)
                for z in phases:
                    near(O@(A-z*I),(np.kron(J,eye(n))-z*eye(n*T))@O+term);cnt['complex_dense_intertwining']+=1
                    spec=sv(A-z*I)
                    for q,eps in enumerate(approxerr):
                        lo=st*max(0,1-eps**2)**.5-eps
                        if lo>1e-8:
                            assert np.count_nonzero(spec<lo-2e-9)<=q;cnt['edge_minmax_nontrivial']+=1
                    for r in (.27,.58,.86):
                        vals=sv(A-r*z*I)
                        for q,eps in enumerate(approxerr):
                            lo=(1-r)*(r**T-eps)
                            if lo>1e-8:
                                assert np.count_nonzero(vals<lo-2e-9)<=q;cnt['interior_minmax_nontrivial']+=1
    for T in (4,7,12,24):
        st=2*np.sin(pi/(4*T+2));u=np.sin(np.arange(1,T+1)*pi/(2*T+1));B=(2*T+1)/4;near(nsq(u),B)
        near(nsq(np.diff(np.r_[0,u])),st*st*B)
        for M in (3,4,5):
            n=T+M;I=eye(n);A=np.zeros((n,n),dtype=complex)
            for j in range(T):A[j+1,j]=1
            tail=np.tril(rng.normal(size=(M,M))+1j*rng.normal(size=(M,M)),k=-1);tail*=.74/sv(tail)[0];A[T:,T:]=tail
            near(sv(A)[0],1.);e=I[:,0];orbit=[e]
            for _ in range(n):orbit.append(A@orbit[-1]);
            near(orbit[n],np.zeros(n));assert abs(np.vdot(orbit[T+1],orbit[T+2]))>1e-8;cnt['nonorthogonal_late_gram']+=1
            full=np.r_[u,np.repeat(u[-1],M)]
            for z in phases:
                wave=sum(z**(-j)*full[j]*orbit[j] for j in range(n))
                assert nsq(wave)>=B-1e-10;near(nsq((A-z*I)@wave),st*st*B)
                for r in (.31,.63,.89):
                    c=r*z;S=sum(c**(n-1-j)*orbit[j] for j in range(n));near((A-c*I)@S,-c**n*e)
                    assert abs(np.linalg.norm(S))>=r**(M-1)-1e-12;cnt['complex_mixed_tail_quasimodes']+=1
        two_dirichlet=2*np.sin(pi/(2*T+2));assert two_dirichlet>1.5*st;cnt['unit_edge_negative_controls']+=1
    for y in np.linspace(20,300,281):
        x=pi/(2*y);upper=next(t for t in range(int(np.ceil(y-5)),int(np.floor(y-2))+1) if not t%2);lower=int(np.ceil(y+2));assert lower<=y+4
        su=2*np.sin(pi/(4*upper+2));sl=2*np.sin(pi/(4*lower+2));assert (su-x)*upper**2>.5 and (x-sl)*lower**2>.5;cnt['mixed_boundary_roundings']+=1
    for n in (4,7,12):
        for j in range(15):
            U=unitary(n);W=unitary(n);sp=np.linspace(0,1,n);weights=(1-sp)**3+.02
            H=(U*sp)@U.conj().T;Omega=(U*weights)@U.conj().T+.02*(W*weights[::-1])@W.conj().T
            assert np.linalg.norm(H@Omega-Omega@H)>1e-4;v=np.trace(Omega).real;loss=np.trace(H@Omega).real;cap=np.linalg.eigvalsh(Omega)[-1]
            for x2 in (.42,.65,.85):
                mask=sp<=x2;P=(U*mask)@U.conj().T;mass=np.trace(P@Omega).real
                assert mass>=v-loss/x2-1e-9 and mask.sum()>=mass/cap-1e-9;cnt['noncommuting_trace_projectors']+=1
    assert all(v>0 for v in cnt.values());print(json.dumps({'status':'PASS','numpy':np.__version__,'independent_native_tower_simulation':False,'counts':cnt},sort_keys=True))
if __name__=='__main__':main()
