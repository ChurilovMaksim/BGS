"""Exact finite audit of capped rearrangement stability and overflow identities."""

from fractions import Fraction as Q
from random import Random


def check(p, msg):
    if not p:
        raise ValueError(msg)


def smallest(values, size):
    j=int(size)
    indicator=[Q(int(i<j)) for i in range(len(values))]
    if j<len(values):
        indicator[j]=size-j
    return indicator, sum(a*b for a,b in zip(indicator,values))


def run():
    rng=Random(20261129)
    for case in range(240):
        m=rng.randint(2,60)
        cap=rng.randint(3,35)
        k=rng.randint(1,cap-1)
        c=[rng.randint(0,cap) for _ in range(m)]
        q=rng.randint(1,4)
        weight=[Q(j,m)**(2*q) for j in range(m)]
        f=[Q(min(v,k),k) for v in c]
        I, bound=smallest(weight,sum(f))
        pivot=weight[min(m-1,int(sum(f)))]
        overflow=[max(u-k,0) for u in c]
        W=sum(Q(u,k)*w for u,w in zip(c,weight))
        cost=sum(abs(a-b)*abs(w-pivot) for a,b,w in zip(f,I,weight))
        check(W-bound==cost+sum(Q(u,k)*w for u,w in zip(overflow,weight)),
              ("deficit equality",case))
        for K in (cap, max(k+1,(cap+k)//2)):
            o=[min(u,K-k) for u in overflow]
            g, F=smallest(weight,Q(sum(o),K-k))
            check(W>=bound+Q(K-k,k)*F,("overflow term",case,K))
        layers=sum(smallest(weight,sum(u>=j for u in c))[1] for j in range(1,cap+1))
        check(k*W>=layers,("layer majorization",case))
    print("240 exact finite refinements with cutoff/tail and fractional thresholds")


if __name__=="__main__":
    run()
