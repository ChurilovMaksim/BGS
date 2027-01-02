"""Finite exact interval counts and inverse-gap moment controls."""
import sys
if sys.flags.optimize: raise RuntimeError("Run without -O or -OO; assertions required.")
from fractions import Fraction as F
import random,json
rng=random.Random(20270102)
tail=moment=layers=0
for n in (3,5,7,11,17,31):
 for rep in range(32):
    # integer positive gaps on a length-N unfolded circle
    g0=[rng.randrange(1,13) for _ in range(n)]
    G=[F(n*g,sum(g0)) for g in g0]
    x=[F(0)]
    for g in G[:-1]:x.append(x[-1]+g)
    assert sum(G)==n
    for L0 in (F(1,3),F(1),F(7,3),F(5)):
        if L0>=n:continue
        cuts=sorted(set([F(0),F(n)]+x+[(a-L0)%n for a in x]))
        for s in (F(1,12),F(1,3),F(1),F(4)):
            gapfraction=F(sum(g<=s for g in G),n)
            K=2*(1+L0/s)
            out=F(0);countsum=F(0);c2=F(0);c3=F(0);marked=F(0)
            for a,b in zip(cuts[:-1],cuts[1:]):
                u=(a+b)/2
                ix=[j for j,y in enumerate(x) if (y-u)%n<L0]
                m=len(ix); w=(b-a)/n
                countsum+=w*m; c2+=w*m*m;c3+=w*m*m*m
                nr=sum(G[j]<=s for j in ix);marked+=w*nr
                if m>=K:
                    assert m<=2*nr
                    out+=w*m;tail+=1
                inside=[j for j in ix if (x[(j+1)%n]-u)%n<L0 and (x[(j+1)%n]-u)%n>(x[j]-u)%n]
                if m>=2:
                    assert len(inside)==m-1
                    for p in (1,2):
                        assert sum((1/G[j])**p for j in inside)*L0**p >= (m-1)**(p+1)
                        moment+=1
            assert countsum==L0 and marked==L0*gapfraction
            assert out<=2*L0*gapfraction
            assert c2<=2*(1+L0**2*sum(1/g for g in G)/n)
            assert c3<=4*(1+L0**3*sum(1/g**2 for g in G)/n)
            layers+=4
# Layer cake exact p=2, with a square width comparator scaled by A:
# F(s)=D(A s²) exactly, inverse moments satisfy M_g(2)=A M_b(1).
for n in (5,11,41):
  g=[F(rng.randrange(1,12),rng.randrange(1,10)) for _ in range(n)]
  for A in (F(2),F(7),F(50)):
    b=[A*x*x for x in g]
    assert sum(1/x**2 for x in g)==A*sum(1/y for y in b)
    layers+=1
print(json.dumps({"exact_short_count_tail_controls":tail,"exact_jensen_local_gap_checks":moment,"whole_origin_and_layer_cake_controls":layers,"seed":20270102},sort_keys=True))
