"""Finite exact arithmetic and deterministic numerical checks for clock consistency.

Synthetic spectra test overlap, Fejer and centering normalizations. They are
not computations of the native spectrum or a verification of an asymptotic law.
"""
from fractions import Fraction
import numpy as np


def require(cond, label):
    if not cond:
        raise ArithmeticError(label)


def exact_deck_margins():
    total=0
    for n in range(3,1200,2):
        for m in ((5*n+3)//4, (7*n)//4):
            require(5*(-22*m+16*(n-1)) <= -46*m-80, "full centered Weyl deck margin")
            total+=1
    return total


def exact_overlap_and_fejer():
    counts=0
    for n in range(3,100,2):
        m0,m1=(5*n+3)//4,(7*n)//4
        Q=2*(m1+1)+1
        for m in range(m0,m1+1):
            require(Fraction(Q-m,Q)>Fraction(1,2), "Fejer band majorant")
            counts+=1
    return counts


def make_basis(n,block):
    q=np.zeros((n,n),dtype=complex)
    for start in range(0,n,block):
        width=min(n-start,block)
        j=np.arange(width)
        q[start:start+width,start:start+width]=np.exp(2j*np.pi*j[:,None]*j[None,:]/width)/np.sqrt(width)
    return q


def verify_numeric(n,block,moved):
    i=np.arange(n)
    rng=np.random.default_rng(20261214+n+block+int(moved*100))
    lam=np.mod((i+0.12*rng.normal(size=n))/n,1)
    mu=np.mod(lam+(0.04*rng.normal(size=n)+moved*np.cos(i))/n,1)
    q=make_basis(n,block)
    pi=np.abs(q)**2/n
    require(np.max(np.abs(pi.sum(axis=0)-1/n))<1e-14 and np.max(np.abs(pi.sum(axis=1)-1/n))<1e-14,
            "overlap has uniform marginals")
    delta=np.mod(mu[None,:]-lam[:,None]+0.5,1)-0.5
    near=np.abs(delta)<1/n
    energy=np.sum(pi*np.minimum(1,(n*delta)**2))
    E=[]; S=[]; T=[]; far=[]
    m0,m1=(5*n+3)//4,(7*n)//4
    for m in range(m0,m1+1):
        ea=np.exp(2j*np.pi*m*lam)
        eb=np.exp(2j*np.pi*m*mu)
        h=(q*eb[None,:])@q.conj().T-np.diag(ea)
        a=np.sum(np.abs(h)**2)/n
        t=np.trace(h)/n
        centered=h-t*np.eye(n)
        expr=np.sum(pi*np.abs(np.exp(2j*np.pi*m*delta)-1)**2)
        th=np.sum(pi*ea[:,None]*(np.exp(2j*np.pi*m*delta)-1))
        require(abs(a-expr)<1e-11 and abs(t-th)<1e-11,"spectral coupling identities")
        e=np.sum(np.abs(centered)**2)/n
        require(abs(e+abs(t)**2-a)<1e-11,"centering Pythagoras")
        E.append(a); S.append(e); T.append(abs(t)**2)
        far.append(np.sum(pi*(~near)*ea[:,None]*(np.exp(2j*np.pi*m*delta)-1)))
    # Uniformly safe numerical checks; the continuum inequalities are analytic.
    require(0.01*energy <= np.mean(E) <= 160*energy, "linear clock comparison")
    require(np.sum(np.abs(far)**2)<=4*len(far)*(pi*(~near)).sum()**2+1e-12,
            "far component quadratic in mass")
    return len(E)


if __name__=="__main__":
    nb=sum(verify_numeric(n,k,d) for n in (15,23,37,53) for k in (1,3,7) for d in (0.,0.35))
    print(f"PASS exact_deck_ranges={exact_deck_margins()} exact_fejer_weights={exact_overlap_and_fejer()} synthetic_clock_checks={nb}")
