#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite exact/scaling checks only; not a proof of the analytic lift or orbit transfer."""
import json
from fractions import Fraction as Q
from itertools import product
import random
import sympy as sp

rng = random.Random(20261229)
z,t = sp.symbols('z t')
I=sp.I

def trans(p, a, b):
    # Gauge-conjugated displacement; absorb y into a. t records delta order.
    return sp.expand(a*z*p+I*b*sp.diff(p,z))

def apply_mark(w, a, b):
    out=[]
    for j in range(4):
        p=sp.S(0)
        for k in range(j+1):
            v=w[j-k]
            for _ in range(k):
                v=trans(v,a,b)
            p+=v/sp.factorial(k)
        out.append(sp.expand(p))
    c=out[2].coeff(z,0).coeff(t,0)
    # Actual scalar exp(-epsilon^2 c) through degree three.
    out[3]=sp.expand(out[3]-c*out[1]); out[2]=sp.expand(out[2]-c*out[0])
    return out,c

checks=0
for _ in range(12):
    # Actual marginal degrees/parities, including delta derivatives.
    w=[sp.S(1), z*(sp.Integer(rng.randint(-3,3))+I*t),
       2*t+3*t*t+z*z*(1+t)+I*z**4+z**6, sp.S(0)]
    for _ in range(4):
        a=sp.Rational(rng.randint(-5,5),3); b=sp.Rational(rng.randint(-5,5),2)
        old=w
        w,c=apply_mark(old,a,b)
        assert w[0]==1 and w[1].subs(z,0)==0 and w[3].subs(z,0)==0
        assert w[2].coeff(z,0).coeff(t,0)==0
        assert sp.expand(w[1]-old[1]-trans(old[0],a,b))==0
        expected=sp.expand(old[2]+trans(old[1],a,b)+trans(trans(old[0],a,b),a,b)/2)
        assert sp.expand(w[2]+c-expected)==0
        # Forgetting the untracked odd third coefficient does not affect lower jets.
        forgot=old[:3]+[sp.S(0)]
        w2,c2=apply_mark(forgot,a,b)
        assert w2[:3]==w[:3] and c2==c
        checks+=1

# Exact rational noncommuting block identities. Matrices mix both sectors.
P=sp.diag(1,1,0,0); Qp=sp.eye(4)-P
block_checks=0
for _ in range(8):
    T=sp.Matrix(4,4,lambda i,j:sp.Rational(rng.randint(-4,4),5))
    a=Qp*T*Qp
    def qpow(j): return Qp if j==0 else a**j
    for s in range(1,9):
        L=sp.zeros(4); Rm=sp.zeros(4); D=qpow(s)
        for j in range(s):
            L+=qpow(j)*Qp*T*P*(P*(T**(s-j-1))*P)
            Rm+=(P*(T**(s-j-1))*P)*P*T*Qp*qpow(j)
        for i in range(s-1):
            for j in range(s-1-i):
                D+=qpow(i)*Qp*T*P*(P*(T**(s-i-j-2))*P)*P*T*Qp*qpow(j)
        assert L==Qp*T**s*P and Rm==P*T**s*Qp and D==Qp*T**s*Qp
        block_checks+=3

# Every word in the complementary endpoint sector has either no outer visit
# or a unique first/last outer visit. This is purely binary index geometry.
word_checks=0
for s in range(1,12):
    for mid in product((0,1), repeat=s-1):
        dates=(0,)+mid+(0,)
        hits=[j for j,x in enumerate(dates) if x]
        if hits:
            j=hits[0]-1; i=s-hits[-1]-1; middle=hits[-1]-hits[0]
            assert i+j+middle+2==s and min(i,j,middle)>=0
        else:
            assert all(x==0 for x in dates)
        word_checks+=1

# Rational margin checks for the stated exponents, no asymptotic fit.
assert Q(22,100)*Q(583,100)/Q(223,100) < Q(58,100)  # lambda<5.83, sqrt(5)>2.23
assert Q(1,1000)*4 < Q(1,100)
assert 2-4*Q(1,100)-Q(1,100)>Q(1,2)
for t0 in range(1,51):
    s=3*t0+2
    for i in range(s-1):
        for j in range(s-1-i):
            assert i>=t0 or j>=t0 or s-i-j-2>=t0

result={'finite_mark_jet_checks':checks,'exact_noncommuting_block_checks':block_checks,
        'binary_word_partition_checks':word_checks,'scale_margin_checks':'PASS',
        'scope':'finite formal polynomial, block, and index arithmetic only'}
print(json.dumps(result,sort_keys=True,indent=2))
