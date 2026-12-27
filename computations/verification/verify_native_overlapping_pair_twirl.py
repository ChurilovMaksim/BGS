#!/usr/bin/env python3
"""Exact finite controls for the native overlapping-pair twirl inequality."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from random import Random


MODES=((3,-4),(-2,3),(1,-1))
def group(n,*generators):
    out={(0,0)}
    for a,b in generators:
        out={( (x+j*a)%n,(y+j*b)%n ) for x,y in out for j in range(n)}
    return frozenset(out)

def families(n):
    gs={(x,y) for x,y in product(range(n),repeat=2) if x or y}
    h={group(n,v) for v in gs}
    if n<=9:
        h.update(group(n,x,y) for x in gs for y in gs)
    elif n==15:
        h.update(group(n,(a,0),(0,b)) for a in (1,3,5) for b in (1,3,5))
    h.add(group(n,(1,0),(0,1)))
    return sorted(h,key=lambda s:(len(s),sorted(s)))

def characters(n):
    hs=families(n)
    nontriv={}
    for k in MODES:
        for h in hs:
            counts=Counter((k[0]*x+k[1]*y)%n for x,y in h)
            assert len(set(counts.values()))==1
            nontriv[k,h]=(len(counts)>1)
            assert (not nontriv[k,h])==(set(counts)=={0})
    for g,h in product(hs,repeat=2):
        assert any(nontriv[k,g] and nontriv[k,h] for k in MODES)
    for k,l in permutations(MODES,2):
        assert abs(k[0]*l[1]-k[1]*l[0])==1
    # In a suitable pair neither of the first two labels works; the
    # shared third fixed harmonic is necessary for this three-label argument.
    g=group(n,(MODES[0][1],-MODES[0][0])); h=group(n,(MODES[1][1],-MODES[1][0]))
    assert [k for k in MODES if nontriv[k,g] and nontriv[k,h]]==[MODES[2]]
    # f=one grid delta. Each nonzero Fourier coefficient has abs 1/n^2.
    # Direct integer audit of the averaged square for the difficult pair.
    diff_sum=0
    for (a,b),(c,d) in product(g,h):
        vals=Counter()
        for pt,s in [((0,0),1),((-a%n,-b%n),-1),((-c%n,-d%n),-1),
                     ((-(a+c)%n,-(b+d)%n),1)]: vals[pt]+=s
        diff_sum+=sum(t*t for t in vals.values())
    assert F(diff_sum,n*n*len(g)*len(h))>=F(4,n**4)
    return len(hs)**2

def signed_corners():
    rng=Random(918112); ss=(1,-1,1,-1); p=17
    def add(x,y): return ((x[0]+y[0])%p,(x[1]+y[1])%p)
    def f(x): return ((x[0]**2+3*x[0]*x[1]+x[1])%p,(x[1]**2-2*x[0]*x[1])%p)
    def value(xs,k): return sum(s*(k[0]*f(x)[0]+k[1]*f(x)[1]) for x,s in zip(xs,ss))%p
    count=0; nonzero=0
    for a,b,d in permutations(range(4),3):
        for _ in range(25):
            xs=[(rng.randrange(p),rng.randrange(p)) for _ in range(4)]
            y=(rng.randrange(p),rng.randrange(p)); z=(rng.randrange(p),rng.randrange(p))
            xy=[add(x,y) if i in (a,b) else x for i,x in enumerate(xs)]
            xz=[add(x,z) if i in (a,d) else x for i,x in enumerate(xs)]
            xyz=[add(x,z) if i in (a,d) else x for i,x in enumerate(xy)]
            for k in ((7,0),(0,1)):
                lhs=(value(xyz,k)+value(xs,k)-value(xy,k)-value(xz,k))%p
                t=tuple((f(xyz[a])[j]+f(xs[a])[j]-f(xy[a])[j]-f(xz[a])[j])%p for j in (0,1))
                assert lhs==(ss[a]*(k[0]*t[0]+k[1]*t[1]))%p
                nonzero+=bool(lhs); count+=1
    assert nonzero
    return count,nonzero

def rational_corners():
    def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    def conj(z): return (z[0],-z[1])
    def dist(z,w): return sum((a-b)**2 for a,b in zip(z,w))
    one=(F(1),F(0)); circle=[one,(-one[0],one[1]),(F(0),F(1)),(F(3,5),F(4,5)),(F(5,13),F(-12,13))]
    trials=0
    for a,b,c,d,z in product(circle,repeat=5):
        h=mul(mul(a,b),conj(mul(c,d)))
        assert dist(h,one)<=4*sum(dist(t,z) for t in (a,b,c,d))
        trials+=1
    return trials

def sector_counts(shape):
    chars=list(product(*map(range,shape)))
    def diff(a,b): return tuple((x-y)%n for x,y,n in zip(a,b,shape))
    cnt=Counter((diff(i,j),diff(i,l)) for i,j,k,l in product(chars,repeat=4))
    n=len(chars)
    assert len(cnt)==n*n and set(cnt.values())=={n*n}
    # Direct and crossed Haar tensors occupy mutually different pair sectors:
    # I pairing has fixed 12 sector, all 14 sectors have equal mass.
    zero=tuple(0 for _ in shape)
    src=Counter((diff(i,i),diff(i,k)) for i,k in product(chars,repeat=2))
    assert set(src)=={(zero,t) for t in chars} and set(src.values())=={n}
def projective_pinches():
    # M on pair 12 and a cyclic shift on pair 14 share leg 1.
    # Their vector actions fail to commute, but conjugated matrix units do.
    n=3; states=list(product(range(n),repeat=4)); noncomm=0; matrix_units=0
    def move(x,t): return ((x[0]+t)%n,x[1],x[2],(x[3]+t)%n)
    def phase(x): return (x[0]-x[1])%n
    for x,y in product(states,repeat=2):
        before=(phase(x)==phase(y))
        for t in range(n):
            xp=move(x,t); yp=move(y,t)
            assert before==(phase(xp)==phase(yp))
            assert (phase(xp)-phase(x)-phase(yp)+phase(y))%n==0
            noncomm+=int((phase(xp)-phase(x))%n!=0)
            matrix_units+=1
    assert noncomm>0 and matrix_units==3*81**2

def main():
    total=[characters(n) for n in (3,5,9,15,41)]
    print("All pairs of subgroups in test families, moduli 3,5,9,15,41:",total,"PASS")
    cases,nz=signed_corners(); rc=rational_corners()
    print("Signed four-corner tests:",cases,"nonzero:",nz,"; exact scalar corner inequalities:",rc,"PASS")
    projective_pinches()
    for shape in ((3,),(5,),(3,3),(3,2)): sector_counts(shape)
    print("Cyclic and noncyclic sector ranks, soft/crossed Haar boundary: PASS")
    print("Finite controls only: no numerical certification of the tiny native large-N gap.")

if __name__=="__main__": main()
