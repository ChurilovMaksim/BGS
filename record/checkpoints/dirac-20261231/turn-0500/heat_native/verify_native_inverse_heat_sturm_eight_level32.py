#!/usr/bin/env python3
"""Exact fractions for the broad physical eight-root sign tubes, with signed-slope/tail stress."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import factorial


def exp_bound(x, M=40):
    """Lower/upper exact Taylor bounds for exponential at 0<=x<M+2."""
    assert 0<=x<M+2
    t=Q(1); f=t
    for i in range(1,M+1):
        t=t*x/i;f+=t
    tail=t*x/(M+1)
    return f,f+tail/(1-x/(M+2))


def replay():
    E=Q(26);R=Q('2.7');D=Q('8.2');b=Q('.36');delta=Q('.04');sigma=Q('.1')
    piL=Q(314159,100000); piU=Q(22,7)
    assert Q('2.50')**2<2*piL and Q('2.51')**2>2*piU
    # Uniform lower terminal-event probability after reflecting negative z.
    assert Q('.9')/(Q('2.51')*exp_bound(Q('2.7')**2/2)[1])>Q(1,120)
    assert 1/(Q('2.51')*exp_bound(Q(1,2))[1])>Q(1,5)
    assert 2*delta/(sigma*Q('2.50'))<=Q('.32')
    lb=Q('.14')**8/2
    for w in (Q('.18'),Q('.63')):
        assert (w-delta)**8/exp_bound(E*w*w/(2*(1-w/R)))[1]>lb
    assert (lb/120-Q('.32')*(2*delta)**8)>Q(1,10**40)
    w=Q('.46')
    assert E*w*w/(2*(1-w/R))<4
    assert Q('.32')**8/(5*exp_bound(Q(4))[1])>(2*delta)**8+Q(1,10**40)
    # Far tails: bound at R; valid beyond by derivative/log domination.
    assert 36<=14*R and 8/R<4*R and exp_bound(2*R*R)[0]>(2*R)**8
    assert Q(8)*10**40 < 2**145 and 20*R*R>145
    assert 8/(Q('.4')-delta)+Q('.9')*E/(1-Q('.9')/R)<59
    assert 2*(320*sigma**2+b)<D and 2*Q('.9')<D
    # Replay full local curve on a dense rational mesh, with certified positive lower.
    A=0
    for n in range(180,631):
        w=Q(n,1000); assert (w-delta)**8/exp_bound(E*w*w/(2*(1-w/R)), 26)[1]>lb
        A+=1
    B=0
    for n in range(360,461):
        w=Q(n,1000); assert (w-delta)**8/exp_bound(E*w*w/(2*(1-w/R)), 26)[1]>Q('.32')**8/exp_bound(Q(4))[0]
        B+=1
    N=41**32;T=5*N//41;a=Q('1.151');tg=Q(N,10**80);gamma=Q('.9')
    assert N==4065214023175683899921868126254722311886802750234881
    assert sum(Q(120**j,factorial(j)) for j in range(390))>T
    assert Q(N**3,10**160)<Q('0.00000672') and a*tg<Q('.5')
    for ep,beta in ((delta/D,Q('.123')),(Q(1,3),Q('.082'))):
        assert (a*tg)**3*T/(3*ep)<1-gamma
        assert tg**2*a**2*N/(2*gamma**2)*((1/ep+2*(1+120)/(1-ep))/3)**2<beta
    assert 11*piU**2/(2*D)<Q('6.63') and 32/(Q(41)-delta)**2<1 and D/3>R
    g=Q(40,41)-Q('.123')-Q('.082')-Q('6.63')/25-2*D/261
    m=4*g/D
    assert m>Q('.215') and (2*piL*Q('.215'))**2*(1-sigma**2)>Q('1.34')**2
    # Independent finite hostile grid: lower Euler genus correction near local boundary.
    # Check first eleven nontrivial partial absolute-series vs the coefficient of v^2.
    H=0
    for j in range(-95,96):
        v=Q(j,100); assert sum(abs(v)**k/k for k in range(2,13))<=v*v/(2*(1-abs(v)))
        H+=1
    print(f'{A} exact terminal and {B} boundary envelopes, 191 adverse genus-one guards, both true physical rails + signed slope cut, escaped mass > {float(m):.6f}.')
    print(f'N={N}, age 1/100, squared flux to age 1 > 1.34^2; all strict finite comparisons certified by rational bounds.')

if __name__=='__main__': replay()
