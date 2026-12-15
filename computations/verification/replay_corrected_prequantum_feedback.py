#!/usr/bin/env python3
"""Exact polynomial proof guards for TRACE-765 §C of the corrected prequantum bridge.

Uses algebra of finite jets paired with test monomials. The formal epsilon
coefficients do not test the real weighted-space evolution, its trace, or BGS.
"""
from math import factorial
from collections import defaultdict

import sympy as sp

z,y,w,alpha,beta,eps=sp.symbols("z y w alpha beta epsilon", real=True)
gr,gi=sp.symbols("g_real g_imag", real=True)
I,pi=sp.I,sp.pi


def req(ok,*why):
    if not ok:
        raise ArithmeticError(why)


def norm(p):
    return {a:zq for a,q in p.items() if (zq:=sp.expand(q))!=0}


def plus(*terms):
    out=defaultdict(lambda:sp.S.Zero)
    for p in terms:
        for a,q in p.items():
            out[a]+=q
    return norm(out)


def times(p,c):
    return norm({a:c*q for a,q in p.items()})


def moment(p):
    return sp.expand(p.get(0,sp.S.Zero).subs(z,0))


def S(p,A,B):
    # S_d after conjugating by R_y; differentiation is the product
    # rule applied to exp(-i*y*z^2/2) times the polynomial.
    out={}
    for a,q in p.items():
        differentiated=sp.diff(q,z)-I*y*z*q
        out[a]=I*sp.sqrt(2*pi)*(A*z*q+I*B*differentiated)
    return norm(out)


def rates(A,B,x):
    # Part of DX acting on slope line (1,x), for a unit Fourier mode.
    J=sp.Matrix([[0,1],[-1,0]])
    d=sp.Matrix([A,B])
    h=2*pi*J*d*(d.T*sp.Matrix([1,x]))
    return sp.expand(h[1]-x*h[0]),sp.expand(h[0]/2)


def vertical(p,A,B):
    # Pair B_d with phi(w)=w^l/l!, w=xi-y, NOT with a formal delta
    # product rule. Multiplication and divergence become a*phi+v*phi'.
    v,a=rates(A,B,y+w)
    out=defaultdict(lambda:sp.S.Zero)
    for order,q in p.items():
        for l in range(order+2):
            test=w**l/factorial(l)
            paired=(-1)**order*sp.diff(a*test+v*sp.diff(test,w),w,order).subs(w,0)
            out[l]+=(-1)**l*q*paired
    return norm(out)


def moving(p,A,B):
    v,_=rates(A,B,y)
    out=defaultdict(lambda:sp.S.Zero)
    for order,q in p.items():
        # Coefficients and z held fixed. Delta shifts against a test
        # derivative in y, producing -delta' in the xi convention.
        out[order]-=v*I*z*z*q/2
        out[order+1]-=v*q
    return norm(out)


def powers(p,A,B,L):
    out=[p]
    for _ in range(L):
        out.append(S(out[-1],A,B))
    return out


def Lj(p,j,A=alpha,B=beta):
    # Independently multiply the formal exponential by (1-epsilon*S);
    # extract order j+2 after subtracting the constant and dividing eps^2.
    # This avoids using the stated closed factorial coefficients.
    e=powers(p,A,B,j+2)
    span=e[0].keys()|e[-1].keys()
    terms={}
    for a in span:
        polynomial=sum(e[l].get(a,0)*eps**l/factorial(l) for l in range(j+3))
        shifted=sum(e[l+1].get(a,0)*eps**(l+1)/factorial(l) for l in range(j+2))
        terms[a]=I*sp.expand(polynomial-shifted-e[0].get(a,0)).coeff(eps,j+2)
    v=powers(vertical(p,A,B),A,B,j)
    return plus(norm(terms),times(v[j],sp.Rational(1,factorial(j))))


def frozen(cand,A=alpha,B=beta):
    return plus(Lj(cand,0,A,B),times(moving(cand,A,B),-1))


def degree(p,a,k,parity=None):
    if any(t>a or sp.Poly(q,z).degree()>k for t,q in p.items()):
        return False
    return parity is None or all(m[0]%2==parity for q in p.values()
                                 for m,_ in sp.Poly(q,z).terms())


