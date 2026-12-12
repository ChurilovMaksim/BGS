#!/usr/bin/env python3
"""Exact rational guards for the real-h Wiener harmonic argument.
The two-dimensional fibre fixture is synthetic. It checks the graph, winding,
conjugation and residual identities, not the physical analytic estimates.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product


def constants():
    a=Q(1,10**5)
    T=Q(1,6*10**80)  # t_*<T, since pi>3
    x=Q(7,10**6)+300*T
    assert x+2*a < Q(28,10**6) < Q(1,1000)
    # Centered phase on the complex strip: straight Hessian and saturated tails.
    assert 8*2*10**7<=10**9
    assert max(10**9,20/a**2+4*10**4/a)*T < Q(1,10**69)
    # A more direct zeroth-order margin after strip pullback.
    r0=Q(5,10**7); u=Q(10**14,10**80)
    assert 6*(r0-u)>Q(2,10**6)
    # sum_Z^2 exp(-c |n|_1)=(1+2/(exp(c)-1))^2.
    assert (1+10**6)**2 * 2*10**19*T < Q(1,10**46)
    lo,hi=Q(14142135,10**7),Q(14142136,10**7)
    assert lo**2<2<hi**2
    rho=3-2*lo
    r=Q(25,10**5); eps=Q(1,10**4); gap=Q(2,10**4)
    assert eps*(1+r)<gap
    assert (rho*r+eps*(1+r))/(1-gap)<r
    assert (rho+eps*(1+r))/(1-gap)<Q(172,1000)
    residual=(hi-1)/2+eps+gap*(1+r)/(1-r)+2*r/(1-r)
    assert residual<Q(209,1000)
    assert residual/(1-gap)<Q(22,100)<1


zero=(Q(0),Q(0)); one=(Q(1),Q(0)); I=(Q(0),Q(1))
def real(a):
    return Q(a),Q(0)
def add(a,b):
    return a[0]+b[0],a[1]+b[1]
def neg(a):
    return -a[0],-a[1]
def conj(a):
    return a[0],-a[1]
def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm2(a):
    return mul(a,conj(a))[0]
def div(a,b):
    return mul(mul(a,conj(b)),real(1/norm2(b)))
def pp(a,k):
    assert k>=0
    z=one
    for _ in range(k):
        z=mul(z,a)
    return z
def unit(t):
    return div((Q(1),t),(Q(1),-t))


eye=(one,zero,zero,one)
reflect=(one,zero,zero,neg(one))
def mm(a,b):
    return tuple(add(mul(a[2*i],b[j]),mul(a[2*i+1],b[j+2]))
                 for i,j in product(range(2),repeat=2))
def inv(a):
    det=add(mul(a[0],a[3]),neg(mul(a[1],a[2])))
    return tuple(div(v,det) for v in (a[3],neg(a[1]),neg(a[2]),a[0]))
def tr(a):
    return add(a[0],a[3])


def fibre(m,K):
    def basis(j,sign):
        w=(Q((j+1)*sign,10**6*K),Q(-sign,10**6))
        xi=(Q((j+2)*sign,10**6),Q(sign,10**6*K))
        return one,neg(xi),w,one
    def edge(j,sign,d1,d2):
        return mm(mm(basis((j+1)%m,sign),(d1,zero,zero,d2)),inv(basis(j,sign)))
    total=eye
    trans=eye
    principal=one
    amp=Q(1)
    rt=unit(Q(1,K*12**m))
    az=mul(real(6**(m-1)),add(rt,neg(one)))
    for j in range(m):
        aj=Q(1)+Q(1+j,10**6*K**2)
        gj=mul(real(aj),unit(Q(1+j,10**6*K)))
        alpha=az if j==0 else real(Q(1,6))
        assert norm2(alpha)<Q(1,5)**2
        e=edge(j,1,gj,mul(gj,alpha))
        assert edge(j,-1,gj,mul(gj,alpha))==mm(mm(reflect,e),reflect)
        total=mm(e,total)
        trans=mm(edge(j,1,zero,alpha),trans)
        principal=mul(gj,principal)
        amp*=aj
    assert add(one,tr(trans))==rt
    linear=mul(principal,rt)
    assert tr(total)==linear and norm2(linear)==amp**2
    return linear,amp,div(linear,real(amp))


def test():
    count=0
    for m,N in product(range(1,7),(3,5,7,9)):
        a,amp,p=fibre(m,N)
        for k in sorted({-N,-3,-2,-1,1,2,3,N}):
            t=abs(k)
            b,_,_=fibre(m,t*N)
            multiplier=div(mul(real(amp),pp(p,t)),b)
            if t==1:
                assert multiplier==one
            for sign in (-1,1):
                winding=mul(I,real(sign))
                bN=mul(pp(winding,N),a)
                bK=mul(pp(winding,t*N),b)
                zeta=div(bN,real(amp))
                left=mul(real(amp),pp(zeta if k>0 else conj(zeta),t))
                right=mul(multiplier,bK)
                assert left==(right if k>0 else conj(right))
                count+=1
    return count


if __name__=="__main__":
    constants()
    print("strip, contraction and inverse constants PASS")
    print("rational complex graph and harmonic guards",test())
