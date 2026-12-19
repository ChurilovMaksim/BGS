"""Finite exact balanced-cycle visit counts and echo overlap exponents."""
from collections import Counter
from itertools import product
from random import Random


def require(x):
    if not x:
        raise ArithmeticError("balanced visit comparison replay")


def main():
    p=41
    n=2
    N=p**n
    Q=N//p
    T=5*Q
    lengths=[T]*8+[Q]
    require(sum(lengths)==N)
    rng=Random(947)
    words=[]
    for length in lengths:
        w=[c for c in range(p) for _ in range(length//p)]
        rng.shuffle(w)
        require(Counter(w)=={c:length//p for c in range(p)})
        words.append(w)
    visits=0
    for k in (11,12,13,14):
        m=k*T
        require(4*m>5*N and 4*m<7*N)
        for w in words:
            d=len(w)
            require(m%d==0)
            for x in range(d):
                # Rotated count on a full cycle, followed by the exact repeats.
                cnt=sum(c==0 for c in w[x:]+w[:x])
                require(cnt*(m//d)==m//p)
                visits+=1
    exps=0
    for b,c in product(range(p),repeat=2):
        if b==c==0:
            continue
        for t in range(-9,10):
            if t==0:
                continue
            d=Counter()
            for j,coef in ((0,-c),(1,-b),(t,c),(t+1,b)):
                d[j]+=coef
            require(any(a%p for a in d.values()))
            exps+=1
    print(f"Native-dimension comparator: {visits} exact rare-clock starting sites")
    print(f"Fixed-lag coarse character exponents: {exps} nontrivial cases")
if __name__=="__main__":
    main()
