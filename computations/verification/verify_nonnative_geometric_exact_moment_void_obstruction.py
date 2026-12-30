"""Finite exact rational geometric unit-window controls only.
No physical eigenphase reproduction claimed except that determinant can be rotated.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import lcm,prod
import json

def cluster_integral(q,k,delta):
    return q**k*(1-(q-1)*delta)+2*delta*sum(j**k for j in range(1,q))

def windows_exact(points,N,kmax):
    # Event sweep of periodic origin arcs [x_j-1,x_j). Breakpoints rational.
    events={Q(0):0,Q(N):0}
    count=0
    for p in points:
        a=(p-1)%N
        b=p%N
        if a<b:
            events[a]=events.get(a,0)+1
            events[b]=events.get(b,0)-1
        elif a>b:
            count+=1
            events[a]=events.get(a,0)+1
            events[b]=events.get(b,0)-1
        else:
            raise AssertionError("N>1")
    stat=[Q(0)]*(kmax+1)
    last=Q(0)
    for t,change in sorted(events.items()):
        size=t-last
        stat[0]+=size*(count==0)
        for k in range(1,kmax+1): stat[k]+=size*count**k
        count+=change;last=t
    return [v/N for v in stat]

def arrange(sizes,N,delta):
    widths=[1+(q-1)*delta for q in sizes]
    slack=(N-sum(widths))/len(sizes)
    assert slack>0
    points=[]
    pos=Q(0)
    for q,width in zip(sizes,widths):
        points.extend(pos+j*delta for j in range(q))
        pos+=width+slack
    assert len(set(points))==len(points)==N and pos==N
    return points

def mixtures(q):
    a=[Q(1,prod(t-u for u in q if t!=u)) for t in q]
    mass=sum(map(abs,a))
    wpos=[2*max(z,Q(0))/mass for z in a]
    wneg=[2*max(-z,Q(0))/mass for z in a]
    D=lcm(*(x.denominator for w in [wpos,wneg] for t,v in zip(q,w) for x in [v/t]))
    pos=[int(D*v/t) for t,v in zip(q,wpos)]
    neg=[int(D*v/t) for t,v in zip(q,wneg)]
    assert sum(t*n for t,n in zip(q,pos))==sum(t*n for t,n in zip(q,neg))==D
    return D,pos,neg

def main():
    choices=[[1,2,3],[1,2,4],[1,3,5],[1,2,3,4],[1,2,4,5],[1,2,3,4,5],[1,2,3,4,5,6],
        [1,3,7,13],[1,2,5,10,17],[1,4,13]]
    formula_cases=geometry_cases=0
    min_gap=None
    for q in choices:
        M=max(q);d=len(q)-2
        D,pos,neg=mixtures(q)
        delta=Q(1,4*M)
        for k in range(1,d+1):
            assert sum(n*cluster_integral(t,k,delta) for n,t in zip(pos,q))==sum(n*cluster_integral(t,k,delta) for n,t in zip(neg,q))
            formula_cases+=1
        h=[1-sum(Q(n,D)*(1+(t-1)*delta) for n,t in zip(ns,q)) for ns in [pos,neg]]
        assert 0<abs(h[0]-h[1])
        min_gap=min(abs(h[0]-h[1]),min_gap) if min_gap is not None else abs(h[0]-h[1])
        # Exact periodic event sweep for manageable sizes, including filler.
        if D>5000: continue
        N=D+(D%2==0)
        for fill in [0,2]:
            if N+fill>5000: continue
            vals=[]
            for ns in [pos,neg]:
                sizes=[t for t,n in zip(q,ns) for _ in range(n)]+[1]*(N+fill-D)
                x=arrange(sizes,N+fill,delta)
                stat=windows_exact(x,N+fill,d)
                expected=[1-sum(1+(t-1)*delta for t in sizes)/(N+fill)]
                expected += [sum(cluster_integral(t,k,delta) for t in sizes)/(N+fill) for k in range(1,d+1)]
                assert stat==expected,(stat,expected)
                vals.append(stat)
            assert vals[0][1:]==vals[1][1:] and vals[0][0]!=vals[1][0]
            geometry_cases+=1
    print(json.dumps({"status":"PASS","exact_cluster_moment_polynomial_controls":formula_cases,
      "exact_simple_circular_spectral_pair_event_sweeps":geometry_cases,"minimum_fixture_void_gap":str(min_gap),
      "scope":"rational circular nonnative comparison arrays only; no native spectral approximation"},sort_keys=True))

if __name__=="__main__":
    main()
