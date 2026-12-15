"""Finite exact replay for the base-grid and decreasing-chain Möbius proof."""
from functools import lru_cache
from itertools import product
from math import factorial
from replay_native_pinned_return_channels import require

def cover():
    cases=wrap=0
    for b in (2,3,4,5):
        q=b**3
        m=2*q+7
        def digit(s,j): return (s//b**j)%b
        def good(s): return any(digit(s,j)==0 for j in range(3))
        for a1,a2,a3 in product(range(q),repeat=3):
            starts=(a1,a2,a3)
            t=0
            for j,s in enumerate(starts):
                t+=(-digit(s+t,j)%b)*b**j
            require(0<=t<q and all(digit(s+t,j)==0 for j,s in enumerate(starts)),
                    ('difference cover',b,starts))
            for s in starts:
                last=s+q*((m-1-s)//q)
                shifted=(last+t)%m
                require(good(shifted) or good((shifted+m)%q),('seam',b,s,t))
                wrap+=1
            cases+=1
    return cases,wrap

def partitions(n):
    rows=[(0,)]
    for _ in range(1,n): rows=[x+(a,) for x in rows for a in range(max(x)+2)]
    return rows

@lru_cache(None)
def le(a,b):
    return all(a[i]!=a[j] or b[i]==b[j] for i in range(len(a)) for j in range(i))
@lru_cache(None)
def mu(a,b):
    if not le(a,b):return 0
    v=1
    for y in set(b):
        k=len({a[i] for i in range(len(a)) if b[i]==y})
        v*=(-1)**(k-1)*factorial(k-1)
    return v

def chains(P,h):
    rows=[(p,) for p in P]
    for _ in range(1,h): rows=[r+(p,) for r in rows for p in P if le(p,r[-1])]
    return rows

def chain_le(a,b):return all(le(x,y) for x,y in zip(a,b))

def candidate(a,b):
    if not chain_le(a,b) or not all(le(b[i+1],a[i]) for i in range(len(a)-1)):return 0
    p=1
    for x,y in zip(a,b):p*=mu(x,y)
    return p

def check_mobius(n,h):
    rows=chains(partitions(n),h)
    count=0
    for a in rows:
        possible=[(x,candidate(a,x)) for x in rows if chain_le(a,x)]
        nonzeros=[(z,v) for z,v in possible if v]
        for b,_ in possible:
            val=sum(v for z,v in nonzeros if chain_le(z,b))
            require(val==int(a==b),('chain inversion',n,h,a,b))
            count+=1
    return count

if __name__=='__main__':
    a,b=cover()
    print('exact threefold residue covers',a,'seam checks',b)
    count=sum(check_mobius(n,h) for n,h in ((2,4),(3,2),(3,3),(3,4),(4,1),(4,2),(4,3)))
    require(500000>30*12000,'entropy margin')
    print('exact decreasing-chain Moebius relations',count)
