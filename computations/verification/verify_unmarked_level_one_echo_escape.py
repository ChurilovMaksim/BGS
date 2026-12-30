#!/usr/bin/env python3
"""Finite gates for dimension counting, folded phase, edge kernel and known level-one sign."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random
import sys
import mpmath as mp
from verify_dimension_echo_mesoscopic import bare_actions

def verify_case(nums, den, Q, T, mutate=False):
    K=Q**len(nums)
    cells={}
    for j in range(T+1):
        key=tuple(Q*((j*a)%den)//den for a in nums)
        cells.setdefault(key,[]).append(j)
    C=sum(len(c)**2 for c in cells.values())
    pairs=Counter(j-i for cell in cells.values() for j in cell for i in cell if j>i)
    n=T+1
    assert C*K>=n*n
    assert 2*sum(pairs.values())+n==C
    assert all(1<=h<=T and 0<v<=n-h<=n for h,v in pairs.items())
    assert 2*n*len(pairs)>=C-n
    assert 2*K*len(pairs)>=n-K+int(mutate), "positive lag count / deliberate mutation"
    for h in pairs:
        assert all(Q*min((h*a)%den,(-h*a)%den)<den for a in nums)
    return bool(pairs),len(pairs)

def counting():
    n=ret=lag=0
    for de in range(2,12):
        for r in (1,2):
            for nums in product(range(de),repeat=r):
                for Q in (2,3):
                    a,b=verify_case(nums,de,Q,2*de+3);n+=1;ret+=a;lag+=b
    rng=Random(827)
    for _ in range(100):
        den=rng.choice([31,61,73,125,287]);r=rng.randint(1,5); nums=[rng.randrange(den) for i in range(r)]
        # dependent entries in most random cases
        if r>2 and rng.random()<.75:nums[-1]=(nums[0]+nums[1])%den
        a,b=verify_case(nums,den,rng.randint(2,8),rng.randint(20,300));n+=1;ret+=a;lag+=b
    return n,ret,lag

def raw_action_phase():
    # Exact folding epsilon = (-1)^(n_q n_p) into the winding half-action
    # requires odd quantization; an even-N wrong-winding witness is mandatory.
    cases=bad=0; raw_count=0
    for m in range(1,5):
        d,actions=bare_actions(m); modulus=2*d
        for t,sign in actions:
            t_fold=(t+int(sign==-1)*d)%modulus
            for N in (1,3,7,9,13,17,41):
                assert N*t_fold%modulus==(N*t+int(sign==-1)*d)%modulus
                cases+=1
            if sign==-1:
                assert 2*t_fold%modulus != (2*t+d)%modulus
                bad+=1
        # The original geometric actions need not be independent;
        # use every physical bare orbit in the recurrence boxes.
        atoms=[(8*(t+int(sign==-1)*d))%modulus for t,sign in actions]
        if m<=3:
            yes,lags=verify_case(atoms,modulus,2,modulus+5);assert yes
            raw_count+=lags
    assert bad>0
    return cases,bad,raw_count

def exact_edge():
    edge=moment=0
    for M in range(2,251):
        for k in range(1,M):
            assert M*max(F(0),F(1)-abs(F(2*(2*M-k),M)-3))==2*min(k,M-k)
            edge+=1
    for q in (F(1,4),F(2,5),F(25,36),F(-1,3),F(-16,17)):
        for n in range(1,180):
            sm=sum(k*k*q**k for k in range(1,n+1))
            rhs=q*(1+q)-q**(n+1)*((n+1)**2+(1-2*n*(n+1))*q+n*n*q*q)
            assert (1-q)**3*sm==rhs
            moment+=1
    return edge,moment

def level_one_derivative():
    # Cross-check the prior source's rational outward-rounded interval by independent high precision.
    mp.mp.dps=95; h=mp.pi/mp.sqrt(2)
    R=lambda z: mp.sin(z)-z*mp.cos(z)
    a=mp.mpf('.1')*R(h)-mp.mpf('.05')*R(36*h)+mp.mpf('.9')*R(49*h)-mp.mpf('.05')*R(64*h)
    r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
    for k,w in r.items():
        a-=mp.mpf('.006')*mp.mpf(w.numerator)/w.denominator*R(h*(k*k-mp.mpf('.5')))
    assert mp.mpf('39.83472672416914698852')<a<mp.mpf('39.83472672416914698865')
    return mp.nstr(a,50)

def profile():
    mp.mp.dps=50
    tests=0;samples=0
    for R,M in [(mp.mpf('1.5'),31),(mp.mpf('2'),23),(mp.mpf('3'),18)]:
        K=4*M+5
        a=[2*min(k,M-k)*R**(-k) for k in range(1,M)]
        analytic=2*sum(c*c for c in a)
        # Exact grid Parseval on a grid exceeding the total degree of the squared profile.
        Z=[];P=[]
        for j in range(K):
            z=mp.exp(2j*mp.pi*j/K); H=sum(c*z**k for k,c in enumerate(a,1)); dH=2j*mp.pi*sum(k*c*z**k for k,c in enumerate(a,1))
            assert abs(H)>mp.mpf('.01')
            Z.append(2*mp.re(z**(-2*M)*H))
            P.append(H)
            # derivative of argument and full winding speed, only at these sample points
            assert mp.im(dH/H)<4*mp.pi*M
            samples+=1
        assert abs(sum(Z)/K)<mp.mpf('1e-42')
        assert abs(sum(z*z for z in Z)/K-analytic)<mp.mpf('1e-40')
        wind=sum(mp.arg(P[(j+1)%K]/P[j]) for j in range(K))/(2*mp.pi)
        assert abs(wind-1)<mp.mpf('1e-42')
        q=R**-2;limit=8*q*(1+q)/(1-q)**3
        assert 0<analytic<=limit and analytic/limit>mp.mpf('.99')
        tests+=1
    return tests,samples

if __name__=='__main__':
    if '--negative-control' in sys.argv:
        # balanced occupancy example saturates Cauchy; false extra lag lower bound must fail.
        verify_case([1],2,2,1,mutate=True)
        sys.exit(0) # mutation surviving would be a fail-open guard
    n,a,b=counting();p,w,r=raw_action_phase();e,k=exact_edge();d=level_one_derivative();f,s=profile()
    print(f'PASS: {n} simultaneous counting cases, {a} nonempty with {b} total certified distinct positive differences; {p} exact bare-action odd folding identities, {w} even/wrong-parity witnesses; {r} positive return lags in actual bare action lists; {e} exact tent coefficients, {k} finite second-moment polynomial identities; {f} rational unit-circle profile cases, {s} Fourier variance and winding grid samples; prior level-one sign cross-check {d}. No numerical asymptotic inference.')
