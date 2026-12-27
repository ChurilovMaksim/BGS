#!/usr/bin/env python3
"""Finite block/adjoint checks, sparse-array adversaries, and stationary normalization.
No finite computation decides the true N→∞ microscopic occupancy of the native map.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction
from math import sqrt
import numpy as np


def qr(rng,n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); q,r=np.linalg.qr(z)
    return q@np.diag(np.exp(-1j*np.angle(np.diag(r))))

def check(V,d,r):
    n=len(V); A=V[:d,:d]; B=V[:d,d:]; C=V[d:,:d]; D=V[d:,d:]; X=np.linalg.solve(np.eye(d)-A,B); W=D+C@X
    J=np.eye(n,dtype=complex)[:,d:]; i=np.eye(n,dtype=complex)[:,:d]; h=1-r; H=lambda Y:h*np.linalg.inv(np.eye(len(Y))-r*Y)
    assert np.linalg.norm(np.eye(n-d)-W.conj().T@W)<1e-10
    HV=H(V); HW=H(W); GV=HV@HV.conj().T; GW=HW@HW.conj().T
    rho=np.linalg.norm(A,2); Jh=np.trace(i.conj().T@GV@i).real
    assert rho<1-1e-8 and np.linalg.norm(HV@J-J@HW-(np.eye(n)-HV)@i@X@HW)<5e-10
    Kinv=np.linalg.inv(np.eye(d)-i.conj().T@HV@i); assert np.linalg.norm(Kinv,2)<=3/(1-rho)+1e-7
    E=HV-J@HW@J.conj().T; E2=GV-J@GW@J.conj().T
    singular=np.linalg.svd(E,compute_uv=False); assert (singular>1e-9).sum()<=2*d
    bound=sqrt((1+4*(3/(1-rho))**2)*max(0,Jh)); assert np.linalg.norm(E)<=bound+1e-10
    assert singular.sum()<=sqrt(2*d)*np.linalg.norm(E)+1e-9
    assert np.linalg.svd(E2,compute_uv=False).sum()<=2*singular.sum()+1e-9
    return J@GW@J.conj().T,GV,Jh


def adjoint(N,rng):
    EV=qr(rng,N); angles=np.linspace(0,5.2,N)**1.11; U=EV@np.diag(np.exp(1j*angles))@EV.conj().T
    raw=np.kron(U,U.conj()); e=np.eye(N*N,dtype=complex); phi=np.eye(N).reshape(-1)/sqrt(N)
    p=[e[:,i*N+i]-e[:,N*N-1] for i in range(N-1)]; P=np.linalg.qr(np.asarray(p).T)[0]
    R=e[:,[i*N+j for i in range(N) for j in range(N) if i!=j]]; S=np.column_stack((P,R))
    assert np.linalg.norm(S.conj().T@S-np.eye(N*N-1))<2e-13
    Q=S.conj().T@raw@S; h=1/N; r=1-h; ext,centered,_=check(Q,N-1,r)
    EI=np.outer(phi,phi); full=EI+S@centered@S.conj().T; out=EI+S@ext@S.conj().T
    HF=h*np.linalg.inv(np.eye(N*N)-r*raw); assert np.linalg.norm(full-HF@HF.conj().T)<2e-12
    partial=lambda Z:np.einsum('ijkj->ik',Z.reshape(N,N,N,N)); D=partial(full); DW=partial(out)
    vals=(h**2/abs(1-r*np.exp(1j*(angles[:,None]-angles)))**2).sum(axis=1)
    assert np.max(abs(EV.conj().T@D@EV-np.diag(vals)))<2e-12
    assert np.linalg.norm(partial(EI)-np.eye(N)/N)<2e-14
    assert np.linalg.svd(D-DW,compute_uv=False).sum()<=np.linalg.svd(full-out,compute_uv=False).sum()+2e-12
    # A two-copy test must keep the shared eigenindex: stationary projector on
    # legs 1/4 (one ordinary, one conjugate), not the unconstrained square.
    G2=np.abs(EV.conj().T@D@EV); tri=sum(x*x for x in vals)
    assert abs(np.trace(D@D).real-tri)<1e-10 and (N==1 or abs(tri-np.trace(D).real**2)>1e-3)



def stationary(N,rng):
    # Repeated phase differences at a nonidentity carrier, shared stationary
    # directions at eta=1 and a carrier outside the pair spectrum.
    q=17
    residues=[0,1,2,4,6,9,13][:N]
    EV=qr(rng,N); angles=(2*np.pi/q)*np.array(residues)
    U=EV@np.diag(np.exp(1j*angles))@EV.conj().T
    raw=np.kron(U,U.conj()); e=np.eye(N*N,dtype=complex); phi=np.eye(N).reshape(-1)/sqrt(N)
    P=np.linalg.qr(np.asarray([e[:,i*N+i]-e[:,N*N-1] for i in range(N-1)]).T)[0]
    R=e[:,[i*N+j for i in range(N) for j in range(N) if i!=j]]
    Sbase=np.column_stack((P,R)); Q=Sbase.conj().T@raw@Sbase; d=N-1
    rho=np.linalg.norm(Q[:d,:d],2); H=abs(EV)**2; eps=H.max()
    partial=lambda Z:np.einsum('ijkj->ik',Z.reshape(N,N,N,N))
    one=lambda Z: np.linalg.svd(Z,compute_uv=False).sum()
    def ker(Z):
        uu,s,vh=np.linalg.svd(Z)
        T=vh.conj().T[:,s<1.e-9]
        return T@T.conj().T
    repeats=0
    for ell in list(range(q)) + [.371]:
        eta=np.exp(2j*np.pi*ell/q); V=eta.conjugate()*Q
        A,B,C,D=V[:d,:d],V[:d,d:],V[d:,:d],V[d:,d:]
        W=D+C@np.linalg.solve(np.eye(d)-A,B)
        EG=ker(np.eye(N*N-1)-V); EE=ker(np.eye(len(W))-W)
        pairs=[(i,j) for i in range(N) for j in range(N) if (residues[i]-residues[j])%q==ell]
        repeats += ell!=0 and len(pairs)>=2
        if pairs:
            EEij=np.column_stack([np.outer(EV[:,a],EV[:,b].conj()).reshape(-1) for a,b in pairs])
            mark=EEij[[N*i+i for i in range(N)],:]
            Sp=EEij.copy(); Sp[[N*i+i for i in range(N)],:]=0
        else: Sp=np.zeros((N*N,0),complex); mark=np.zeros((N,0),complex)
        lhs=R@EE@R.conj().T; EI=np.outer(phi,phi) if ell==0 else np.zeros((N*N,N*N))
        target=EV[:,[a for a,b in pairs]]@EV[:,[a for a,b in pairs]].conj().T
        assert np.linalg.norm(partial(EI+Sbase@EG@Sbase.conj().T)-target)<2e-10
        assert np.linalg.norm(partial(lhs+EI)-target,2)<=2*sqrt(eps)+(1+8/(1-rho))*eps+1/N+1e-10
        assert np.linalg.norm(Sp.conj().T@Sp-(np.eye(len(pairs))-mark.conj().T@mark))<2e-12
        if len(pairs):
            exact=Sp@np.linalg.pinv(Sp.conj().T@Sp, rcond=1e-9)@Sp.conj().T
            assert np.linalg.norm(lhs-exact)<2e-10
            lhs2=partial(Sp@mark.conj().T@mark@Sp.conj().T)
            assert np.linalg.norm(lhs2,2)<=4*eps+1e-10
        if ell==0:
            EGraw=Sbase@EG@Sbase.conj().T
            assert abs(one(EGraw-lhs)-2*one(H-np.ones((N,N))/N))<2e-10
            assert abs(one(EGraw-lhs)-2*one(P.conj().T@EGraw))<2e-10
    assert repeats>0
    return q+1


def sparse_arrays():
    for k in (8,16,32,64,128):
        N=k*k; bins=[1]*N
        for i in range(1,k): bins[i]=0
        bins[0]=k
        assert sum(bins)==N and 1<=Fraction(sum(v*v for v in bins),N)<2
        assert Fraction(bins[0]**2,N)==1 and Fraction(bins[0],N)==Fraction(1,k)
        # Put the k selected sites at exactly the same angle in this adversary.
        # The rank-o(N) test has unnormalized band energy sum(w)/N, not zero.
        m=np.arange((5*N+3)//4,7*N//4+1); w=16*np.maximum(0,1-4*abs(m/N-1.5))**2
        assert abs(float(w.sum()/N-8/3))<=2/N
        # All shifted clock bins have O(1) load. Moving M≈N^(1/3) points
        # can concentrate order M² into an exceptional bin but that is o(N).
        M=round(N**(1/3)); assert M*M/N <= 2*N**(-1/3)
    print('PASS sparse eigenweights: C_N uniformly bounded while a vanishing-rank set retains unit normalized collision mass and O(1) band energy; small-reserve contrasting bound')


if __name__=='__main__':
    rng=np.random.default_rng(20261227)
    for n in (6,9,15):
        for d in (1,2):
            Q=qr(rng,n)
            for arg in (0.,.31,1.77):
                for r in (.5,.74,.98,1-1e-4): check(Q*np.exp(1j*arg),d,r)
    for N in (3,4,5): adjoint(N,rng)
    # Genuine stationary graph in a nongeneric model: each swap has eigenvalue 1.
    swap=np.array([[0,1],[1,0]],complex); check(swap,1,.999999)
    print('PASS 72 dense arbitrary-port resolvents + exactly stationary swap, 3 genuine adjoints with diagonal ports; rank/HS/trace norms, scalar E_I, Floquet row arithmetic and exterior partial trace')
    n=sum(stationary(N,rng) for N in (5,6,7)); print(f'PASS {n} stationary carrier incidence cases: matched repetitions/nonexistent carriers, centered scalar, Gram inverse, partial traces and exact 2||H_c||_1 at eta=1')
    sparse_arrays()
