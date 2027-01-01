"""Exact rational coarea sums for the absolute Bott boundary, including tied spectra and nonreversible kernels."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import Counter
import math
ct=Counter();rng=Random(410127517);here=Path(__file__).resolve().parent
def ck(k,t):
    if not t:raise RuntimeError(k)
    ct[k]+=1
def run():
    for name,val in [('multiscale_schmidt_min_entropy_addendum.md','28561035b4be44067eccf4fee2ffe9d3572ad48e46808b3df5b7afa483289436'),('native_multiscale_bott_schmidt_dimension.md','3441f6b97bdcc758db950074794a98b81776cc6065f40ebc3e551948762a03c7')]:
        ck('exact source binding',sha256((here/name).read_bytes()).hexdigest()==val)
    for n in range(3,14):
        weights=(1,3,7);W=[[F(0) for _ in range(n)] for _ in range(n)]
        for t,w in enumerate(weights):
            P=list(range(n));rng.shuffle(P)
            if t==0:P=list(range(1,n))+[0]
            for i,j in enumerate(P):W[i][j]+=F(w,sum(weights))
        for s in range(4):
            x=sorted([rng.randint(0,4) for j in range(n)],reverse=True)
            x[0]+=1;a=[F(i,sum(x)) for i in x]
            TV=sum(W[i][j]*abs(a[i]-a[j]) for i,j in product(range(n),repeat=2))
            b=[sum(W[i][j] for i in range(d) for j in range(d,n)) for d in range(1,n)]
            ck('exact one-sided nonreversible twice-crossing layercake',TV==2*sum((a[i]-a[i+1])*b[i] for i in range(n-1)))
            for D in range(2,n):
                for D0 in range(1,D+1):
                    beta=min(b[d-1]/min(F(1),F(d,D0)) for d in range(1,D+1));ck('positive prefix absolute boundary',beta>0)
                    lhs=sum((a[i]-a[i+1])*min(F(1),F(i+1,D0)) for i in range(D))
                    near=sum(a[:D0],F(0))/D0-a[D]
                    ck('exact full clipped-rank telescoping with ties',lhs==near)
                    ck('order-statistic bound simultaneous adaptive k',all(sum(a[:k])<=max(D0,k)*(F(1,D+1)+TV/(2*beta)) for k in range(1,D+1)))
                    ck('coarea lower before Cauchy',TV>=2*beta*near)
    print(*(k+': '+str(ct[k]) for k in sorted(ct)),sep='\n');print('PASS:',sum(ct.values()),'exact finite rational controls.')
if __name__=='__main__':run()
