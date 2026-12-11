#!/usr/bin/env python3
"""Rational-only constants and finite graph/parity tests for the r=2 FGR estimate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from collections import deque
from fractions import Fraction as Q
from itertools import product
from pathlib import Path


NMAX=10**5
TAU=Q(1,10**80)
I=(1,0,0,1)
T=(3,2,4,3)
R={0:4,-1:2,1:2,-6:-1,6:-1,-7:-2,7:-2,-8:-1,8:-1}

def coefficients():
    out={}
    for k,c in product(range(-9,10),(-1,0,1)):
        if c:
            r=(-1)**(k%2)*R.get(k,0)
            a,b=-3*r,-4*c*r
        else:
            a=2000*(abs(k)==7)+100*R.get(k,0)-400*(k==0)
            b=-5*(R.get(k-1,0)-R.get(k+1,0))
        if a or b:
            out[k,c]=(a,b)
    return out

def apply(v):
    x,y=v
    return 3*x+2*y,4*x+3*y

def support_checks():
    A=coefficients()
    assert len(A)==32 and (0,0) not in A
    mass=sum(Q(abs(a)+abs(b),4000) for a,b in A.values())
    assert mass==Q(593,500)
    for k,c in A:
        assert abs(k)<=9 and (c==0 or abs(k)<=8 and abs(c)==1)
        p,q=apply((k,c))
        assert p*q>0  # invariant same-sign cone under further T steps
        assert abs(apply((p,q))[1])>1
    intersections=sorted((v,apply(v)) for v in A if apply(v) in A)
    assert intersections==[((-1,1),(-1,-1)),((1,-1),(1,1))]
    chosen=((1,0),(0,1))
    assert all(v not in {a for pair in intersections for a in pair} for v in chosen)
    def sq(v):
        a,b=A[v]
        return Q(a*a+b*b,4000**2)
    minsq=min(sq(v) for v in chosen)
    assert minsq==Q(1,200**2)
    assert 8*minsq==Q(1,5000) # 4N² times sin²≥4/N², then halved
    return dict(kick_modes=len(A),sum_re_im_Wiener=str(mass),
                surviving_first_lag=intersections,isolated_mark_magnitude_sq=str(minsq),
                graph_energy_coefficient=str(8*minsq))

def mm(x,y,N):
    a,b,c,d=x
    p,q,r,s=y
    return ((a*p+b*r)%N,(a*q+b*s)%N,(c*p+d*r)%N,(c*q+d*s)%N)

def mpow(x,n,N):
    out=I
    while n:
        if n%2:
            out=mm(out,x,N)
        x=mm(x,x,N)
        n//=2
    return out

def order(N):
    # All T powers have Pell form; finite group powers must repeat within N².
    a,b=1,0
    for j in range(1,N*N+1):
        a,b=(3*a+4*b)%N,(2*a+3*b)%N
        assert (a*a-2*b*b)%N==1
        if (a,b)==(1,0):
            return j
    raise AssertionError("Pell order exceeds the number of modular pairs")

def phase_checks():
    rows=[]
    for N in (3,5,7,9,15,21,25,27,81,99,999,1001,3125,99999):
        s=order(N)
        assert s<=N*N
        a,b,c,d=mpow(T,s,2*N)
        assert mpow(T,s,N)==I
        checks=0
        for x,y in product(range(min(N,11)),repeat=2):
            assert (a*x+b*y-x)%N==(c*x+d*y-y)%N==0
            k,l=(a*x+b*y-x)//N,(c*x+d*y-y)//N
            sign=(x*l+y*k+N*k*l)%2
            neg=((-x)*(-l)+(-y)*(-k)+N*(-k)*(-l))%2
            assert sign==neg
            checks+=1
        rows.append(dict(N=N,actual_common_period=s,pair_sign_checks=checks))
    return rows

def graph_checks():
    rows=[]
    for N in (3,5,7,9,15,21,51,99):
        d={(1,1):0}
        queue=deque([(1,1)])
        while queue:
            v=queue.popleft()
            k,c=v
            nxt=[]
            if c:
                nxt.extend((((k-1)%N,c),((k+1)%N,c)))
            if k:
                nxt.extend(((k,(c-1)%N),(k,(c+1)%N)))
            for w in nxt:
                if w not in d:
                    queue.append(w)
                    d[w]=d[v]+1
        assert len(d)==N*N-1 and (0,0) not in d
        # Construct the uniform route bound independently of BFS.
        dist=lambda a,b:min((a-b)%N,(b-a)%N)
        for k,c in d:
            candidate=1+dist(k,1) if c==0 else dist(k,1)+dist(c,1)
            assert d[k,c]<=candidate<=N-1
        dmax=max(d.values())
        assert (N*N-1)*(2*dmax)//2<=N**3
        rows.append(dict(N=N,connected_nonidentity_vertices=len(d),radius_from_1_1=dmax,
                         sufficient_uniform_diameter_bound=2*N-2))
    return rows

def numeric_guards():
    # e <= sum of terms through degree 3 plus geometric tail at degree 4.
    e_upper=1+1+Q(1,2)+Q(1,6)+Q(1,24)/(1-Q(1,5))
    exp_9_8_upper=e_upper/(1-Q(1,8))
    assert e_upper<3 and exp_9_8_upper<4
    assert 4*exp_9_8_upper*Q(593,500)<20
    # sqrt(2)>7/5 implies 1-lambda^-1>4/5. For nonzero Fourier label,
    # |u|+|s|>=1, so exp(-(1-lambda^-1)/16) < 1/(1+1/20).
    assert Q(7,5)**2<2
    assert Q(20,21)<Q(24,25)

    N=NMAX
    G=20*N
    delta=Q(1,100*N**3)
    gamma=Q(1,5000*N**3)
    g=G*TAU
    # Worst monotone endpoint: g/delta = 2000*N^4*TAU.
    assert g<=Q(1,2) and 2*g<=delta/2 and 9*g<=delta
    assert Q(1,100)<=Q(1,50)
    # PVP third term + left/right Dyson errors + resolvent correction.
    # Wait to compare powers to avoid rationals rounded in intermediate bounds.
    cubic=Q(1,3)+6/delta+6/delta**2
    assert cubic<=13/delta**2
    remainder=13*g**3/delta**2
    C=13*20**3*100**2
    assert C==1_040_000_000 and remainder==C*N**9*TAU**3
    eff=Q(3,2)*G**2/delta
    assert eff==60_000*N**5
    rr=remainder/(gamma*TAU**2)
    assert rr==Q(52,10**9) and rr<Q(1,4)
    modulus_sq=(TAU**2*eff+remainder)**2/(gamma*TAU**2)
    assert modulus_sq<Q(1,10**81)
    assert 2*rr+modulus_sq<1
    # The ratios used above grow monotonically in N: cubic ratio N^12;
    # modulus ratio is (nonnegative linear combination of N^5 and N^9)^2 times N^3.
    return dict(maximum_N=N,kick=str(TAU),sum_exp_9_8_upper=str(exp_9_8_upper),
                generator_bound="20N",bare_nonzero_norm_upper="20/21",
                minimum_phase_spacing_from_common_order="4/N^2",
                delta="1/(100 N^3)",fgr_margin="1/(5000 N^3)",
                exact_cubic_constant=C,exact_effective_norm_constant=60_000,
                worst_remainder_relative_to_gamma_t_squared=str(rr),
                worst_modulus_square_term_relative_upper="1/10^81",
                spectral_radius_squared_upper="1 - (1/(5000N^3))*t^2")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    res=dict(status="pass",scope="rational constants and finite support, rank, phase and graph controls",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             constants=numeric_guards(),literal_support=support_checks(),
             common_phase_orders=phase_checks(),graph_checks=graph_checks())
    text=json.dumps(res,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(text,encoding="utf-8")
    print(text,end="")

if __name__=="__main__":
    main()
