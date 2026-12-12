#!/usr/bin/env python3
"""Finite rational two-graph and orientation interfaces, not an asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb
from random import Random
import json


def add(a,b):
    return (a[0]+b[0], a[1]+b[1])


def mul(a,b):
    return (a[0]*b[0], a[0]*b[1]+a[1]*b[0])


def div(a,b):
    return (a[0]/b[0], (a[1]*b[0]-a[0]*b[1])/(b[0]**2))


def jet(a):
    assert a[0]>0
    return a[1]/a[0]


def check_fibres():
    # Real rational dual numbers a + i h b, modulo h^2.
    # Choose independent input/output left and right rays and a free transverse.
    rng=Random(5192837)
    one=(Q(1),Q(0))
    def scalar():
        return (Q(rng.randrange(-4,5),40),Q(rng.randrange(-3,4),31))
    count=bad_sign=bad_edge=0
    for _ in range(225):
        t=rng.randrange(1,8)
        gs=[]; ds=[]; cs=[]
        for corner in range(4):
            w=[scalar() for i in range(2*t+1)]
            z=[scalar() for i in range(2*t+1)]
            c=[add(one,mul(x,y)) for x,y in zip(w,z)]
            gs0=[]; ds0=[]
            for i in range(2*t):
                # K = g * v_next u / c + r * (-z_next,1)^T (-w,1)
                # using e_0^*v=ue_0=1 and arbitrary r. Check directly on e_0.
                g=add(one,scalar()); r=scalar()
                p=div(g,c[i])
                a=add(p,mul(r,mul(z[i+1],w[i])))
                b=add(mul(p,z[i]),mul(r,(-z[i+1][0],-z[i+1][1])))
                u=add(mul(p,w[i+1]),mul(r,(-w[i][0],-w[i][1])))
                v=add(mul(p,mul(w[i+1],z[i])),r)
                measured_g=add(a,mul(b,w[i]))
                measured_d=add(a,mul(z[i+1],u))
                assert measured_g==g
                assert add(u,mul(v,w[i]))==mul(measured_g,w[i+1])
                assert add(b,mul(z[i+1],v))==mul(measured_d,z[i])
                assert jet(measured_g)==jet(measured_d)+jet(c[i])-jet(c[i+1])
                gs0.append(jet(measured_g)); ds0.append(jet(measured_d))
                count+=1
            gs.append(gs0); ds.append(ds0); cs.append(list(map(jet,c)))
        def delta(xs,i):
            return xs[0][i]+xs[1][i]-xs[2][i]-xs[3][i]
        full=sum(delta(gs,i) for i in range(2*t))
        mixed=sum(delta(gs,i) for i in range(t))+sum(delta(ds,i) for i in range(t,2*t))
        edge=delta(cs,t)-delta(cs,2*t)
        assert full==mixed+edge
        bad_sign+=int(full!=mixed-edge)
        bad_edge+=int(full!=mixed)
    assert bad_sign>200 and bad_edge>200
    return count,bad_sign,bad_edge


def rotate(x,i):return x[i:]+x[:i]


def check_clocks():
    total=twofold=fourfold=naive_overcount=clock_checks=ties_checked=0
    for m in range(12,44):
        for k in range(3,m-8):
            for x in range(3,m-k-5):
                for l in range(3,m-k-x-2):
                    z=m-k-x-l
                    lengths=(k,x,l,z)
                    # Clock origins are arbitrary. A phase value is attached to
                    # the physical point, not its integer position on the clock.
                    A=(7*k+l)%m; Q0=(11*z+x)%m
                    starts=((A+0)%m,(A+k)%m,(A+k+x)%m,(A+k+x+l)%m)
                    qstarts=(Q0,(Q0+k+z+l)%m,(Q0+k+z)%m,(Q0+k)%m)
                    words=[(d[2],d[1],d[0],d[3]) for d in (rotate(lengths,i) for i in range(4))]
                    tied=[j for j in range(4) if words[j]==min(words)]
                    assert (len(tied)>1)==(k==l and x==z)
                    assert (len(tied)==4)==(k==l==x==z)
                    total+=1
                    if len(tied)==2:twofold+=1
                    if len(tied)==4:fourfold+=1
                    if len(tied)>1:naive_overcount+=len(tied)-1
                    # Each possible first arc gives the same target clock.
                    offsets=tuple((starts[j]-qstarts[j])%m for j in range(4))
                    assert all(offsets[j]!=offsets[(j+1)%4] for j in range(4))
                    for shift in range(4):
                        order=[(shift-i)%4 for i in range(4)]
                        for first,second in zip(order,order[1:]+order[:1]):
                            assert (qstarts[first]+lengths[first])%m==qstarts[second]
                            assert (qstarts[first]+offsets[first])%m==starts[first]
                            assert (qstarts[second]+offsets[first])%m==starts[(first+1)%4]
                            # Inclusive mismatch with a one-date slide; one
                            # cannot demand a strictly interior integer date.
                            assert offsets[first]!=offsets[second]
                            clock_checks+=1
                    if len(tied)==1:continue
                    for rank in permutations(range(4)):
                        choice=min(tied,key=lambda i:rank[i])
                        for change in range(4):
                            shifted=rotate(words,change)
                            admissible=[j for j in range(4) if shifted[j]==min(shifted)]
                            assert (change+min(admissible,key=lambda j:rank[(change+j)%4]))%4==choice
                        ties_checked+=1
                    for a,b in product((-1,1),repeat=2):
                        signs=(a,b,-a,-b)
                        admissible=[j for j in tied if signs[j]>0 and (len(tied)==2 or signs[(j+1)%4]>0)]
                        assert len(admissible)==1
                        # Orientation test occurs before, not after, the mask.
                        chosen=admissible[0]
                        for mask in product((False,True),repeat=4):
                            picks=sum(1 for j in admissible if mask[j])
                            assert picks==int(mask[chosen])
    assert total==sum(comb(m-4*3+3,3) for m in range(12,44))
    assert twofold>0 and fourfold>0 and naive_overcount==twofold+3*fourfold
    return total,twofold,fourfold,naive_overcount,clock_checks,ties_checked


def check_slide_without_lower_bound():
    # A finite bare-map negative control. Two distinct schedules (all cuts
    # shifted by one) have exactly the same ordered pair and both meet the
    # upper-only closeness test. This is not a physical large-N simulation.
    lengths=(21,23,17,26)
    m=sum(lengths)
    cuts=(0,21,44,61)
    h=[(0,0)]*m
    for A,x,n in zip(cuts,lengths,((1,2),(-2,1),(3,-1),(-1,-1))):
        h[A+x//2]=n
    def L(z):return 3*z[0]-4*z[1],-2*z[0]+3*z[1]
    def sub(v,w):return (v[0]-w[0],v[1]-w[1])
    def norm(v):return max(map(abs,v))
    def central(v):return tuple((a+Q(1,2))%1-Q(1,2) for a in v)
    def orbit(deck):
        p=(0,0); u=(1,0); v=(0,1)
        for a in deck:p=sub(L(p),a); u=L(u); v=L(v)
        a,b,c,d=u[0]-1,v[0],u[1],v[1]-1
        z=(Q(-d*p[0]+b*p[1],a*d-b*c),Q(c*p[0]-a*p[1],a*d-b*c))
        out=[z]
        for a in deck:out.append(sub(L(out[-1]),a))
        assert out[-1]==z
        return [central(r) for r in out[:-1]]
    src=orbit(h)
    targets=[]
    for slide in (0,1):
        strings=[[(A+slide+j)%m for j in range(x)] for A,x in zip(cuts,lengths)]
        order=strings[0]+strings[3]+strings[2]+strings[1]
        q=orbit([h[j] for j in order])
        targets.append(q)
        assert len(set(q))==len(set(src))==m and not set(q).intersection(src)
        assert max(norm(central(sub(q[i],src[j]))) for i,j in enumerate(order))<Q(1,10000)
        for i,j in ((cuts[0],cuts[2]),(cuts[1],cuts[3])):
            diff=central(sub(src[i+slide],src[j+slide]))
            assert 0<norm(diff)<Q(1,10000)
    assert targets[1]==rotate(targets[0],1)
    return 2


def main():
    assert 172**100*5829**99 < 1000**199
    assert 5829**199*1000 < 5828**200
    assert 5829**99*1000 < 5828**100
    # λ=3+2√2 lies strictly between 5.828 and 5.829.
    assert 2828**2<8*1000**2<2829**2
    n,a,b=check_fibres()
    slides=check_slide_without_lower_bound()
    clock,two,four,naive,slots,rank=check_clocks()
    print(json.dumps(dict(dual_jet_transfers=n,wrong_sign_rejections=a,missing_endpoint_rejections=b,
      length_compositions=clock,twofold_words=two,fourfold_words=four,naive_extra_orientations=naive,
      clock_endpoint_identities=slots,lex_tie_ranks=rank,upper_only_duplicate_slides=slides),sort_keys=True))


if __name__=="__main__":main()