def main():
    eye={0:sp.S.One}
    req(rates(alpha,beta,y)==(sp.expand(-2*pi*(alpha+beta*y)**2),
                               sp.expand(pi*beta*(alpha+beta*y))),"Riccati rates")
    req(not frozen(eye),"vacuum Riccati covariance")
    bases={}
    coeffs={}
    configs=0
    for j in (1,2):
        pairs=[(a,k) for a in range(j+1) for k in range(j%2,3*j+1,2)
               if (j,a,k)!=(2,0,0)]
        bases[j]=pairs
        coeffs[j]={a:sum(sp.Symbol(f"P{j}_{a}_{k}")*z**k for aa,k in pairs if aa==a)
                   for a in range(j+1)}
        for a,k in pairs:
            template={a:z**k}
            v1=Lj(template,0)
            v2=moving(template,alpha,beta)
            req(a+1 in v1 and a+1 in v2,"moving-center order test nonvacuous",j,a,k)
            req(sp.Poly(v1[a],z).degree()==k+2 and sp.Poly(v2[a],z).degree()==k+2,
                "top degree test nonvacuous",j,a,k)
            req(degree(plus(v1,times(v2,-1)),a,k,k%2),"moving-center cancellation",j,a,k)
            configs+=1
    req(tuple(map(len,bases.values()))==(4,11),"feedback coordinate count")
    D1=plus(frozen(coeffs[1]),Lj(eye,1))
    D2=plus(frozen(coeffs[2]),Lj(coeffs[1],1),Lj(eye,2))
    req(degree(D1,1,3,1) and degree(D2,2,6,0),"D1/D2 bounds and parity")
    req(not moment(D1),"odd projected moment")
    b=-moment(D2)
    at_zero={x:0 for x in b.free_symbols if str(x).startswith("P")}
    b0=-I*pi**2*beta**2*(alpha+beta*y)**2/2
    req(sp.expand(b.subs(at_zero)-b0)==0,"literal feedback before g")
    P101,P111,P103,P202,P210=sp.symbols("P1_0_1 P1_1_1 P1_0_3 P2_0_2 P2_1_0")
    formula=(b0-sp.sqrt(2)*pi**sp.Rational(3,2)*beta**2
             *((alpha+beta*y)*P101+beta*P111+4*I*beta*P103)
             +pi*beta**2*(2*I*P202+P210))
    req(sp.expand(b-formula)==0,"full feedback polynomial")
    # Push forward of delta derivatives computed on the dual monomial,
    # together with the z dilation and the transported chirp.
    lam=sp.Symbol("lambda",positive=True)
    for pairs0 in bases.values():
        for a,k in pairs0:
            dual=(w/lam**2)**a/factorial(a)
            rate=sp.diff(dual,w,a).subs(w,0)/lam**k
            req(rate==lam**(-2*a-k) and 2*a+k>=1,"bare pushforward",a,k)
    req(sp.expand(-I*y*(z/lam)**2/2+I*(y/lam**2)*z**2/2)==0,"bare chirp")
    req(not moment(plus(D2,times(eye,b))),"feedback cancels the projected coefficient")
    print("exact Riccati covariance; moving-center basis tests",configs,
          "P1/P2 counts",len(bases[1]),len(bases[2]))
    print("exact full feedback polynomial, 15 bare rates; at P=0: -i*pi^2*beta^2*(alpha+beta*y)^2/2, before Fourier g")

    # Recover the Fourier slots from the real cosine/sine controls.
    # This is checked for generic complex coefficients, not only real g.
    regular={0:1+I*z**2,1:z**3-z}
    cases=0
    for j in (0,1,2,3):
        F,G=Lj(regular,j),Lj(regular,j,-alpha,-beta)
        req(G==times(F,(-1)**j),"symbol parity",j)
        g,gbar=gr+I*gi,gr-I*gi
        c,s=plus(times(F,g),times(G,gbar)),plus(times(F,I*g),times(G,-I*gbar))
        pos=times(plus(c,times(s,-I)),sp.Rational(1,2))
        neg=times(plus(c,times(s,I)),sp.Rational(1,2))
        req(pos==times(F,g) and neg==times(G,gbar),"pair weights once",j)
        cases+=1
    # The full b rule is linear in controls when P is held fixed,
    # including the moving-center term. Confirm before the P=0 specialization.
    fminus=plus(frozen(coeffs[2],-alpha,-beta),
                Lj(coeffs[1],1,-alpha,-beta),Lj(eye,2,-alpha,-beta))
    g,gbar=gr+I*gi,gr-I*gi
    bcos=-moment(plus(times(D2,g),times(fminus,gbar)))
    bsin=-moment(plus(times(D2,I*g),times(fminus,-I*gbar)))
    req(sp.expand((bcos-I*bsin)/2-g*b)==0
        and sp.expand((bcos+I*bsin)/2+gbar*moment(fminus))==0,"feedback pair weights once")
    print("exact conjugate Fourier pair tests",cases,"and full feedback")
    print("PASS: symbolic §C identities only; no corrected-lift analytic or trace test.")


if __name__=="__main__":
    main()
