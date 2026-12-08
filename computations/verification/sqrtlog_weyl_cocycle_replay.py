#!/usr/bin/env python3
"""Exact deck dichotomy and Pell-volume replay for matched Weyl cocycles."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from functools import lru_cache
from random import Random


def mul(a,b):
    return a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


@lru_cache(maxsize=None)
def power(e):
    assert e>=0
    z=(1,0)
    for _ in range(e):
        z=mul(z,(1,1))
    return z


def nonnegative(x):
    a,b=x
    if a>=0 and b>=0:
        return True
    if a<0 and b<=0:
        return False
    return a*a>=2*b*b if b<0 else 2*b*b>=a*a


def center(x,n):
    return (x+n//2)%n-n//2


def lin(M,w):
    a,b,c,d=M
    return a*w[0]+b*w[1],c*w[0]+d*w[1]


def verify(M,n,v,h,in_horizon):
    win=[v]
    for _ in range(1,h):
        win.append(tuple(center(x,n) for x in lin(M,win[-1])))
    ds=[max(map(abs,w)) for w in win]
    assert all(ds)
    assert all(a<=7*b and b<=7*a for a,b in zip(ds,ds[1:]))
    large=any(14*d>=n for d in ds)
    if in_horizon and large:
        assert n>=17 and 7**(4*h)<=n
        assert all(d*d>=n for d in ds)
    if not large:
        assert all(lin(M,a)==b for a,b in zip(win,win[1:]))
        if abs(M[1])==4:
            assert all(x*x-2*y*y==v[0]*v[0]-2*v[1]*v[1]!=0 for x,y in win)
        else:
            assert all(2*x*x-y*y==2*v[0]*v[0]-v[1]*v[1]!=0 for x,y in win)
    if in_horizon or not large:
        p=1
        for d in ds:
            p*=1+d
        u,w=power(max(0,2*(h*h//4)-h))
        assert nonnegative((p-u,-w))
    return large


def opposite_dictionary_replay():
    """Reflection comparisons of oriented substrings, with exact weighted law."""
    masses = (2,3,5)
    total = sum(masses)
    maxmass = max(masses)
    squared = sum(w*w for w in masses)
    baserng = Random(55607)
    checked = fixed_checked = doubled_checked = 0
    for H in range(3,21):
        for L in range(1,min(11,H)+1):
            for a in range(H-L+1):
                for b in range(H-L+1):
                    pairs = [(a+j,b+L-1-j) for j in range(L)]
                    assert all(x+y == a+b+L-1 for x,y in pairs)
                    if L<=5:
                        masks = range(1<<L)
                    else:
                        masks = ((1<<L)-1, sum(1<<t for t in range(0,L,2)),
                                 *(baserng.randrange(1<<L) for _ in range(5)))
                    for mask in masks:
                        selected = [q for j,q in enumerate(pairs) if mask>>j&1]
                        fixed = sum(x==y for x,y in selected)
                        edges = {tuple(sorted((x,y))) for x,y in selected if x!=y}
                        assert fixed<=1
                        assert len({v for e in edges for v in e})==2*len(edges)
                        assert all(sum(set(q)==set(e) for q in selected)<=2 for e in edges)
                        lower=len(selected)//2
                        assert len(edges)>=lower
                        # Exact probability of these equalities is
                        # (sum masses^2 / (sum masses)^2) to this edge count.
                        assert (squared**len(edges))*(total**lower) <= (
                            (total**(2*len(edges)))*(maxmass**lower)
                        )
                        checked+=1
                        fixed_checked+=bool(fixed)
                        doubled_checked+=len(edges)<len(selected)-fixed
    assert fixed_checked and doubled_checked
    return checked,fixed_checked,doubled_checked


def main():
    matrices=((3,4,2,3),(3,-4,-2,3),(3,2,4,3),(3,-2,-4,3))
    rng=Random(80493)
    exhaustive=shallow=shallow_large=shallow_small=0
    for M in matrices:
        # Exact classification and no-wrap Pell minima on all states.
        for n in (3,5,7,9,13,21,35,51,71):
            for x in range(-n//2+1,n//2+1):
                for y in range(-n//2+1,n//2+1):
                    if x==y==0:
                        continue
                    for h in (1,2,3,5):
                        verify(M,n,(x,y),h,False)
                        exhaustive+=1
        # The logarithmic horizon tested without real-valued logarithms.
        for h in range(1,21):
            for offset in (2,18,1192):
                n=7**(4*h)+offset
                assert n%2==1
                choices=[(1,0),(0,1),(1,-1),(n//2,0),(n//2,n//2)]
                for _ in range(100):
                    choices.append((rng.randrange(-n//2+1,n//2+1),
                                    rng.randrange(-n//2+1,n//2+1)))
                for v in choices:
                    if v!=(0,0):
                        yes=verify(M,n,v,h,True)
                        shallow+=1
                        shallow_large+=yes
                        shallow_small+=not yes
    assert shallow_large and shallow_small
    # Minimize on the half-integer grid, which contains a median.
    for h in range(1,90):
        assert min(sum(abs(2*j-t) for j in range(h))
                   for t in range(-1,2*h+1))==2*(h*h//4)
    refl, fixed, repeated = opposite_dictionary_replay()
    print(f"PASS: {exhaustive} exhaustive deck trajectories, "
          f"{shallow} logarithmic-horizon trajectories "
          f"({shallow_large} large deck, {shallow_small} nowrap), 89 Pell medians, "
          f"{refl} opposite-orientation comparison masks "
          f"({fixed} with fixed slot, {repeated} with doubled edges).")


if __name__=="__main__":
    main()
