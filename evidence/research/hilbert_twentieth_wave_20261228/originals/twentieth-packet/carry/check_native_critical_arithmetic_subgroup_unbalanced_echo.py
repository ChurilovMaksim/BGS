#!/usr/bin/env python3
"""Finite relative echo identities, first jet and scalar cancellation checks.
Moderate-coupling matrix fixtures test the algebra, not the native asymptotic gap."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product
from fractions import Fraction as Q
import numpy as np


def W(a,b,n):
    x=np.arange(n);A=np.zeros((n,n),dtype=complex)
    A[x,(x+a)%n]=np.exp(1j*np.pi*((2*b*x+a*b)%(2*n))/n)
    return A


def bare(n):
    x=np.arange(n)[:,None];y=np.arange(n)[None,:]
    return np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)


def norm(A): return np.linalg.norm(A,ord=2)


def herm_exp(A,r):
    E,X=np.linalg.eigh(A)
    return (X*np.exp(1j*r*E))@X.conj().T


def matrix_controls():
    count=0;worst=0.;der_err=0.
    for n,h in ((9,3),(15,3),(25,5),(27,3),(49,7)):
        M=bare(n);Z=W(0,1,n);T=W(0,h,n);eta=h/n;tau=.037
        w=(-4,3);Tb=W(h*w[0],h*w[1],n);gamma=np.exp(2j*np.pi*(4*h*h%n)/n)
        Xs=[W(*v,n) for v in ((1,-1),(2,1),(3,0),(0,2))]
        # Direction e=(-1,0) in the ordinary-lift Fourier labels.
        freq=np.array([-1,-2,-3,0]);c=np.array([.02+.03j,-.07j,.03,.021]);
        def generator(s,der=0):
            cc=c*np.exp(2j*np.pi*s*freq)*(2j*np.pi*freq)**der
            H=sum(q*X for q,X in zip(cc,Xs))
            return H+H.conj().T
        def K(s):return herm_exp(generator(s),n*tau)
        K0=K(0)
        def E(s):return M.conj().T@K0.conj().T@K(s)@M
        def B(s):
            vals,X=np.linalg.eigh(generator(s));D=X.conj().T@generator(s,1)@X
            # integral of exp[-i n tau u (lambda_i-lambda_j)] on u in [0,1]
            d=n*tau*(vals[:,None]-vals[None,:]);I=np.exp(-.5j*d)*np.sinc(d/(2*np.pi))
            return tau*M.conj().T@X@(I*D)@X.conj().T@M
        def F(s):return T@E(s)@T.conj().T@E(s).conj().T
        errors=[norm(K(eta)-T@K0@T.conj().T),
                norm(M.conj().T@T@M-Tb),
                norm(T@Tb-gamma*Tb@T)]
        S=E(eta);U=K0@M;D=U.conj().T@T@U
        errors.append(norm(D-S@Tb));G=D.conj().T@T@D@T.conj().T
        errors.append(norm(G-gamma*Tb.conj().T@S.conj().T@T@S@T.conj().T@Tb))
        errors.append(norm(S.conj().T@T@S@T.conj().T-S.conj().T@F(eta)@S))
        for b0 in (0,h-1):
            B0=W(0,b0,n);Ds=B0.conj().T@D@B0;Gs=Ds.conj().T@T@Ds@T.conj().T
            errors.append(norm(Gs-B0.conj().T@G@B0))
            for m in (-2,1,3):
                P=W(0,h*m,n);J=P@Gs@P.conj().T@Gs.conj().T
                Hs=Gs/gamma
                errors.append(norm(J-P@Hs@P.conj().T@Hs.conj().T))
                # Scalar-commutator spectator: exact cancellation on second word.
                Bs=W(1,0,n);Bt=W(0,h,n);Gc=Bs.conj().T@Bt@Bs@Bt.conj().T
                errors.append(norm(Gc-np.trace(Gc)/n*np.eye(n)))
                errors.append(norm(Bt@Gc@Bt.conj().T@Gc.conj().T-np.eye(n)))
        eps=2e-6
        for s in (0.,eta/3,eta):
            R=E(s);DD=B(s);FF=F(s)
            exact=1j*n*R@DD
            approx=(E(s+eps)-E(s-eps))/(2*eps)
            der_err=max(der_err,norm(exact-approx));assert norm(exact-approx)<3e-7
            exact=1j*n*FF@R@(T@DD@T.conj().T-DD)@R.conj().T
            approx=(F(s+eps)-F(s-eps))/(2*eps)
            der_err=max(der_err,norm(exact-approx));assert norm(exact-approx)<3e-7
        assert max(errors)<2e-10;count+=len(errors);worst=max(worst,max(errors))
    print(f"Relative echo matrix identities: {count} exact-product comparisons, max residual {worst:.3g}; 30 right-generator numerical derivatives max residual {der_err:.3g}.")


def commuting_echo_control():
    # Commuting one-Fourier-mode fixture: exact mixed translation difference.
    # l=(1,-1) -> k*=(7,-5), so first and second shift rates -1,-7.
    # Its relative echo phase is N*tau*Delta_delta Delta_eta cos(2pi x).
    tau=.002;worst_ratio=0.;count=0
    for h in (3,5,9,21,81,243,729):
        n=h*h;eta=delta=1/h;kappa=n*eta*delta
        x=np.linspace(0,1,257,endpoint=False)
        a=-eta;b=-7*delta
        corr=np.cos(2*np.pi*(x+a+b))-np.cos(2*np.pi*(x+a))-np.cos(2*np.pi*(x+b))+np.cos(2*np.pi*x)
        exact=n*tau*corr;first=-7*(2*np.pi)**2*tau*kappa*np.cos(2*np.pi*x)
        # double integral Taylor: third derivative <= (2pi)^3;
        # |R| <= |ab|(|a|+|b|) max|f'''| / 2.
        bound=n*tau*abs(a*b)*(abs(a)+abs(b))*(2*np.pi)**3/2
        err=max(abs(np.exp(1j*exact)-np.exp(1j*first)))
        assert err<=bound+1e-8;worst_ratio=max(worst_ratio,err/bound);count+=len(x)
    # Exact first coefficient and directional multiplier (without transcendental evaluation).
    assert Q(4*7,400)>0 and Q(28,400)*Q(314,100)**2>Q(3,5)
    print(f"Critical commuting-mode echo: {count} phase comparisons with mixed Taylor budget, max ratio {worst_ratio:.5f}; exact stripe multiplier lower bound >0.6 tau.")


def exact_charge_variance_control():
    checks=0
    for p in (5,7,11):
        values=[Q(x*x,p*p) for x in range(p)];mean=sum(values)/p
        variance=sum((v-mean)**2 for v in values)/p
        assert variance>0
        for charge in product(range(-2,3),repeat=3):
            # Three pairwise-independent but not jointly independent variables
            # X,Y,X+Y on the prime cyclic group.
            xs=[charge[0]*values[a]+charge[1]*values[b]+charge[2]*values[(a+b)%p] for a,b in product(range(p),repeat=2)]
            mu=sum(xs)/len(xs);var=sum((v-mu)**2 for v in xs)/len(xs)
            assert var==variance*sum(r*r for r in charge)
            if sum(charge):assert var>0
            checks+=1
    print(f"Exact pairwise-Haar charge variance: {checks} rational nonjointly-independent tests.")


def exact_word_and_budget_control():
    count=0
    for n in (9,25,27,45,81,125,225):
        for h in range(1,n+1):
            if n%h or h*h>4*n:continue
            eta=delta=Q(h,n);kappa=n*eta*delta
            assert kappa<=4 and n*eta*delta*(eta+delta)+eta/n==2*Q(h**3,n*n)+Q(h,n*n)
            for x,y,a,b in product((0,1,n-1),(-n,-1,n+1),(0,h),(-4*h,3*h)):
                # generalized Weyl product exponents use independently chosen first coordinate c.
                c=-a
                lhs=2*b*x+a*b+2*y*(x+a)+c*y
                rhs=2*(b+y)*x+(a+c)*(b+y)+(a*y-b*c)
                assert lhs==rhs;count+=1
    print(f"Exact critical word/scale arithmetic: {count} integer phase and rational echo budget tests.")


if __name__=='__main__':
    matrix_controls();commuting_echo_control();exact_charge_variance_control();exact_word_and_budget_control()
