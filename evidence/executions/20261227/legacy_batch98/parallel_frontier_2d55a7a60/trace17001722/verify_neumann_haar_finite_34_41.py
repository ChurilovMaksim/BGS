#!/usr/bin/env python3
"""Exact arithmetic guards for F7/F8's finite constants (not the analytic proof)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import factorial
from decimal import Decimal, localcontext
import json

p=41
L=10**42
def dec(q):
    with localcontext() as c:
        c.prec=19
        return str(Decimal(q.numerator)/Decimal(q.denominator))

# Fundamental conductor arithmetic.
assert pow(37,5,p)==1 and all(pow(37,k,p)!=1 for k in range(1,5))
assert 58**2%(p*p)==2
assert pow(119,5,p*p)==83
root=17
for s in range(1,41):
    q=p**s
    root+=q*((-(root*root-2)//q)*pow(2*root,-1,p)%p)
    assert (root*root-2)%(p*q)==0
mu=(3+2*root)%p**41
assert pow(mu,5*p**40,p**41)==1 and pow(mu,5*p**39,p**41)!=1

# Certified pi lower using two alternating Machin sums.
def atan_partial(x,last):
    return sum(((-1)**k)*x**(2*k+1)/Q(2*k+1) for k in range(last+1))
pi_lo=16*atan_partial(Q(1,5),9)-4*atan_partial(Q(1,239),8)
assert pi_lo>Q(314159,100000)
def cos_up(residue):
    k=min(residue%p,(-residue)%p)
    x=2*Q(314159,100000)*k/p
    # Positive last Taylor term and decreasing alternating tail thereafter.
    return sum(((-1)**j)*x**(2*j)/factorial(2*j) for j in range(9))
U=[pow(37,j,41) for j in range(5)]
assert sorted(U)==[1,10,16,18,37]
assert 40 not in U
lowmax=Q(-1)
arg=None
for A in range(p):
    for B in range(p):
        if A==B==0: continue
        residues=[(A*u+B*pow(u,-1,p))%p for u in U]
        ans=sum(cos_up(v) for v in residues)/5
        if ans>lowmax: lowmax,arg=ans,(A,B,residues)
assert lowmax<Q(839,1000)
assert lowmax+Q(2*5*p**10,L)<Q(84,100)
assert Q(17,41)+Q(2*5*p**10,L)<Q(84,100)

# Explicit high conductor, mixed Weyl operator, low-rank overlap and coercivity.
def exp_lower(x,n=20):
    return sum(x**j/factorial(j) for j in range(n+1))
assert exp_lower(Q(15,4))>41 and exp_lower(Q(2303,1000))>10
# Actual sum constant 1+2/(1−1/sqrt(41)) <3.4:
assert Q(632,100)**2<41
assert 1+Q(2)/(1-Q(100,632))<Q(34,10)
high=Q(58,p**3)+Q(17*41*5*p**20*160,L)
assert high<Q(943,1000000)<Q(1,1000)
mixed4=Q(2*p**41,L*L)+Q(148*41,L)
assert mixed4<Q(41,1000000)**4
overlap=Q(2,p**12)
lower=4-8*Q(943,1000000)-2*(1+Q(84,100))*(1+overlap)-4*Q(41,1000000)
assert lower>Q(312,1000)

# F7 conservative numerical coefficient comparisons.
assert Q(234,100)+Q(1415,1000)*Q(4,400)/Q(99,100)<Q(2355,1000)
assert Q(112,100)/400+4*Q(1415,1000)/400<Q(17,1000)
assert Q(1671,1000)**2>Q(279,100)
assert Q(2356,1000)*Q(1671,1000)+Q(215,1000)+Q(2,10**6)*Q(215,1000)<Q(42,10)
assert Q(2223,1000)**2>Q(200002,100000)/Q(405,1000)

rows=[]
for n in range(34,42):
    N=p**n
    beta=Q(N,10**80)
    B=beta*beta
    m0=Q(5*N,4)
    c=Q(46,1000) if n==34 else Q(2000)/(B*m0)
    assert 0<c<=Q(46,1000) and beta<=Q(1,10**12)
    assert L>0 and L*L>N and L<5*p**(n-1)
    upper=c*(Q(2223,1000)+Q(168,10)*L*B)**2
    assert upper<Q(228,1000)
    pref=Q(34*10**8*N**4,c*B)
    power=c*B*(m0-1)
    if n==34:
        assert pref<10**281 and power>796*Q(2303,1000)
        final_exp=-515
    else:
        assert pref<10**337 and power>868*Q(2303,1000)
        final_exp=-531
    rows.append({"n":n,"c":dec(c),"upper_lie_average":dec(upper),
                 "certified_decimal_error_exponent":final_exp,
                 "c_beta2_m0_minus1":dec(power)})
print(json.dumps({"low_real_upper":dec(lowmax),"low_max_pair":arg,
    "high_abs_bound":dec(high),"mixed_fourth_power_bound":dec(mixed4),
    "MUB_projection_overlap_bound":dec(overlap),
    "uniform_lie_lower":dec(lower),"levels":rows},indent=2))


