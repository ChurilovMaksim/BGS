#!/usr/bin/env python3
"""Exact finite guards for the signed soft assignment proof.

The geometric fixture uses rational torus grids, not the physical Gibbs law.
The Fourier fixture is an exactly flat Walsh phase, not a Floquet sample.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
from math import comb,isqrt
from random import Random
import json


def cheb(k,z):
    a,b=Q(1),z
    for _ in range(k):
        a,b=b,2*z*b-a
    return a


def tests_cheb():
    count=0
    for m in (3,5,9,16,25,40):
        k=12*isqrt(m)+12
        z0=Q(2*m+1,2*m-1)
        den=cheb(k,z0)**2
        assert den>m**6
        for x in range(16*m+1):
            t=Q(x,16)
            y=cheb(k,z0-4*t/(2*m-1))**2/den
            assert 0<=y<=1
            if not x:
                assert y==1
            if t>=Q(1,2):
                assert y<=1/den
            count+=1
        t=Q(1,m**12)
        y=cheb(k,z0-4*t/(2*m-1))**2/den
        assert 1-y<=8*k*k*t/m
    return count


def tests_jackson():
    count=0
    for d in range(1,129):
        coeff=[0]+list(range(1,d+1))+list(range(d-1,-1,-1))
        a=sum(j*j for j in coeff)
        b=sum(j*k for j,k in zip(coeff,coeff[1:]))
        assert 3*a==d*(2*d*d+1)
        assert a-b==d
        eta=Q(b,a)
        assert 1-eta==Q(3,2*d*d+1)
        for mass,caps in ((1,[0,1]),(9,[1,5,0,3]),(12,[7,1,1,1,0,0,2])):
            new=sum(eta*x+(1-eta)*mass/2 for x in caps)
            assert new==mass*(eta+(1-eta)*len(caps)/2)
            assert new>=mass
            count+=1
    return count


def match(left,right,allowed):
    # Independent integral reference, one unit per list entry.
    owner={}
    def put(i,used):
        for j,y in enumerate(right):
            if j in used or not allowed(left[i],y):
                continue
            used.add(j)
            if j not in owner or put(owner[j],used):
                owner[j]=i
                return True
        return False
    return sum(put(i,set()) for i in range(len(left)))


def flow(x,y,allowed):
    # Directed integer residual network.
    a,b=len(x),len(y)
    src,sink=a+b,a+b+1
    adj=[{} for _ in range(sink+1)]
    def add(i,j,c):
        adj[i][j]=c
        adj[j][i]=0
    cap=sum(x.values())
    for i,u in enumerate(x):
        add(src,i,x[u])
        for j,v in enumerate(y):
            if allowed(u,v):
                add(i,a+j,cap)
    for j,v in enumerate(y):
        add(a+j,sink,y[v])
    value=0
    while True:
        parent={src:None}
        todo=[src]
        for i in todo:
            if sink in parent:
                break
            for j,t in adj[i].items():
                if t and j not in parent:
                    parent[j]=i
                    todo.append(j)
        if sink not in parent:
            return value
        amt=cap
        v=sink
        while v!=src:
            u=parent[v]
            amt=min(amt,adj[u][v])
            v=u
        assert amt>0
        v=sink
        while v!=src:
            u=parent[v]
            adj[u][v]-=amt
            adj[v][u]+=amt
            v=u
        value+=amt


def tests_flow():
    count=0
    for bits in range(16):
        def allowed(i,j):
            return (bits>>(2*i+j))&1
        prev={}
        for caps in product(range(4),repeat=4):
            a,b,c,d=caps
            f=flow({0:a,1:b},{0:c,1:d},allowed)
            assert f==match([0]*a+[1]*b,[0]*c+[1]*d,allowed)
            for i,z in enumerate(caps):
                if z:
                    p=caps[:i]+(z-1,)+caps[i+1:]
                    assert 0<=f-prev[p]<=1
            prev[caps]=f
            count+=1
    return count


def grid_test():
    # Coordinates on Z/(K*s), grid K by K, tents with denominator s^2.
    # delta=6/K and the conservative tent support radius r0=3/(2K).
    K,s,l=32,4,16
    D=K*s
    assert K%l==0 and 4*Q(3,2)<=6 and 2<=Q(3,2)**2
    def dist2(x,y,n):
        return sum(min((i-j)%n,(j-i)%n)**2 for i,j in zip(x,y))
    def hard(x,y,r):
        return match(x,y,lambda u,v: dist2(u,v,D)<=(r*s)**2)
    def tents(points):
        hist={}
        for a,b in points:
            i,j=a//s,b//s
            u,v=a%s,b%s
            for p,r in ((i,s-u),(i+1,u)):
                for q,t in ((j,s-v),(j+1,v)):
                    if r*t:
                        pos=(p%K,q%K)
                        assert dist2((a,b),(pos[0]*s,pos[1]*s),D)*4<=9*s*s
                        hist[pos]=hist.get(pos,0)+r*t
        assert sum(hist.values())==len(points)*s*s
        return hist
    def blocks(hist,a,b):
        out={}
        for (i,j),val in hist.items():
            label=(((i-a)%K)//l,((j-b)%K)//l)
            out.setdefault(label,{})[(i,j)]=val
        return out
    def allowed(u,v):
        return dist2(u,v,K)<=9**2
    rng=Random(20261212)
    cases=[([(0,0)]*4,[(D-1,0)]*4),
           ([(0,0)]*4,[(0,0), (0,D//2), (D//2,0), (D//2,D//2)]),
           ([(0,0),(D-3,D-2),(1,0)],[(s*6,0),(0,0),(D-2,D-2)])]
    for m in (4,7,9,13):
        for _ in range(2):
            def points():
                return [(rng.randrange(D),rng.randrange(D)) for _ in range(m)]
            cases.append((points(),points()))
    count=0
    for X,Y in cases:
        low=hard(X,Y,6)
        top=hard(X,Y,12)
        x,y=tents(X),tents(Y)
        total=0
        for a,b in product(range(l),repeat=2):
            xx,yy=blocks(x,a,b),blocks(y,a,b)
            value=sum(flow(xx[z],yy[z],allowed) for z in xx.keys()&yy.keys())
            assert value<=top*s*s
            total+=value
            count+=1
        # A permitted edge spans at most nine fine steps on either axis.
        assert low*(l-9)**2*s*s<=total<=top*l*l*s*s
    return {"rational_pairs":len(cases),"block_offsets_tested":count}


def tests_walsh():
    # Synthetic G=(Z/2)^4 with a normalized bent phase, cap exactly 1.
    def walsh(v):
        a=v[:]
        step=1
        while step<len(a):
            for i in range(0,len(a),2*step):
                for j in range(i,i+step):
                    a[j],a[j+step]=a[j]+a[j+step],a[j]-a[j+step]
            step*=2
        return a
    z=[Q((-1)**(((x&3)&(x>>2)).bit_count()),4) for x in range(16)]
    assert all(abs(t)==1 for t in walsh(z))
    p=[Q((i^j).bit_count(),4) for i in range(16) for j in range(16)]
    def norm(w):
        return sum(map(abs,walsh(w)))/len(w)
    bound=norm(p)+norm([1-q for q in p])
    count=0
    for n in range(1,9):
        total=Q(0)
        variation=Q(0)
        norms=Q(0)
        for r in range(n+1):
            row=[comb(n,r)*q**r*(1-q)**(n-r) for q in p]
            value=sum(z[i]*z[j]*row[16*i+j] for i,j in product(range(16),repeat=2))
            assert abs(value)<=norm(row)
            variation+=abs(value)
            norms+=norm(row)
            total+=value
            count+=1
        assert total==sum(z)**2 and variation<=norms<=bound**n
    return count


def main():
    report={"chebyshev_points":tests_cheb(),
            "jackson_normalizations":tests_jackson(),
            "flow_capacity_cases":tests_flow(),
            "grid":grid_test(),"walsh_bins":tests_walsh()}
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
