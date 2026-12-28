#!/usr/bin/env python3
"""Finite high-carrier tail budget, adaptive scales and exact coset gauge fibres.
No finite computation of the native asymptotic gap is claimed."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import isqrt
import random
from sympy import integer_nthroot


def C(a,n):return ((3*a[0]+4*a[1])%n,(2*a[0]+3*a[1])%n)
def positions(b,n,start=(0,0)):
    a=[start]
    for t in b:
        x,y=C(a[-1],n);a.append((x,(y+t)%n))
    return a

def solve2(a,b,n):
    c=C(C(a,n),n);x=(b[0]-c[0])%n;y=(b[1]-c[1])%n
    u=pow(4,-1,n)*x%n;v=(y-3*u)%n
    assert positions((u,v),n,a)[-1]==b;return u,v

def block(n,length,a,b):
    for head in product(range(n),repeat=length-2):
        x=positions(head,n,a)[-1]
        yield head+solve2(x,b,n)


def tail_budget():
    checks=0
    for H in range(1,51):
        # Squares of radius j in Z² contain exactly 8j sites at sup radius j.
        for R in (2*H,3*H,4*H,8*H):
            v=sum(F(8*j,(1+j)**4) for j in range(H+1,R+1))
            assert v<=F(4,H*H);checks+=1
    print(f"Exact 2D reciprocal Fourier tail envelope checks: {checks}.")


def adaptive_rates():
    checks=0
    for n in range(4,51):
        S=41**n;N=S*S
        for ell in (1,isqrt(n),max(1,n//3),n):
            h=41**(n-ell);K=N//h
            M=min(integer_nthroot(N**3,5)[0],isqrt(S*K))
            assert M>=S and M*M<=S*K and M**5<=N**3
            assert F(M,K)**2<=F(S,K)
            assert F(h,M)<=F(h,S)
            assert F(M**3,N*N)<=F(1,integer_nthroot(N,5)[0])
            assert F(h**4,N*N)==F(1,41**(4*ell));checks+=1
    print(f"Exact slow-envelope adaptive cutoff and high-carrier rates: {checks} prime-power cases.")


def coset_bridge():
    rng=random.Random(137);cases=words=counts=0
    for n,h in ((9,3),(15,3),(21,3),(27,3),(45,5)):
        K=n//h
        # All six low residues prescribed; choose a truly closed low path
        # modulo h, including a nonzero reference endpoint modulo N.
        head=tuple(rng.randrange(h) for _ in range(4));lo=head+solve2(positions(head,h)[-1],(0,0),h)
        ref=positions(lo,n);assert ref[-1][0]%h==ref[-1][1]%h==0
        end=tuple((-x//h)%K for x in ref[-1]);data=Counter();total=0
        for u in block(K,6,(0,0),end):
            c=positions(u,K);b=tuple(x+h*y for x,y in zip(lo,u));a=positions(b,n);assert a[-1]==(0,0)
            assert all(a[t]==tuple((ref[t][j]+h*c[t][j])%n for j in range(2)) for t in range(7))
            data[(c[2],c[4])]+=1;total+=1
        assert total==K**4 and len(data)==K**4 and set(data.values())=={1};cases+=1;words+=total
        # 2D square cardinality at translated coset, including wraparound.
        for width in (0,1,2,min(5,n//2),n//2):
            for center in ((0,0),(n-1,n-1),(1,n//2)):
                for t in (2,4):
                    labels=[tuple((ref[t][j]+h*c[j])%n for j in range(2)) for c in product(range(K),repeat=2)]
                    def dist(a,b):return abs((a-b+n//2)%n-n//2)
                    hit=sum(all(dist(a[j],center[j])<=width for j in range(2)) for a in labels)
                    assert F(hit,K*K)<=min(F(1),F((2*width+1+h)**2,n*n));counts+=1
        # Arbitrary compatible midpoint anchor; two independent length-4 segments
        mid=(1%K,2%K);low8=lo[:4]+tuple(rng.randrange(h) for _ in range(2));low8+=solve2(positions(low8,h)[-1],(0,0),h)
        ref8=positions(low8,n);end8=tuple((-x//h)%K for x in ref8[-1]);cnt=Counter()
        for a,b in product(block(K,4,(0,0),mid),block(K,4,mid,end8)):
            u=a+b;c=positions(u,K);aa=positions(tuple(x+h*y for x,y in zip(low8,u)),n)
            assert aa[-1]==(0,0) and aa[4]==tuple((ref8[4][j]+h*mid[j])%n for j in range(2))
            cnt[(c[2],c[6])]+=1
        assert len(cnt)==K**4 and set(cnt.values())=={1};cases+=1;words+=K**4
    print(f"Exact all-date residue anchor lift and bridge uniformity: {cases} fibre tests, {words} words, {counts} translated modular square counts.")

if __name__=='__main__':
    tail_budget();adaptive_rates();coset_bridge()
