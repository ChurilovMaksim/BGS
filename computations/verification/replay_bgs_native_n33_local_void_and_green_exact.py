#!/usr/bin/env python3
"""Exact finite arithmetic controls for the local void and unweighted Green comparison.

These check proof constants, not native eigenphases, the certified input first return,
the analytic proof, or a tower limit. No third-party dependencies.
"""
from fractions import Fraction as Q
from math import factorial

guards = 0

def check(test, note):
    global guards
    guards += 1
    if not test:
        raise ArithmeticError(note)

def taylor_interval(lo, hi, powers):
    lo_value = Q(0)
    hi_value = Q(0)
    for k, sign in powers:
        if sign == 1:
            lo_value += lo**k / factorial(k)
            hi_value += hi**k / factorial(k)
        else:
            lo_value -= hi**k / factorial(k)
            hi_value -= lo**k / factorial(k)
    return lo_value, hi_value

pi_lo, pi_hi = Q('3.14159'), Q('3.14160')
D = Q(41, 5)
N = 41**33
delta = Q('0.03585')
x0, x1 = Q(35,82), Q(55,82)
sin7 = [(k, (-1)**j) for j,k in enumerate(range(1,8,2))]
sin9 = [(k, (-1)**j) for j,k in enumerate(range(1,10,2))]
cos4 = [(k, (-1)**j) for j,k in enumerate(range(0,5,2))]
cos8 = [(k, (-1)**j) for j,k in enumerate(range(0,9,2))]
check(taylor_interval(x0*pi_lo,x0*pi_hi,cos4)[1] < Q('.236'), 'center cosine')
check(taylor_interval(x0*pi_lo,x0*pi_hi,sin7)[0] > Q('.972'), 'center sine lower')
check(taylor_interval(x0*pi_lo,x0*pi_hi,sin9)[1] < Q('.975'), 'center sine upper')
check(taylor_interval(x1*pi_lo,x1*pi_hi,cos8)[1] < -Q('.51'), 'endpoint cosine')
check(Q('.7662') < 2*pi_lo/D < 2*pi_hi/D < Q('.7663'), 'phase slope')
check(-Q('.006') < Q('.7662')*Q('.972')-Q('.75') < Q('.7663')*Q('.975')-Q('.75') < Q('.006'), 'tangent derivative')
check(Q('.014')-Q('.006') > 0, 'full interval tangent')

c = Q(22,7)**2
r = Q(9,10)
A = [Q(1),-c/6,c*c/120,-c*c*c/5040]
P_end = sum(a*r**(2*i) for i,a in enumerate(A))
trace2 = sum(a*b*(4*r**(2*(i+j)+1)/(2*(i+j)+1)-2*r**(2*(i+j)+2)/(2*(i+j)+2))
                for i,a in enumerate(A) for j,b in enumerate(A))
check(P_end == Q(101248838561,1029428750000) > 0, 'positive sine polynomial')
check(trace2 == Q(15006799577735611328090511657,9643484317071718750000000000)>Q(31,20), 'trace square')
check(9**80*500**31 < 11**31*40**80, 'void mean .022')
hole = Q(47,82)-Q(4,3)*delta
check(hole>Q('.5253'), 'native hole lower')
check(Q(47,82)-Q(4,3)*Q('.413') > Q('.0225'), 'conditional .587 floor')
p_max = Q('.022')
cheby = 4*p_max*(1-p_max)/(Q('.5253')-p_max)**2
check(cheby<Q('.34') and Q('.34')/N<Q('2.1e-54'), 'finite Haar void variance tail')
check(4*p_max < Q('.3')**2, 'disjoint grid subset tail base')
check(1/(2*Q('.5253')-1)<20, 'random shift prefactor')
for fac1, fac2 in [(Q(2),Q(3,8)),(Q(3,2),Q(45,64)),(Q(5,4),Q(1)),(Q(1),Q(32,27))]:
    check(fac1*(25+Q(625,N*N))+fac2*4*c<72, 'x=5 kernel guard')
g0 = Q(5,36)*(4/(1-Q('.5253'))-2)
check(g0>Q('.89'), 'native G(5) lower')
check(Q(47,82)-Q(4,3)*Q('.114')>Q('.4211'), 'conditional .886 hole floor')
check(Q(5,36)*(4/(1-Q('.4211'))-2)>Q('.681'), 'conditional .886 Green lower')
check(Q('4.82')/Q('.21')**2<110, 'finite Haar Green tail')
print(f'local void and unweighted Green: {guards} exact rational guards PASS')
print('Scope: finite proof constants only; no native spectrum run or tower limit.')
