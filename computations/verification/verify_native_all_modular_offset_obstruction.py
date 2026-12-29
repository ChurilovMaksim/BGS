#!/usr/bin/env python3
"""Independent exact indicator/group tests and direct complex path sums; numerical cases not native limits."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise SystemExit("REFUSED: assertions disabled")
from collections import Counter,defaultdict
from itertools import product
from math import gcd,prod,pi
import random,json
import numpy as np
rng=random.Random(137141)
def divis(x):return [h for h in range(1,x+1) if x%h==0]
def mob(x):
    r=1;i=2
    while i*i<=x:
        if x%i==0:
            x//=i;r=-r
            if x%i==0:return 0
        i+=1
    return -r if x>1 else r
def shift(w,b):return w[b:]+w[:b]
def histogram(w,q):
    return tuple(tuple(sorted(Counter(w[j::q]).items())) for j in range(q))
def oneq(F,G):
    q=len(F);S=tuple(j for j in range(q) if F==shift(G,j));stab=tuple(j for j in range(q) if F==shift(F,j))
    singles=0
    for h in divis(q):
        exact=sum(mob(a//h)*int(F==shift(F,(q//a)%q)) for a in divis(q) if a%h==0)
        assert exact==int(len(stab)==h)
        for b in range(q//h):
            cost=tuple(range(b,q,q//h))
            val=exact*int(F==shift(G,b))
            assert val==int(S==cost)
            singles+=val
    assert (not S)==(1-singles)
    return bool(S),len(S)
def check():
    C=Counter()
    for m in (1,2,3,4,6,8,9,10,12,16,24,30,36):
        N=3
        vec=list(product(range(N),repeat=m)) if m<=3 else []
        if m<=3:pairs=product(vec,vec)
        else:
            prs=[]
            for _ in range(80):
                p=rng.choice(divis(m));small=tuple(rng.randrange(N) for _ in range(p));x=(small*(m//p))
                y=shift(x,rng.randrange(m)) if rng.choice((True,False)) else tuple(rng.randrange(N) for _ in range(m))
                prs.append((x,y))
            pairs=prs
        for x,y in pairs:
            occ=Counter(x)==Counter(y);outs=[]
            for q in divis(m):
                F=histogram(x,q);G=histogram(y,q);yes,ct=oneq(F,G);outs.append(yes)
                if ct>1:C['genuinely_ambiguous_offset_sets']+=1
                assert not yes or occ;C['complete_coset_and_Mobius_profiles']+=1
            assert any(outs)==occ
            C['joint_all_divisor_profiles']+=1
    # General row-unit-modulus twist on an explicit integer signed rational orthogonal kernel:
    # group each path pair simultaneously by *all* modular records AND exact high-count mask.
    m=6; U=((3,4),(-4,3));unit=(1j,-1j); W=list(product(range(2),repeat=m))
    def path(w):
        A=prod(U[w[(j+1)%m]][w[j]] for j in range(m));return A,A*prod(unit[i] for i in w)
    def tagged(w):
        hits=sum(w[(j+1)%m]==(w[j]+j)%2 for j in range(m))
        return 0 if hits<5 else hits
    aa={w:path(w) for w in W};ff={w:[histogram(w,q) for q in divis(m)] for w in W};bins=defaultdict(lambda:[0,0j])
    for u,v in product(W,repeat=2):
        ell=tuple(tuple(j for j in range(q) if a==shift(b,j)) for q,a,b in zip(divis(m),ff[u],ff[v]))
        r,s=tagged(u),tagged(v);T=bins[ell,r,s];a,b=aa[u];d,e=aa[v];T[0]+=a*d;T[1]+=b*e.conjugate()
        if any(ell):assert a*d==b*e.conjugate()
        C['native_shape_actual_signed_pair_rephase_checks']+=1
    for Q in ((0,),(1,),(2,3),(0,1,2,3)):
        for quiet in (True,False):
            total=sum(v[0]-v[1] for (ell,r,s),v in bins.items() if not quiet or r==s==0)
            rem=sum(v[0]-v[1] for (ell,r,s),v in bins.items() if (not quiet or r==s==0) and all(not ell[i] for i in Q))
            assert total==rem;C['actual_direct_unlocked_equalities']+=1
    # Independent one-path occupancy aggregation, then convolution, without using trace powers.
    for n,clocks in ((2,range(1,8)),(3,range(1,6)),(4,range(1,5))):
        G=list(product(range(n),repeat=2));d=n*n;roots=np.exp(2j*pi*np.arange(n)/n)
        for m in clocks:
            B=defaultdict(complex);num=0
            for w in product(G,repeat=m):
                z=(sum(t[0] for t in w)%n,sum(t[1] for t in w)%n)
                p=sum(w[(t+1)%m][0]*v-w[(t+1)%m][1]*u for t,(u,v) in enumerate(w))%n
                B[z]+=roots[p]/n**m;num+=1
            C['literal_flat_complex_words']+=num
            ht=m//2 if m%2==0 else m;g=gcd(ht,n)
            for x,y in G:
                val=sum(B[u,v]*B[(u-x)%n,(v-y)%n].conjugate() for u,v in G)
                want=(d if m%2==0 else 1)*g*g*int(x%g==0 and y%g==0)
                assert abs(val-want)<2e-8
                for a,b in G:
                    phase=roots[(a*y-b*x)%n];wg={(u,v):B[u,v]*roots[(a*v-b*u)%n] for u,v in G}
                    gu=sum(wg[u,v]*wg[(u-x)%n,(v-y)%n].conjugate() for u,v in G)
                    assert abs(gu-want*phase)<2e-8
                    C['nonzero_and_zero_center_signed_Fourier_residues']+=1
    # Noncommensurate time bands, including native square dimensions, directly sum the tent.
    for n in (3,5,9,17,31,41,79,127,253,509,1681):
        d=n*n
        ms=np.arange((5*d)//4-1,(7*d)//4+2)
        tw=16*np.maximum(0,1-4*abs(ms/d-1.5))**2
        h=np.sum(tw*np.where(ms%2==0,1,1/d));v=np.sum(tw*np.where(ms%2==0,(ms%(2*n)==0),(ms%n==0)/d))
        assert abs((h-v)-(4/3)*(d-n))<6
        C['full_canonical_even_odd_mesh_normalizations']+=1
    return dict(result='PASS',**C)
if __name__=="__main__":print(json.dumps(check(),indent=2))
