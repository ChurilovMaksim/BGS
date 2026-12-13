#!/usr/bin/env python3
"""Exact finite checks of the independent-entry circular moment comparison."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from itertools import product, permutations
from fractions import Fraction as F
from math import factorial
from functools import lru_cache


def exact_trace_form(U,R,tagged):
    n=len(U); terms=defaultdict(F)
    for indices in product(range(n),repeat=R):
        for seam in product(range(n),repeat=R):
            p=F(1); ex=[0]*(n*n*(1+tagged))
            for j in range(R):
                p*=U[indices[(j+1)%R]][seam[j]]
                ex[(n*n if tagged and j==R-1 else 0)+seam[j]*n+indices[j]]+=1
            terms[tuple(ex)]+=p
    return terms


@lru_cache(None)
def modes(power, weights):
    if not weights:
        return F(int(power==0))
    return sum((weights[0]**j/F(factorial(j)**2))*modes(power-j,weights[1:])
               for j in range(power+1))


def circle(power,weights):
    return factorial(power)**2*modes(power,weights)


def main():
    simple=0
    for R in range(1,7):
        U=[[F(3,5),F(-4,5)],[F(4,5),F(3,5)]]
        for tagged in [0,1]:
            terms=exact_trace_form(U,R,tagged)
            out=F(0); toy=F(0)
            W=tuple([F(1,16)]*8)
            for ex,p in terms.items():
                e=p*p
                g=F(1)
                for x in ex:
                    e*=F(factorial(x),2**x)
                    g*=circle(x,W)
                out+=e; toy+=p*p*g
                simple+=1
            formula=sum(F(factorial(j+R),factorial(j)*2**R)
                        for j in range(max(0,2-R),2))
            assert out==formula/(R if tagged else 1)
            assert 0<toy<=out
            assert toy>=out*F(8**R if not R else factorial(8)//factorial(8-R),8**R)
    norms=0
    for size in range(1,6):
        w=tuple(F(i+1, 200) for i in range(size))
        pmax=max(w)/sum(w)
        for R in range(7):
            x=circle(R,w); cap=factorial(R)*sum(w)**R
            low=F(1)
            for h in range(R):low*=max(F(0),1-h*pmax)
            assert low*cap<=x<=cap
            norms+=1
    print('Exact circular-entry versus Gaussian monomial comparisons:',simple)
    print('Exact weighted collision-probability lower comparisons:',norms)


if __name__=="__main__":
    main()
