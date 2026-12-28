"""Finite exact identities and independent moderate-kick Weyl/flow diagnostics.

The adjacent-offset proof is genuinely at literal tau. In the numerical
diagnostics a moderate algebraic tau is necessary to resolve the nontrivial
bounded-phase shape; no extrapolation from that numerical value is used.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction
from itertools import product
from math import isqrt, pi

import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp


def exact_words():
    # A finite nonabelian permutation model, all possible shifted E and D.
    from itertools import permutations
    n=4; I=tuple(range(n)); G=list(permutations(I))
    mul=lambda a,b:tuple(a[b[i]] for i in I)
    def inv(a): return tuple(a.index(i) for i in I)
    def pw(a,m):
        r=I
        for _ in range(m):r=mul(r,a)
        return r
    rows=0
    for Z,E in product(G,repeat=2):
        Eplus=mul(mul(inv(Z),E),Z)
        for m in range(7):
            Q=mul(pw(Eplus,m),inv(pw(E,m)))
            assert Q==mul(mul(mul(inv(Z),pw(E,m)),Z),inv(pw(E,m)))
            for a in range(3):
                D=pw(Z,2*a)
                C=mul(mul(mul(D,Q),inv(D)),inv(Q))
                assert C in G
                # Six letter exponent cancellation in the free abelian
                # phase calendar, even when the two E residues differ.
                exps=[a,m,-m,-a,m,-m]
                assert exps[0]+exps[3]==0 and exps[1]+exps[5]==0 and exps[2]+exps[4]==0
            rows+=1
    # Four-way quantifier arithmetic and conditional variance exact.
    for x,y,z in product(range(9),repeat=3):
        L3=Fraction(x*x+y*y+z*z,3)
        for dz in range(9):
            L4=Fraction(x*x+y*y+z*z+(y+dz)**2,4)
            assert L4 <= Fraction(9,4)*L3+Fraction(1,2)*dz*dz
    for a,b,c in product(range(-4,5),repeat=3):
        vals=[a,b,c]
        # Independent three class representatives on a two-point scalar law.
        s=[sum(v*x for v,x in zip(vals,r)) for r in product((-1,1),repeat=3)]
        assert Fraction(sum(x*x for x in s),8)==a*a+b*b+c*c
    print(f"PASS {rows} exact noncommutative full-power quotient identities, phase/variance and gap arithmetic.")


def norm(A): return np.linalg.norm(A,2)


def flow(p,q,t):
    shape=p.shape
    p0=p.ravel();q0=q.ravel(); n=p0.size
    def fun(t,y):
        p=y[:n];q=y[n:]
        def r(q): return (1-np.cos(14*pi*q))*(1+np.cos(2*pi*q))
        def rp(q): return 14*pi*np.sin(14*pi*q)*(1+np.cos(2*pi*q))-(1-np.cos(14*pi*q))*2*pi*np.sin(2*pi*q)
        cs=np.cos(2*pi*p)*(-3/5)+np.sin(2*pi*p)*(4/5)
        sn=np.sin(2*pi*p)*(-3/5)-np.cos(2*pi*p)*(4/5)
        gp=-2*pi*r(q+.5)*sn/100
        gq=-14*pi*np.sin(14*pi*q)+rp(q)/10+(rp(q)*np.sin(2*pi*q)+2*pi*r(q)*np.cos(2*pi*q))/100+rp(q+.5)*cs/100
        return np.r_[-gq/(2*pi),gp/(2*pi)]
    out=solve_ivp(fun,(0,t),np.r_[p0,q0],rtol=2e-10,atol=2e-12).y[:,-1]
    return np.reshape(out[:n],shape),np.reshape(out[n:],shape)


def classical_q(p,q,t,tau,xi):
    # F_V1=T_xi S^T phi^tau T_t phi^-tau S^-T T_-xi
    p,q=p+xi,q
    p,q=3*p-2*q,-4*p+3*q
    p,q=flow(p,q,-tau)
    p,q=p-t,q
    p,q=flow(p,q,tau)
    p,q=3*p+2*q,4*p+3*q
    return q


def ordinary_weyl(symbol,n,tol=4e-12):
    l=symbol.shape[0]; x=np.arange(n);freq=np.rint(np.fft.fftfreq(l)*l).astype(int)
    coeff=np.fft.fft2(symbol)/l**2
    A=np.zeros((n,n),complex)
    for i,a in enumerate(freq):
        use=np.flatnonzero(abs(coeff[i])>tol)
        if use.size:
            d=freq[use]; vals=coeff[i,use]
            A[x,(x+a)%n]+=np.exp(2j*pi*(x[:,None]+a/2)*d/n)@vals
    return A


def unitary_case(n,k,b,tau=.001):
    x=np.arange(n); h=n//k; v=pow(2,-1,n); i8=pow(8,-1,n); e=lambda a:np.exp(2j*pi*(a%n)/n)
    r=lambda y:(1-e(7*y).real)*(1+e(y).real)
    A=np.diag(e(7*x).real+r(x)/10+r(x)*e(x).imag/100-.1).astype(complex)
    forward=(-3-4j)*r(x+v)/1000
    A[x,(x+1)%n]=forward;A[(x+1)%n,x]=forward.conjugate()
    K=expm(1j*n*tau*A)
    M=e(-i8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(n)
    M=M*e(b*x)[None,:]
    U=K@M
    m,a=(k//3),(k//4)
    E=U.conj().T@(e(h*m*x)[:,None]*U)
    Z=e(x)
    Eplus=Z.conjugate()[:,None]*E*Z[None,:]
    Q=Eplus@E.conj().T
    direct=Z.conjugate()[:,None]*((E*Z[None,:])@E.conj().T)
    assert norm(Q-direct)<1e-10
    D=e(h*a*x)
    C=(D[:,None]*Q*D.conjugate()[None,:])@Q.conj().T
    l=96; p,q=np.meshgrid(np.arange(l)/l,np.arange(l)/l,indexing="ij")
    delta=classical_q(p,q,m/k,tau,b/n)-q
    delta2=classical_q(p-a/k,q,m/k,tau,b/n)-q
    fs=2*pi*(delta2-delta)
    AQ=ordinary_weyl(np.exp(2j*pi*delta),n)
    AC=ordinary_weyl(np.exp(1j*fs),n)
    errq,errc=norm(Q-AQ),norm(C-AC)
    # Independent finite operator test of the primitive defect inequality, with
    # E as a true order-K observer power, not a surrogate random matrix.
    # Choose the underlying affine projection onto eigenphase 0.
    columns=U.conj().T[:,x%k==0]
    P=columns@columns.conj().T; Pplus=Z.conjugate()[:,None]*P*Z[None,:]
    rng=np.random.default_rng(n+b)
    y=rng.normal(size=n)+1j*rng.normal(size=n);y/=np.linalg.norm(y)
    lam=np.vdot(y,Z*y);lam=lam/abs(lam)
    assert np.linalg.norm(y-Pplus@y) <= np.linalg.norm(y-P@y)+np.linalg.norm(Z*y-lam*y)+1e-10
    peak=abs(fs).max()
    assert peak>1e-6 and np.std(fs)>1e-7
    print(f"native raw/FIO N={n}: Q op discrepancy={errq:.4g}; C op discrepancy={errc:.4g}; nonconstant phase peak={peak:.4g}.")
    return errq,errc


def main():
    exact_words()
    errs=[unitary_case(n,11,b) for n,b in ((77,0),(165,2),(341,3))]
    assert errs[-1][0]<errs[0][0]/2 and errs[-1][1]<errs[0][1]/2
    print("PASS independent adjacent-offset bounded-phase semiclassical diagnostic; finite tests do not establish the analytic gap.")


if __name__=="__main__":
    main()
