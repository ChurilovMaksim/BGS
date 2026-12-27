#!/usr/bin/env python3
"""Finite signed echo orientation/calibration, class variance and modular projector controls only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,permutations
from fractions import Fraction
from collections import Counter
import math,json,random

def poly(x,j):return x**j

def diff(f,d):return lambda x:f(x+d)-f(x)
def orientation():
    rng=random.Random(44);ct=0
    for j in range(1,8):
        for _ in range(90):
            ds=[Fraction(rng.randrange(1,20),rng.randrange(30,120)) for i in range(j)];eta=Fraction(rng.randrange(1,20),rng.randrange(30,120));prod_delta=math.prod(ds)
            for eps in (-1,1):
                f=lambda x,j=j:poly(x,j)
                for d in ds:f=diff(f,eps*d)
                assert f(Fraction(3,7))==math.factorial(j)*eps**j*prod_delta
                assert eps*eta*f(Fraction(3,7))==eps**(j+1)*math.factorial(j)*eta*prod_delta;ct+=1
    return ct

def calibration():
    ct=0;worst=0
    for N in (3**i for i in range(2,20)):
        for h in (3**j for j in range(1,int(round(math.log(N,3))))):
            assert N%h==0 and h<N;eta=Fraction(h,N);r=2
            while N*eta**r>1:r+=1
            # Adaptive last multiplier version covers also h→∞ below square root.
            k=r-1;vm=Fraction(1,N*eta**r);m=(vm.numerator+vm.denominator-1)//vm.denominator;delta=m*eta;kap=N*eta**r*m
            assert 1<=kap<=2 and delta<=eta+1/(N*eta**(r-1));assert k>=1;ct+=1;worst=max(worst,k)
            # When the previous order is bounded, use all first increments equal eta.
            if r>=3 and N*eta**(r-1)<=3:
                assert 1<N*eta**(r-1)<=3;ct+=1
    return ct,worst

def variance():
    rng=random.Random(444);ct=0
    for p in (3,5,7,11):
        for _ in range(80):
            fs=[[rng.randrange(-5,6) for i in range(p)] for s in range(2)];signs=[rng.randrange(2) for i in range(3)];b=[rng.randrange(-4,5) for i in range(3)];vals=[sum(b[i]*fs[signs[i]][u] for i,u in enumerate((x,y,(x+y)%p))) for x,y in product(range(p),repeat=2)];mean=Fraction(sum(vals),p*p);var=sum((v-mean)**2 for v in vals)/(p*p)
            vs=[sum((Fraction(a)-Fraction(sum(f),p))**2 for a in f)/p for f in fs];want=sum(b[i]*b[i]*vs[signs[i]] for i in range(3));assert var==want;ct+=1
    return ct

def rank_and_permutations():
    rng=random.Random(555);ct=perm=0
    for n,h in ((3,1),(5,1),(9,3),(15,3),(21,7),(27,3)):
        K=n//h
        for r in range(1,5):
            for _ in range(7):
                s=[rng.choice((-1,1)) for i in range(r)];target=rng.randrange(K);count=0
                for vals in product(range(n),repeat=r-1):
                    # exact last-coordinate modular linear fibre, independent of prime factors
                    rem=(target-sum(a*b for a,b in zip(s,vals))*1)%K
                    count+=sum((s[-1]*t)%K==rem for t in range(n))
                assert count==h*n**(r-1);ct+=1
                for pi in permutations(range(r)):
                    keep=all(s[i]==s[pi[i]] for i in range(r));observed=True
                    for j in range(r):
                        vals=[0]*r;vals[j]=1
                        if (sum(s[i]*vals[pi[i]] for i in range(r))-sum(s[i]*vals[i] for i in range(r)))%K:observed=False;break
                    assert observed==keep;perm+=1
    return ct,perm
if __name__=='__main__':
    a=orientation();b,c=calibration();d=variance();e,f=rank_and_permutations();print(json.dumps({'exact_signed_echo_orientation':a,'exact_unified_calibration_cases':b,'largest_calibration_order':c,'signed_pairwise_variance_cases':d,'modular_rank_cases':e,'sign_permutation_cases':f,'status':'PASS'},sort_keys=True));print('PASS: narrow signed finite algebra, not native semiclassical gap simulation.')
