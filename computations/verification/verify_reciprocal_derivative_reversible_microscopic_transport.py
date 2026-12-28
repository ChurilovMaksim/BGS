"""Exact finite sharp adjacent transport kernels, not a proof of BGS."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from fractions import Fraction as F
    import itertools
    import random

    rng=random.Random(2073)
    count=0
    def check(b):
        nonlocal count
        n=len(b)
        a=[b[i-1]+b[i] for i in range(n)]
        p=[v*v for v in a]
        w=[b[i]*min(a[i],a[(i+1)%n]) for i in range(n)]
        S=sum(x*x for x in b)
        T=sum(b[i]*b[(i+1)%n] for i in range(n))
        M=sum(b[i]*min(b[i-1],b[(i+1)%n]) for i in range(n))
        assert sum(p)==2*(S+T) and sum(w)==S+M
        choice=[(i+1)%n if b[(i+1)%n]>=b[i-1] else (i-1)%n for i in range(n)]
        cnt=[int(choice[i]==(i+1)%n)+int(choice[(i+1)%n]==i) for i in range(n)]
        assert M==sum((2-cnt[i])*b[i]*b[(i+1)%n] for i in range(n))
        assert 2*T-3*M==sum((3*cnt[i]-4)*b[i]*b[(i+1)%n] for i in range(n))
        matching=[]
        for i in range(n):
            if cnt[i]==2:
                matching.extend([i,(i+1)%n])
        assert len(set(matching))==len(matching)
        assert 2*T-3*M<=S
        assert 6*sum(w)>=2*sum(p)
        assert all(w[i-1]+w[i]<=p[i] for i in range(n))
        assert all(w[i]<=p[i] and w[i]<=p[(i+1)%n] for i in range(n))
        count+=1

    for n in (3,5,7):
        for b in itertools.product((F(0),F(1),F(2),F(3)),repeat=n):
            if any(b):
                check(b)
    for n in (9,17,41,101):
        for _ in range(500):
            check([F(rng.randrange(1,100),rng.randrange(1,100)) for _ in range(n)])
    # Sharp limiting positive triple from two neighboring equal edges.
    b=[F(1),F(1),F(0),F(0),F(0)]
    a=[b[i-1]+b[i] for i in range(5)]
    p=[x*x for x in a]
    w=[b[i]*min(a[i],a[(i+1)%5]) for i in range(5)]
    assert 2*sum(w)/sum(p)==F(2,3)
    assert 2*(1-max(p)/sum(p))==F(2,3)
    print("PASS exact adjacent coupling, matching, sharp extremizer:",count)


if __name__ == "__main__":
    main()
