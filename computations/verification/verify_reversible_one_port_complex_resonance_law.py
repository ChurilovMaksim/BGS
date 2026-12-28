"""Finite rational and numerical controls for the rank-one resonance bridge.

These controls do not certify a microscopic law for the literal fixed map.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from cmath import exp as cexp
from fractions import Fraction as F
from itertools import product, permutations
from math import atan, cos, exp, expm1, factorial, gcd, pi, prod, tan
import numpy as np
from sympy.polys.domains import QQ_I as K


def q(a=0,b=0):
    return K(a,b)


def cj(x):
    return q(x.x,-x.y)


def eye(n):
    return [[q(int(i==j)) for j in range(n)] for i in range(n)]


def adj(a):
    return [[cj(y) for y in col] for col in zip(*a)]


def mul(a,b):
    return [[sum((x*y for x,y in zip(row,col)),q()) for col in zip(*b)]
            for row in a]


def minus(a,b):
    return [[x-y for x,y in zip(row,col)] for row,col in zip(a,b)]


def times(z,a):
    return [[z*x for x in row] for row in a]


def diag(v):
    return [[v[i] if i==j else q() for j in range(len(v))] for i in range(len(v))]


def det(a):
    """Leibniz, independent of the spectral partial-fraction calculation."""
    n=len(a)
    out=q()
    for perm in permutations(range(n)):
        inv=sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        out += (-1)**inv*prod((a[i][k] for i,k in enumerate(perm)),start=q(1))
    return out


def resolvent_cofactors():
    # Deliberately use a conjugated spectral array and direct minors separately.
    ph=[q(),q(1),q(0,1),q(-1),q(F(3,5),F(4,5)),q(F(5,13),F(-12,13))]
    zs=[q(F(2,7),F(1,4)),q(F(-1,5),F(1,9)),q(F(1,2),F(-1,3))]
    count=bad_sign=bad_conj=dark=0
    for n in (3,4,5):
        for v in ([1]*n,[1,-2,3,1,-1][:n],[1]+[0]*(n-1)):
            vv=sum(x*x for x in v)
            mix=[[q(int(i==j))-q(F(2*v[i]*v[j],vv)) for j in range(n)]
                 for i in range(n)]
            assert mul(mix,adj(mix)) == eye(n)
            for lam in (ph[1:n+1],[ph[1],ph[1],*ph[3:n+1]]):
                u=mul(mix,mul(diag(lam),adj(mix)))
                for d in range(1,min(3,n-1)+1):
                    a=[row[d:] for row in u[d:]]
                    qdim=n-d
                    for z in zs:
                        pz=prod((z-l for l in lam),start=q(1))
                        p0=prod((-l for l in lam),start=q(1))
                        qz=det(minus(times(z,eye(qdim)),a))
                        gs=mul(mix,mul(diag([q(1)/(q(1)-z*cj(l)) for l in lam]),
                                       adj(mix)))
                        g=[row[:d] for row in gs[:d]]
                        left=det(minus(g,eye(d)))*pz
                        assert left == (-z)**d*qz
                        bad_sign += left!=z**d*qz
                        if d==1:
                            qs=det(minus(eye(qdim),times(z,adj(a))))
                            assert pz == z*qz+p0*qs
                            assert (q(1)-q(1)/g[0][0])*(-p0*qs) == z*qz
                            bad_conj += pz!=z*qz+cj(p0)*qs
                        count+=1
                if v[1]==0:
                    dark+=sum(mix[0][k]==q() for k in range(n))
    assert count>100 and min(bad_sign,bad_conj,dark)>5
    return count,bad_sign,bad_conj,dark


def boundary_velocity():
    circle=[q(1),q(0,1),q(-1),q(0,-1),
            q(F(3,5),F(4,5)),q(F(-5,13),F(-12,13))]
    inside=[q(),q(F(3,5)),q(F(-1,3),F(2,5)),q(F(2,7),F(-3,4))]
    good=dark=wrong=0
    for b,a in product(circle,inside+circle):
        if a==b:
            continue
        den=(b-a)*(q(1)-cj(a)*b)
        speed=(q(1)-a*cj(a))*b/den
        poisson=(q(1)-a*cj(a))/((b-a)*cj(b-a))
        assert speed==poisson and speed.y==0 and speed.x>=0
        if a*cj(a)==q(1):
            assert speed==q() and (b-a)/(q(1)-cj(a)*b)==-a
            dark+=1
        else:
            assert speed.x>0
        if q(1)-a*b!=q():
            wrong+=((q(1)-a*cj(a))*b/((b-a)*(q(1)-a*b)))!=speed
        good+=1
    assert min(dark,wrong)>5
    return good,dark,wrong


def finite_lift():
    """Product ergodicity is strictly stronger than base ergodicity."""
    unique=counter=0
    for size in (2,3,4):
        for order in (2,3,4,5):
            for increments in product(range(order),repeat=size):
                states=set(product(range(size),range(order)))
                cycles=[]
                while states:
                    x,b=next(iter(states))
                    touched=[]
                    while (x,b) in states:
                        states.remove((x,b))
                        touched.append((x,b))
                        x,b=(x+1)%size,(b+increments[x])%order
                    cycles.append(touched)
                expected=gcd(sum(increments),order)
                assert len(cycles)==expected
                for c in cycles:
                    assert len(c)==size*order//expected
                    assert len({x for x,b in c})==size
                if expected==1:
                    unique+=1
                else:
                    # Each orbit separately gives a different invariant lift
                    # with exactly the same uniform base marginal.
                    counter+=1
    assert unique>100 and counter>100
    return unique,counter


def scaled_kernel(d,n,dx,y,v):
    # Directly rescale the finite disk monomial kernel; use expm1 so that
    # the small radial weights are accurate at larger N.
    a=-expm1(-2*y/n)
    b=-expm1(-2*v/n)
    c=y+v-2j*pi*dx
    finite=2/n**2*exp(-(y+v)/n)*(a*b)**((d-1)/2)/factorial(d-1)
    finite*=sum(prod(j+k for k in range(1,d+1))*cexp(-c*j/n)
                for j in range(n-d))
    integral=factorial(d)*(1-cexp(-c)*sum(c**k/factorial(k)
                           for k in range(d+1)))/c**(d+1)
    limit=2**d*(y*v)**((d-1)/2)*integral/factorial(d-1)
    return finite,limit


def kernel_check():
    errors=[]
    for d in (1,2,3):
        for dx,y,v in ((0.,.9,.9),(.73,1.1,.28),(-.49,.62,1.8)):
            vals=[scaled_kernel(d,n,dx,y,v) for n in (80,320,1280)]
            e=[abs(a-b) for a,b in vals]
            assert e[2]<e[1]<e[0] and e[2]<.0016
            assert abs(vals[2][1].imag)> .001 if dx else vals[2][1].real>0
            errors.append(e[2])
    return len(errors),max(errors)


def root_mixture_bound():
    # The exact rank-one width survival is (1-exp(-2M))/(2M), from (1).
    # All source directions are clustered. This checks an independently
    # normalized exact harmonic-tail formula against Simpson integration.
    n=4096
    for r in (.2,.5,.75,.9,.98):
        for delta in (.064,.13,.31):
            s=sum((1-r*r)/(1+r*r-2*r*cos(delta+(pi-delta)*(i+.5)/n))
                  for i in range(n))*(pi-delta)/(n*pi)
            exact=(2/pi)*atan((1-r)/(1+r)/tan(delta/2))
            assert abs(s-exact)<2e-6
    m=F(10)
    assert .049999 < (1-exp(-2*float(m)))/(2*float(m)) < .050001
    return 15



def exact_dilation_numerics():
    # Build rational Blaschke functions from prescribed zeros, recover the
    # closed level sites and positive weights, build an independently
    # orthogonalized compression, and compare its eigenvalues to the input.
    count = 0
    worst = 0.
    for roots in ((.21+.13j,.33-.2j,-.17+.28j),
                  (.25,.3,.4j,-.25j,-.35),
                  (.55,.32j,-.37,.15+.17j,-.2j,-.25+.4j)):
        a=np.array(roots,dtype=complex)
        qpoly=np.poly(a)
        for alpha in (1.,-1.,1j,.6+.8j):
            pp=np.r_[qpoly,0]-alpha*np.r_[0,np.conj(qpoly[::-1])]
            u=np.roots(pp)
            assert max(abs(abs(u)-1))<2e-13
            u=u/abs(u)
            w=1/(1+((1-abs(a[:,None])**2)/(abs(u[None,:]-a[:,None])**2)).sum(axis=0))
            assert abs(sum(w)-1)<2e-13 and np.all(w>0)
            v=np.sqrt(w)
            v[0]-=1
            h=np.eye(len(w))-2*np.outer(v,v)/np.dot(v,v)
            comp=(h@np.diag(u)@h)[1:,1:]
            recovered=np.linalg.eigvals(comp)
            error=max(min(abs(recovered-lam)) for lam in a)
            assert error < 1e-10
            worst=max(worst,error)
            count+=1
    return count,worst

def main():
    print("rational cofactors, wrong-sign, wrong-conjugation, inactive columns:",
          resolvent_cofactors())
    print("exact phase derivatives, dark factors, conjugation adversaries:",
          boundary_velocity())
    print("finite uniquely lifted vs base-only nonunique ergodic examples:",
          finite_lift())
    print("finite-to-limiting DPP kernels (cases, max error at N=1280):",
          kernel_check())
    print("Poisson tail quadratures for the width-only counterexample:",root_mixture_bound())
    print("Blaschke-to-unitary-to-compression inverse reconstructions:",exact_dilation_numerics())


if __name__=="__main__":
    main()
