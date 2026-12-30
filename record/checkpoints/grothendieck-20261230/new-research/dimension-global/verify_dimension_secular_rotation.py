#!/usr/bin/env python3
"""Finite exact and numerical interfaces of dimension secular rotation theorem.
No sampling of the literal very-large dimensions or true irrational actions.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, gcd, pi, log, exp
from cmath import exp as cexp
from random import Random
import json
import sys


def box_and_rotation():
    rng = Random(827)
    cells = chars = joins = 0
    for n in range(2, 33):
        for _ in range(12):
            v = tuple(rng.randrange(n) for _ in range(rng.randrange(1, 5)))
            T = rng.randrange(2, 4*n+3)
            Q = rng.randrange(2, 7)
            population = defaultdict(list)
            for i in range(T+1):
                population[tuple(Q*(i*a % n)//n for a in v)].append(i)
            C = sum(len(c)**2 for c in population.values())
            diff = Counter(j-i for c in population.values() for i in c for j in c if j > i)
            K = Q**len(v)
            assert (T+1)**2 <= K*C
            assert C == T+1+2*sum(diff.values())
            assert 2*K*len(diff) >= T+1-K
            for h in diff:
                assert all(Q*min(h*a % n, -h*a % n) < n for a in v)
            cells += 1
            # Exact period of finite subgroup and full-period character cancellation.
            period = n//gcd(n,*v)
            points = {tuple(i*a % n for a in v) for i in range(period)}
            assert len(points) == period
            for __ in range(10):
                c = tuple(rng.randint(-9,9) for a in v)
                j = sum(a*b for a,b in zip(v,c)) % n
                order = n//gcd(n,j)
                start = rng.randint(-99,99)
                freq = Counter(sum(a*b for a,b in zip(c,((start+i)*a % n for a in v))) % n for i in range(period))
                assert j == 0 and freq == Counter({0:period}) or (j != 0 and len(freq) == order and set(freq.values()) == {period//order})
                # independent numerical moving-block geometric identity
                z = cexp(2j*pi*j/n)
                total = sum(cexp(2j*pi*j*(start+i)/n) for i in range(T))
                if j == 0:
                    assert abs(total-T) < 1e-8
                else:
                    exact = z**start*(1-z**T)/(1-z)
                    assert abs(total-exact) < 1e-8
                    assert abs(total) <= 2/abs(1-z)+1e-8
                chars += 1
            # Finite-coordinate joins from arbitrary modular rotations. Each
            # coordinate has Q*T cuts, hence at most (Q*T)^len(v) joint atoms.
            coordinate_joins = [len({tuple(Q*((a+i*b)%n)//n for i in range(T)) for a in range(n)}) for b in v]
            assert all(c <= Q*T for c in coordinate_joins)
            if n**len(v)<=300:
                cut={tuple(Q*((a+i*b)%n)//n for i in range(T) for a,b in zip(x,v)) for x in product(range(n),repeat=len(v))}
                assert len(cut)==prod(coordinate_joins)
            assert prod(coordinate_joins) <= (Q*T)**len(v)
            joins += 1
    return cells,chars,joins


def partitions(n, cap=None):
    if n==0:
        yield ()
    else:
        for k in range(min(n,n if cap is None else cap),1-1,-1):
            for rest in partitions(n-k,k):
                yield (k,)+rest


def schur_ones(mu,k):
    # Weyl dimension formula padded by zeros, exact integer.
    if len(mu)>k: return 0
    la=mu+(0,)*(k-len(mu)); ans=F(1)
    for i in range(k):
        for j in range(i+1,k):
            ans *= F(la[i]-la[j]+j-i,j-i)
    assert ans.denominator==1
    return ans.numerator


def transpose(mu):
    return tuple(sum(i>=j for i in mu) for j in range(1,mu[0]+1)) if mu else ()


def sgn(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def det(M):
    return sum(sgn(p)*prod(M[i][p[i]] for i in range(len(M))) for p in permutations(range(len(M))))


def prod(it):
    out=1
    for v in it: out *= v
    return out


def compositions(m,n):
    if n==1:
        yield (m,)
    else:
        for i in range(m+1):
            for rest in compositions(m-i,n-1):
                yield (i,)+rest


def schur_moments():
    cases = homogeneous = 0
    for n in range(1,5):
        for k in range(1,4):
            # Independently integrate against squared Vandermonde by Toeplitz determinant.
            pp = tuple(permutations(range(n)))
            coefficients={}
            for h in range(-n+1,n):
                coefficients[h] = lambda r,h=h: sum(F((-1)**(a+b)*comb(k,a)*comb(k,b))*r**(a+b) for a in range(k+1) for b in range(k+1) if a-b==h)
            for r in (F(1,5),F(2,5),F(3,4),F(9,10)):
                actual=det([[coefficients[i-j](r) for j in range(n)] for i in range(n)])
                expected=sum(r**(2*m)*schur_ones(transpose(mu),k)**2 for m in range(n*k+1) for mu in partitions(m) if len(mu)<=n and (not mu or mu[0]<=k))
                assert actual==expected and actual <= (1-r*r)**(-k*k)
                cases+=1
            # For inverse expand each homogeneous shell, multiply by genuine
            # Vandermonde and use exact constant term Parseval (no Schur polynomial used).
            for m in range(11):
                coeff=defaultdict(int)
                for a in compositions(m,n):
                    c=prod(comb(k+x-1,x) for x in a)
                    for p in pp:
                        coeff[tuple(x+y for x,y in zip(a,p))] += sgn(p)*c
                actual=F(sum(c*c for c in coeff.values()),factorial(n))
                expected=sum(schur_ones(mu,k)**2 for mu in partitions(m) if len(mu)<=n)
                total=comb(k*k+m-1,m)
                assert actual==expected<=total
                homogeneous+=1
    return cases,homogeneous


def finite_sign_and_radius():
    rng=Random(625)
    cases=0
    for n in range(2,25):
        for _ in range(80):
            u=[F(rng.randint(-100,100),rng.randint(1,19)) for i in range(n)]
            mean=sum(u)/n
            u=[v-mean for v in u]
            plus=sum(max(v,0) for v in u); minus=sum(max(-v,0) for v in u)
            assert plus==minus==sum(abs(v) for v in u)/2
            w=[F(rng.randint(-19,19),19) for i in range(n)]
            assert abs(sum(a*b for a,b in zip(u,w)))<=2*plus
            cases+=1
    for t in (F(1,10**80),F(1,39),F(1,100),F(1,4000000)):
        r=(1-19*t); R=(1+38*t)
        assert 0<r<1 and r*R-1==t*(19-722*t)>0
    return cases+4


def analytic_coefficients():
    rng=Random(113); cases=moments=0; maxerr=0.
    T=2048; roots=[cexp(2j*pi*j/T) for j in range(T)]
    for n in (1,2,3,7,9,13):
        for _ in range(3):
            z=[cexp(2j*pi*rng.randrange(101)/101) for i in range(n)]
            for r in (.2,.6,.85,.93):
                u=[sum(log(abs(1-r*zj*x)) for zj in z) for x in roots]
                mean=sum(u)/T
                assert abs(mean)<1e-12
                plus=sum(max(x,0) for x in u)/T
                minus=sum(max(-x,0) for x in u)/T
                assert abs(plus-minus)<1e-12
                for m in range(1,11):
                    Fourier=sum(y*roots[-m*i%T] for i,y in enumerate(u))/T
                    exact=-(r**m)*sum(zj**m for zj in z)/(2*m)
                    maxerr=max(maxerr,abs(Fourier-exact))
                    assert abs(Fourier-exact)<1e-11
                    assert abs(Fourier)<=plus+minus+1e-12
                    cases+=1
                for q in (.2,1.,2.,3.):
                    for sg in (-1,1):
                        value=sum(exp(sg*q*x) for x in u)/T
                        rhs=exp(q*(plus if sg>0 else minus))-1
                        assert value+1e-12>=rhs
                        moments+=1
    return cases,moments,maxerr


def dual_coefficients():
    # Newton recurrence from signed exponential coefficients, exact rational
    # q_m=L^m+B^m, with F_*=(1-Lz)(1-Bz), |B|<1<L<5/4.
    checked=0
    for L in (F(101,100),F(11,10),F(6,5)):
        for B in (F(-1,2),F(0),F(1,3),F(1,2)):
            h=[F(1)];d=[F(1)]; p=[F(0)]+[L**m+B**m for m in range(1,81)]
            c=1/(1-B/L)
            for m in range(1,81):
                h.append(sum(p[k]*h[m-k] for k in range(1,m+1))/m)
                d.append(-sum(p[k]*d[m-k] for k in range(1,m+1))/m)
                assert h[m] == sum(L**(m-k)*B**k for k in range(m+1)) == c*L**m - c*B**(m+1)/L
                assert d[m] == (-(L+B) if m==1 else L*B if m==2 else 0)
                assert sum(h[k]*d[m-k] for k in range(m+1))==0
                checked+=1
    # Retain exact low-degree equality for truly finite unitary spectra with
    # eigenvalues ±1; their higher power data need not be controlled in advance.
    for nplus in range(0,11):
        for nminus in range(0,11):
            if nplus+nminus==0: continue
            H=20;h=[F(1)];d=[F(1)];p=[0]+[nplus+(-1)**m*nminus for m in range(1,H+1)]
            for m in range(1,H+1):
                h.append(sum(p[k]*h[m-k] for k in range(1,m+1))/m)
                d.append(-sum(p[k]*d[m-k] for k in range(1,m+1))/m)
                direct=sum((-1)**k*comb(nplus,k)*comb(nminus,m-k) for k in range(m+1) if k<=nplus and m-k<=nminus)
                def multiset(n,j): return comb(n+j-1,j) if n else int(j==0)
                inv=sum((-1)**(m-k)*multiset(nplus,k)*multiset(nminus,m-k) for k in range(m+1))
                assert d[m]==direct and h[m]==inv
                assert sum(h[k]*d[m-k] for k in range(m+1))==0
                checked+=1
    return checked


def main():
    if '--negative' in sys.argv:
        # Fail closed: deliberately false sign-cancellation relation.
        assert sum(max(v,0) for v in (1,2,-1)) == sum(max(-v,0) for v in (1,2,-1)), "deliberate nonzero-mean corruption"
    c,b,j=box_and_rotation()
    m,h=schur_moments()
    s=finite_sign_and_radius()
    a,p,e=analytic_coefficients()
    dual=dual_coefficients()
    print(json.dumps({"box_count_cases":c,"character_geometric_cases":b,"finite_join_cases":j,"exact_positive_schur_moments":m,"exact_inverse_homogeneous_shells":h,"exact_sign_radius_checks":s,"radial_coefficient_checks":a,"numeric_two_sided_moments":p,"max_coefficient_error":e,"exact_dual_coefficients":dual,"status":"PASS"},sort_keys=True))

if __name__=='__main__': main()
