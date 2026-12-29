"""Finite Fejer, geometric reflection, full folded-primitive and atomic spectral cost controls.
The Euler fixtures are synthetic finite prefixes, not an evaluation of the native plateau.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
import cmath
import itertools
import json
import math
from random import Random

def fejer_checks():
    ntest=0
    for n in range(1,281):
        a=[0]+[n-abs(k) for k in range(1-n,n)]+[0]
        assert a==a[::-1]
        assert 3*sum(v*v for v in a)==2*n**3+n
        diff=sum((y-x)**2 for x,y in zip(a,a[1:]))
        assert diff==2*n
        assert F(diff,2*n*n)==F(1,n)
        assert F(diff,2*sum(v*v for v in a))<=F(3,2*n*n)
        ntest+=1
    return ntest

def rat_unit(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def dp(a,b):return a[0]*b[0]+a[1]*b[1]
def rat_reflections(rng):
    tests=adverse=0
    for _ in range(2700):
        u=rat_unit(F(rng.randrange(-33,34),rng.randrange(1,17)))
        v=rat_unit(F(rng.randrange(-35,36),rng.randrange(1,23)))
        b=F(rng.randrange(1,20),rng.randrange(3,28));s=(b*v[0],b*v[1])
        q=dp(s,u);z=(s[0]-2*q*u[0],s[1]-2*q*u[1]);dz=(z[0]-s[0],z[1]-s[1])
        assert dp(z,z)==dp(s,s)==b*b and dp(u,u)==1
        assert dz[0]*u[1]==dz[1]*u[0] and dp(dz,u)==-2*q
        assert dp(dz,dz)<=4*b*b
        if q<0:assert dp(dz,u)>0
        if s[0]*u[1]!=s[1]*u[0] and q:
            # Naive antipodal reflection has, in general, a transverse component.
            assert (-2*s[0])*u[1]!=(-2*s[1])*u[0];adverse+=1
        tests+=1
    return tests,adverse

def cis_turn(x):return cmath.exp(2j*math.pi*x)
def changed_sum(groups,d,r):
    return sum(cnt*d*((new/d)**r-(old/d)**r) for cnt,old,new in groups)
def exact_spectrum_fixture(n,removed,new):
    a=[cis_turn(j/n) for j in removed];b=[cis_turn(x) for x in new]
    def delta(m):return sum(x**m for x in b)-sum(x**m for x in a)
    return a,b,delta

def euler_fixture(L,H,n,removed,new,stiff):
    """Cyclic scalar primitive groups have vanishing base power sums through H<L,n.
    Multiplicities are stored compressed, but every chosen member is actually changed at all repeats."""
    roots=[cis_turn(j/L) for j in range(L)]
    a,bs,delta=exact_spectrum_fixture(n,removed,new)
    table={};traces=[];costs=[];worst=0.;folds=0;bad=0;reserved=0;individual=0;full_clock_verified=0
    for m in range(1,H+1):
        atom=.032*(stiff**m)
        proper=sum(changed_sum(table[d],d,m//d) for d in range(1,m) if m%d==0)
        want=delta(m)-proper
        u=want/abs(want) if want else 1+0j
        j=max(range(L),key=lambda j:-((roots[j]*u.conjugate()).real));old=atom*roots[j]
        nr=old-2*(old*u.conjugate()).real*u;step=abs(nr-old)
        assert abs(abs(nr)-atom)<1e-14 and -(old*u.conjugate()).real>=atom*math.cos(math.pi/L)-1e-14
        take=math.floor(abs(want)/step)
        capacity=math.ceil(50/atom)+1000
        assert take+100<=capacity
        groups=[(take,old,nr)] if take else []
        r=want-take*(nr-old);assert abs(r)<2*atom+1e-13
        which=r/abs(r) if r else 1+0j
        theta=math.acos(min(1.,abs(r)/(400*atom)))
        for k in range(4):
            groups.append((100,atom*roots[(k*L)//4],atom*which*cmath.exp((1j if k%2==0 else -1j)*theta)))
        # Every initial ray has the same capacity including those supplying the reserve.
        used=Counter()
        for cnt,old0,new0 in groups:
            assert abs(abs(new0)-abs(old0))<1e-14
            used[old0]+=cnt
        assert max(used.values())<=capacity
        table[m]=groups;reserved+=400
        actual=sum(changed_sum(table[d],d,m//d) for d in range(1,m+1) if m%d==0)
        raw_base=0j
        # Independently sum the unaltered L roots of unity on every divisor.
        for d in range(1,m+1):
            if m%d:continue
            basez=.032*stiff**d
            mult=math.ceil(50/basez)+1000
            raw_base+=d*mult*(basez/d)**(m//d)*sum(z**(m//d) for z in roots)
            folds+=1
        assert abs(raw_base)<1e-9
        assert abs(actual+raw_base-delta(m))<2e-9
        full_clock_verified+=1
        first=changed_sum(groups,m,1)
        if abs(first-delta(m))>1e-12:bad+=1
        worst=max(worst,abs(actual-delta(m)),abs(first-want))
        E=sum(cnt*abs(z-y) for cnt,y,z in groups);S=sum(cnt*abs(y) for cnt,y,z in groups if z!=y)
        assert abs(want)-2e-12<=E<=abs(want)+808*atom+2e-12
        assert abs(want)/2-2e-12<=S<=abs(want)/(2*math.cos(math.pi/L))+404*atom+2e-12
        assert abs(proper)<=sum((m//d)*costs[d-1]*(.032*stiff**d/d)**(m//d-1)
                                  for d in range(1,m) if m%d==0)+1e-12
        traces.append(actual);costs.append(E);individual+=take+400
    # Finite determinant coefficients from the directly computed altered full power traces,
    # compared to the explicit low terms of (1-s^n)*product(new factors)/product(old factors).
    coeff=[1+0j]
    for k in range(1,H+1):coeff.append(-sum(traces[j-1]*coeff[k-j] for j in range(1,k+1))/k)
    val=[1+0j]+[0j]*H
    for x in bs:
        for i in range(H,0,-1):val[i]-=x*val[i-1]
    for x in a:
        for i in range(1,H+1):val[i]+=x*val[i-1]
    err=max(abs(x-y) for x,y in zip(coeff,val))
    assert err<2e-10
    return (folds,bad,reserved,individual,full_clock_verified,worst,err)

def atom_checks(rng):
    exactly=both=neq=1;mat=0;maxerr=0.
    for q in range(2,36):
        roots=[cis_turn(k/q) for k in range(q)]
        for trial in range(22):
            n=rng.randrange(2,19);u=[rng.randrange(q) for _ in range(n)];v=[rng.randrange(q) for _ in range(n)]
            if trial%3==0:v[-1]=(sum(u)-sum(v[:-1]))%q
            c=Counter(v);c.subtract(u);nu=[c[k] for k in range(q)]
            sq=sum(k*k for k in nu)
            ac=[sum(nu[i]*nu[(i+l)%q] for i in range(q)) for l in range(q)]
            assert sum(ac)==0 and ac[0]==sq
            ds=[sum(nu[j]*roots[(j*m)%q] for j in range(q)) for m in range(q)]
            pair=[sum(ac[j]*roots[(j*m)%q] for j in range(q)) for m in range(q)]
            assert all(abs(p-abs(d)**2)<6e-12 for p,d in zip(pair,ds))
            mean=sum(abs(d) for d in ds)/q
            err=abs(sum(abs(d)**2 for d in ds)/q-sq);maxerr=max(err,maxerr)
            assert err<6e-12 and mean+1e-12>=max(map(abs,nu))
            if sq:
                assert sq>=2;neq+=1
                if (sum(u)-sum(v))%q==0:assert sq>=4;both+=1
            if any(abs(x)>1 for x in nu):
                assert sq>sum(1 for x in nu if x);mat+=1
            exactly+=1
    assert (0+2)/2==1 and (0**2+2**2)/2==2
    return exactly-1,neq-1,both-1,mat,maxerr

def main():
    rng=Random(271828183);geo=rat_reflections(rng);atoms=atom_checks(rng)
    totals=[0]*5;worst=det=0.
    for L,stiff in itertools.product((64,128,256),(.58,.73)):
        for removed,new in [([0],[1/61]),([1,9],[3/41,7/41]),([0,2,6],[1/13,3/17,5/23])]:
            result=euler_fixture(L,33,41,removed,new,stiff)
            for i in range(5):totals[i]+=result[i]
            worst=max(worst,result[5]);det=max(det,result[6])
    print(json.dumps({"fejer_exact":fejer_checks(),"rational_full_reflections":geo[0],"antipodal_counterexamples":geo[1],
      "full_divisor_folds":totals[0],"omitted_repeat_counterexamples":totals[1],"reserve_phasors":totals[2],
      "individual_charged_actions_compressed":totals[3],"complete_euler_clocks":totals[4],
      "max_signed_clock_error":worst,"max_newton_error":det,"atomic_spectra":atoms[0],"unequal_spectra":atoms[1],
      "equal_determinant_distinct":atoms[2],"count_only_false":atoms[3],"max_atomic_parseval_error":atoms[4],
      "scope":"synthetic finite checks, not a physical Heisenberg estimate or proof of the asymptotic bounds"},sort_keys=True))
if __name__=="__main__":main()
