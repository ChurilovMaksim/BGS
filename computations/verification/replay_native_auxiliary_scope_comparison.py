#!/usr/bin/env python3
"""Exact finite arithmetic for two scope distinctions; no finite native simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor, isqrt, lcm
from pathlib import Path


I=(1,0,0,1)
T=(3,2,4,3)

def mm(A,B,M):
    A00,A01,A10,A11=A
    B00,B01,B10,B11=B
    return ((A00*B00+A01*B10)%M,(A00*B01+A01*B11)%M,
            (A10*B00+A11*B10)%M,(A10*B01+A11*B11)%M)

def modpow(n,M):
    a=T
    out=I
    while n:
        if n%2:
            out=mm(out,a,M)
        a=mm(a,a,M)
        n//=2
    return out

R4={0:4,-1:2,1:2,-6:-1,6:-1,-7:-2,7:-2,-8:-1,8:-1}
def wiener():
    val=0
    for k,c in product(range(-9,10),(-1,0,1)):
        if c:
            r=(-1)**(k%2)*R4.get(k,0)
            a,b=-3*r,-4*c*r
        else:
            a=2000*(abs(k)==7)+100*R4.get(k,0)-400*(k==0)
            b=-5*(R4.get(k-1,0)-R4.get(k+1,0))
        val+=abs(a)+abs(b)
    mass=Q(val,4000)
    assert mass==Q(593,500)<Q(6,5)
    return mass

def primes(B):
    return [p for p in range(3,B+1,2) if all(p%d for d in range(2,isqrt(p)+1))]

def prime_arithmetic():
    tests=phase_gaps=split=inert=0
    exemplars=[]
    for p in primes(997):
        mchar=pow(2,(p-1)//2,p)
        expected=1 if p%8 in (1,7) else -1
        assert mchar==expected%p
        assert (expected==1)==any(j*j%p==2 for j in range(p))
        m=p-expected
        assert modpow(m,p)==I
        # The ordinary Weyl lift signs also vanish, since T^m=I mod 2p.
        assert modpow(m,2*p)==I
        tests+=1
        split+=expected==1
        inert+=expected==-1
        if p>=31:
            error=Q(3,5*p)
            assert error < Q(2,5)
            assert Q(p,m)-error>Q(3,5)
            for k in range(m):
                d=Q(p*min(k,m-k),m)
                assert d+error < Q(2,5) or d-error>Q(3,5)
                phase_gaps+=1
        if p in (3,5,7,31,37,97,997):
            exemplars.append(dict(p=p,Legendre_2=expected,scalar_power=m))
    assert Q(3,5*31)<Q(2,5)
    assert Q(31,32)-Q(3,5*31)>Q(3,5)
    return dict(odd_primes_through_997=tests,split_primes=split,inert_primes=inert,
                checked_cyclic_grid_gap_bins=phase_gaps,exemplars=exemplars,
                absolute_Wiener_mass_bound=str(wiener()),
                individual_angular_error_in_turns="3/(10 p^2)",
                pair_error_in_unfolded_units="3/(5p)",
                tested_exclusion_window=["2/5","3/5"])

def w_exp(p,k,c,j):
    return (2*k*j+k*c)%(2*p)

def m_exp(p,j,l):
    return 2*((-pow(8,-1,p)*(3*j*j-2*j*l+3*l*l))%p)

def native_covariance_exponents():
    checks=0
    for p in (3,5,7,11,13):
        for k,c in product(range(-p//2+1,p//2+1),repeat=2):
            for h1,h2 in ((0,0),(1,-1),(-2,3)):
                kk,cc=k+p*h1,c+p*h2
                t1,t2=3*kk+2*cc,4*kk+3*cc
                for j,l in product(range(p),repeat=2):
                    a=(l-cc)%p
                    b=(j+t2)%p
                    assert (m_exp(p,j,a)+w_exp(p,kk,cc,a)
                            -w_exp(p,t1,t2,j)-m_exp(p,b,l))%(2*p)==0
                    checks+=1
    return checks

def recurrence(alpha,K):
    """Deterministic rational pigeonhole experiment; stop at the first repeated box."""
    n=len(alpha)
    denominators=[a.denominator for a in alpha]
    numerators=[a.numerator for a in alpha]
    period=lcm(*denominators)
    seen={}
    for j in range(min(K**n,period)+1):
        nums=[(j*a)%d for a,d in zip(numerators,denominators)]
        box=tuple(K*v//d for v,d in zip(nums,denominators))
        if box in seen:
            first,old=seen[box]
            ell=j-first
            assert 0<ell<=K**n
            delta=tuple(Q(v-u,d) for v,u,d in zip(nums,old,denominators))
            assert all(abs(d)<Q(1,K) for d in delta)
            assert all((ell*a-b).denominator==1 for a,b in zip(alpha,delta))
            return ell,delta,dict(N=n,K=K,pigeonhole_limit=K**n,first_index=first,
                                      second_index=j,recurrence_power=ell,
                                      exact_rational_period=period,
                                      centered_phase_displacements=[str(d) for d in delta])
        seen[box]=(j,nums)
    raise AssertionError("a rational orbit must repeat by the finite box or period bound")

def arcs_for_phase(a,N,A,B):
    lo,hi=a-B/N,a-A/N
    arcs=[]
    for j in range(floor(-hi)-1,ceil(1-lo)+2):
        u,v=max(Q(0),lo+j),min(Q(1),hi+j)
        if u<v:
            arcs.append((u,v))
    return arcs

def interval_law(alpha,A,B):
    assert A<=B
    N=len(alpha)
    arcs=[e for a in alpha for e in arcs_for_phase(a,N,A,B)]
    endpoints=sorted({Q(0),Q(1),*(x for e in arcs for x in e)})
    mass=expectation=Q(0)
    for u,v in zip(endpoints,endpoints[1:]):
        w=(u+v)/2
        k=sum(a<w<b for a,b in arcs)
        if k:
            mass+=v-u
        expectation+=(v-u)*k
    # Independently merge the same arcs; closed/open choices differ only at endpoints.
    joined=[]
    for u,v in sorted(arcs):
        if joined and u<=joined[-1][1]:
            joined[-1]=(joined[-1][0],max(joined[-1][1],v))
        else:
            joined.append((u,v))
    assert mass==sum(v-u for u,v in joined)
    assert expectation==sum(v-u for u,v in arcs)==B-A
    return mass,expectation,len(endpoints)-2

def recurrence_and_origin():
    src=(
        ((Q(1,11),Q(3,17)),8),
        ((Q(5,31),Q(13,37),Q(-17,41)),27),
        ((Q(3,23),Q(6,23),Q(-2,23),Q(1,23)),64),
        ((Q(1,7),Q(-2,7),Q(3,11),Q(4,11),Q(2,7)),125),
        ((Q(1,9),Q(3,17),Q(7,19),Q(0)),5),
    )
    recurrence_rows=[]
    cluster_cases=[]
    for alpha,K in src:
        power,delta,row=recurrence(alpha,K)
        recurrence_rows.append(row)
        cluster_cases.append((delta,Q(1,K),f"recurrence_{power}"))
    assert any(row["first_index"]>0 for row in recurrence_rows)
    delta=Q(1,27)
    cluster_cases.append(((-delta,Q(0),delta),delta,"exact_boundary_cluster"))
    windows=((Q(-1,2),Q(1,2)),(Q(0),Q(3,4)),(Q(2,5),Q(3,5)),
             (Q(-9,2),Q(-7,2)),(Q(11,30),Q(11,30)),(Q(-5),Q(9)))
    rows=[]
    for alpha,rho,tag in cluster_cases:
        N=len(alpha)
        assert all(abs(a)<=rho for a in alpha)
        for A,B in windows:
            hit,expectation,ends=interval_law(alpha,A,B)
            bound=min(Q(1),(B-A)/N+2*rho)
            assert hit<=bound
            if tag=="exact_boundary_cluster" and (A,B)==windows[0]:
                assert hit==bound
            rows.append(dict(case=tag,window=[str(A),str(B)],hit_probability=str(hit),
                             hit_bound=str(bound),mean_count=str(expectation),
                             irrelevant_endpoint_count=ends))
    return recurrence_rows,rows

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    recur,windows=recurrence_and_origin()
    res=dict(status="pass",scope="exact prime Weyl/grid arithmetic and rational toy scope checks; no kicked finite experiment",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             prime_scalar_and_gap_guards=prime_arithmetic(),
             exact_native_covariance_exponent_checks=native_covariance_exponents(),
             rational_Dirichlet_toys=recur,uniform_origin_interval_law=windows)
    out=json.dumps(res,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(out,encoding="utf-8")
    print(out,end="")

if __name__=="__main__":
    main()
