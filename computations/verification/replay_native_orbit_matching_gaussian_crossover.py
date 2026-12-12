"""Exact rational parameter checks for the Gaussian radius transition.
Analytic input: the stated pressure disk bound and quadratic jet, not inferred here.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import isqrt
def arc(d):
    def partial(n):
        return sum(Q((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(n))
    return partial(40),partial(41)
def check():
    a,b=arc(5); c,d=arc(239)
    pl,pu=16*a-4*d,16*b-4*c
    K=Q(62677248488,32000000)
    kl,ku=K*pl*pl,K*pu*pu
    s=10**36
    r=isqrt(2*s*s)
    u=sum(Q(1,(2*k+1)*(2**k)) for k in range(120))
    # H=sqrt(2) sum ((2k+1)2^k)^(-1).
    hl=Q(r,s)*u
    hu=Q(r+1,s)*(u+Q(1,241*2**119))
    z=Q(1,10**160)
    E=Q(6,100*10**183)/(1-Q(1,10**61))
    Pl,Pu=hl/2-ku*z/8-E,hu/2-kl*z/8+E
    xl,xu=hl-4*E,hu+4*E
    gl,gu=kl/4-6*E/z,ku/4+6*E/z
    vl,vu=kl-32*E/z,ku+32*E/z
    assert min(Pl,xl,gl,vl)>0
    Dl,Du=2-gu*z/xl,2-gl*z/xu
    assert 1<Dl<Du<2
    sl=2*Pl**2*vl/(Du*xu**3)
    su=2*Pu**2*vu/(Dl*xl**3)
    tl=gl/(2*Du*xu)
    tu=gu/(2*Dl*xl)
    assert Q('52.360626673748')**2<sl<su<Q('52.360626673749')**2
    assert Q('685.408806416916')<tl<tu<Q('685.408806416917')
    print('52.360626673748 < sigma/tau < 52.360626673749')
    print('685.408806416916 < (1/D-1/2)/tau^2 < 685.408806416917')
if __name__=='__main__':
    check()
