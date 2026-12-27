"""Finite exact guards for first-clock actual half-character separation (not asymptotics)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product
# Actual fixed point plane winding/action, exact fractions.
expected={(0,0):(0,0,Q(0),Q(9,10),39212),(0,1):(0,1,Q(1,2),Q(9,10),39188),(1,0):(1,1,Q(3,4),Q(-11,10),-48612),(1,1):(1,0,Q(3,4),Q(-11,10),-49788)}
for a,b in product(range(2),repeat=2):
    q,p=Q(a,2),Q(b,2); x,y=3*q-4*p,-2*q+3*p
    n=(x-q,y-p); assert all(k.denominator==1 for k in n)
    B=(-(3*x*x-2*x*q+3*q*q)/8-n[1]*q)%1
    c=Q(-3 if b==0 else 3,5)
    # exact a_qq / pi^2: ordinary-half symbol, on each equilibrium line
    aqq=Q(-784,5)+Q(2,25)*c if a==0 else Q(984,5)+Q(98,25)*c
    # trace D Psi - 2 = 4 - 250 (a_qq/pi²) v
    k=-250*aqq
    assert (int(n[0])%2,int(n[1])%2,B,Q(9,10) if a==0 else Q(-11,10),k)==expected[a,b]
# Four signed traces, symbols are [b00 E,b01 E,b10 hF,b11 hF] with odd bare sign
for u,w in product(range(2),repeat=2):
    v=[(-1)**(u*expected[a,b][0]+w*expected[a,b][1])*(-1 if a==0 and b==1 else 1) for a,b in product(range(2),repeat=2)]
    assert v==([1,-1,(-1)**u,(-1)**u] if w==0 else [1,1,(-1)**(u+1),(-1)**u])
for x,y in product(expected,repeat=2):
    assert sum((-1)**(u*(expected[x][0]-expected[y][0])+w*(expected[x][1]-expected[y][1])) for u,w in product(range(2),repeat=2))==4*(x==y)
# Positive rational intervals for radical and slope; no floating cancellation.
lo,hi=Q(499,1000),Q(501,1000); a,b=Q(10,161),Q(10,159); e=Q(1,1000)
assert 49788*Q(1,10**8)<e
assert lo**2*(4+e)<1<hi**2*(4-e)
assert 4*(4+e)**3 < Q(161,10)**2
assert 4*(4-e)**3 > Q(159,10)**2
centre=4*lo*a*176800; oscillation=4*hi*b*1200; signed=2*lo*a*176800-4*hi*b*24
assert centre>21918 and oscillation<152 and centre-oscillation>21766 and signed>10956
assert 2*hi+1176*b*Q(1,10**8)<Q(11,10)
# Chebyshev bound from exact odd Fourier sum; strict positive expansivity margin.
q=41; second=2*q*sum((2*j)**2 for j in range(1,(q-1)//2+1)); assert second==q*q*(q*q-1)//3==941360
assert q-Q(second,50000)>20
assert Q(96)*lo*a/50000>Q(1,20000)
# Unfolded W1 constant: 21000/3 v /(2pi) = 28 tau.
assert Q(21000,3*2*125)==28
print('PASS: 4 exact physical fixed points/Hessians/colors, 4 signs, 16 orthogonality tests.')
print('PASS: exact lower gap, signed subtotal, transport constant, and Chebyshev oscillation margins.',centre,oscillation,signed,second)
