if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

"""Finite adversarial controls for the annular Clark probe theorem.
Uses NumPy; none of these finite comparisons establishes a native limiting law.
"""
import numpy as np
from itertools import product
from fractions import Fraction


rng=np.random.default_rng(4331877)
pi=np.pi

def qform(B,z):
    return np.einsum('...i,ij,...j->...',z.conj(),B,z).real

def random_unitary(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*(np.diag(r)/np.maximum(abs(np.diag(r)),1e-300))


def lindeberg_control():
    # Deterministic phase quadrature of non-diagonal PSD and signed rank-one/mixed
    # arrays. Scale down to probe the leading fourth-order discrepancy.
    n=3; r=48
    states=np.exp(2j*pi*np.array(list(product(np.arange(r)/r,repeat=n))))
    for spec in [[.1,1.3,1.9], [0,0,2.1],[-1.2,.7,1.5]]:
        v=random_unitary(n); M=v@np.diag(spec)@v.conj().T
        for s in [1.,.04,.002]:
            H=s*M; diag=H.diagonal().real
            actual=np.mean(np.exp(1j*qform(H,states)))
            target=1/np.linalg.det(np.eye(n)-1j*H)
            rhs=(diag**2).sum()+((H@H).diagonal().real**2).sum()
            assert abs(actual-target)<=10*rhs+1e-12
            if min(spec)>=0:
                actual=np.mean(np.exp(-qform(H,states)))
                target=1/np.linalg.det(np.eye(n)+H)
                assert abs(actual-target)<=10*(diag**2).sum()+1e-12
    print("Non-diagonal PSD and indefinite signed fourth-order bias fixtures passed.")


def gradient_controls():
    # Clustered, repeated spectral phases kept; positive trigonometric filter
    # all-origin matrix average is exact on this finite Fourier quadrature.
    N=7; v=random_unitary(N); ang=np.array([.01,.012,.04,.47,.47,.8,.99])
    origin=np.arange(211)/211
    zang=2*pi*rng.random(N); z=np.exp(1j*zang)
    filt=(1+.85*np.cos(2*pi*(ang[None,:]-origin[:,None])))**2/N
    mu=(1+.85**2/2)
    B=np.einsum('ij,tj,kj->tik',v,filt,v.conj())
    assert np.max(abs(B.mean(axis=0)-np.eye(N)*mu/N))<1e-13
    def posf(zz):
        return np.exp(-np.einsum('i,tij,j->t',zz.conj(),B,zz).real).mean()
    q=np.einsum('i,tij,j->t',z.conj(),B,z).real
    A=(np.exp(-q)[:,None,None]*B).mean(axis=0)
    grad=-2*np.imag(z.conj()*(A@z))
    assert np.sum(grad**2)<=4*mu**2/N+1e-12
    for i in range(N):
        step=np.zeros(N);step[i]=1e-5
        diff=(posf(z*np.exp(1j*step))-posf(z*np.exp(-1j*step)))/(2e-5)
        assert abs(diff-grad[i])<1e-8
    # Signed commuting filter: complex gradient uses A and A*, not only A.
    syms=(np.sin(2*pi*(ang[None,:]-origin[:,None]))-
          .5*np.cos(4*pi*(ang[None,:]-origin[:,None])))/N
    H=np.einsum('ij,tj,kj->tik',v,syms,v.conj())
    def signedf(zz):
        return np.exp(1j*np.einsum('i,tij,j->t',zz.conj(),H,zz).real).mean()
    a=np.exp(1j*np.einsum('i,tij,j->t',z.conj(),H,z).real)
    A=(a[:,None,None]*H).mean(axis=0)
    grad=z.conj()*(A@z)-z*(A.conj().T@z).conj()
    # sup averaged absolute mass of this discretized signed filter
    mu_abs=N*np.max(np.abs(syms).mean(axis=0))
    assert (abs(grad)**2).sum()<=4*mu_abs**2/N+1e-12
    for i in range(N):
        step=np.zeros(N);step[i]=1e-5
        diff=(signedf(z*np.exp(1j*step))-signedf(z*np.exp(-1j*step)))/(2e-5)
        assert abs(diff-grad[i])<1e-8
    print("Exact Fourier-origin mean, positive/signed analytic gradients and dimension-free caps passed.")


def count_interval(xs,N,l,r):
    return int(np.sum(np.floor((r-xs)/N)-np.floor((l-xs)/N)))

def floor_level_control():
    n=7
    # Deliberately noncyclic: repeated eigenphase and zero port components.
    ang=np.array([.04,.22,.22,.35,.57,.7,.92]); lam=np.exp(2j*pi*ang)
    p=np.array([.2,.1,.15,0.,.3,0.,.25]); e=np.sqrt(p)
    def fracF(x):
        z=np.exp(-2j*pi*x/n)
        H=np.sum(p*(1+z*lam)/(1-z*lam))
        b=(H-1)/(H+1)
        assert abs(abs(b)-1)<1e-9
        return (-np.angle(b)/(2*pi))%1
    for s in [.15,.73,.996]:
        W=np.diag(lam)+np.expm1(2j*pi*s)*np.outer(e,e*lam)
        xs=n*(np.angle(np.linalg.eigvals(W))/(2*pi)%1)
        for l,r in [(-.33,.79),(.47,3.8),(4.55,9.17),(-2.01,12.121),(1.72,1.81)]:
            true=count_interval(xs,n,l,r)
            base=count_interval(n*ang,n,l,r)
            pred=base+int(fracF(l)<s)-int(fracF(r)<s)
            assert true==pred
    # Exact rational integration of the same uniform s for arbitrary base counts.
    def G(u,counts,cs):
        breaks=sorted({Fraction(0),Fraction(1),*u})
        vals=0.
        for l,r in zip(breaks,breaks[1:]):
            s=(l+r)/2
            e=sum(c*max(n+int(u[2*i]<s)-int(u[2*i+1]<s),0)
                  for i,(n,c) in enumerate(zip(counts,cs)))
            vals+=float(r-l)*np.exp(-e)
        return vals
    for _ in range(600):
        u=tuple(Fraction(int(x),19) for x in rng.integers(0,20,size=6))
        v=tuple(Fraction(int(x),19) for x in rng.integers(0,20,size=6))
        cnt=tuple(int(x) for x in rng.integers(0,20,size=3))
        cs=tuple(2.**int(x) for x in rng.integers(0,20,size=3))
        assert abs(G(u,cnt,cs)-G(v,cnt,cs))<=float(sum(abs(a-b) for a,b in zip(u,v)))+1e-13
    print("Actual rank-one finite matrices: noncyclic spectators, repeated phases,"
          " signed endpoints, intervals through seam and common-phase clamp/Lipschitz passed.")


def boundary_control():
    # Exact Blaschke degree includes zero and three (nearly) radial-pole factors.
    zeros=np.array([0., .91*np.exp(.3j), .982*np.exp(3j),.17j])
    n=11; M=32768
    z=np.exp(2j*pi*np.arange(M)/M)
    def b(x):
        return np.prod([(x-w)/(1-w.conjugate()*x) for w in zeros],axis=0)
    bx=b(z)
    assert np.max(abs(np.abs(bx)-1))<1e-12
    for m in range(1,10):
        assert abs(np.mean(bx**m))<1e-11
    for a in [1.,.15,.011,.0007]:
        norm=np.mean(abs(bx-b(np.exp(-a/n)*z))**2)
        assert norm<=a*len(zeros)/n+1e-11
    # Haar-normalization guard |S(Aw)-S(w)| <= 2|A-1|.
    for _ in range(300):
        w=abs(rng.normal())+10j*rng.normal(); A=np.exp(5*rng.normal())
        S=lambda z:(z-1)/(z+1)
        assert abs(S(A*w)-S(w))<=2*abs(A-1)+1e-14
    print("Blaschke Haar boundary, degree radial L² and Haar normalization guards passed.")


if __name__=='__main__':
    lindeberg_control();gradient_controls();floor_level_control();boundary_control()
    # Balance exponents: epsilon, epsilon^{-1} sqrt(a), epsilon^{-4}/(a^3 L).
    beta=Fraction(1,17); gamma=4*beta
    assert gamma/2-beta==beta and 1-4*beta-3*gamma==beta
    print("Annular rate balance exact: epsilon=L^-1/17, a=L^-4/17.")
    print("No native determinant mean, canonical limit, or unweighted Sine₂ law is numerically tested.")
