"""Exact finite replay of the folded-window measure and proof construction."""
from fractions import Fraction as Q
from random import Random
from math import floor, ceil


def require(condition, message):
    if not condition:
        raise ValueError(message)


def meet(a, b):
    return max(Q(0), min(a[1], b[1]) - max(a[0], b[0]))


def arc(theta, half_width):
    ends = (theta - half_width, theta + half_width)
    return [(max(Q(0), ends[0]+k), min(Q(1),ends[1]+k))
            for k in (-1,0,1) if ends[1]+k>0 and ends[0]+k<1]


def union(intervals):
    out = []
    for l, r in sorted(intervals):
        if out and l <= out[-1][1]:
            out[-1] = (out[-1][0],max(out[-1][1],r))
        else:
            out.append((l,r))
    return out


def preimages(interval,r):
    return [( (interval[0]+j)/r,(interval[1]+j)/r ) for j in range(r)]


def prob_convolve(theta,v,target):
    lo,hi=theta-v/2,theta+v/2
    return sum((meet((lo,hi),(target[0]+k,target[1]+k))
                for k in range(floor(lo)-1,ceil(hi)+2)),Q(0))/v


rng=Random(7181)
checked=0
for _ in range(80):
    N,r,K=rng.randrange(1,22),rng.randrange(1,15),rng.randrange(2,12)
    w=Q(rng.randrange(1,30*N+1),30)
    vals=[Q(rng.randrange(40),40) for _ in range(N)]
    arcs=sum((arc(theta,w/(2*N)) for theta in vals), [])
    u=union(arcs)
    for j in range(K):
        J=(Q(j,K),Q(j+1,K))
        P=preimages(J,r)
        alpha=sum((meet(v,p) for v in u for p in P), Q(0))
        count=sum((meet(v,p) for v in arcs for p in P), Q(0))
        rhs=w/N*sum((prob_convolve((r*t)%1,r*w/N,J) for t in vals),Q(0))
        require(count == rhs, "folded first-moment convolution identity failed")
        require(0 <= alpha <= Q(1,K) and alpha <= rhs, "occupied-origin submeasure domination failed")
        checked+=1

realized=0
for _ in range(20):
    N,r,K=257+rng.randrange(40),rng.randrange(1,9),11
    w=Q(4,3)
    D=Q(N, K*r)
    require(D > w, "test preimage too short for window")
    weights=[rng.randrange(16) for _ in range(K)]
    nu=[Q(x,sum(weights)) for x in weights]
    alphas=[min(Q(1,K),w*x)*Q(rng.randrange(1,9),8) for x in nu]
    nr0=[N*x/r for x in nu for _ in range(r)]
    nr=[floor(x) for x in nr0]
    left=N-sum(nr)
    for j,z in enumerate(nr0):
        if left and z!=nr[j]:
            nr[j]+=1
            left-=1
    require(left == 0, "integer rounding did not allocate exactly N points")
    vals=[]
    for j,a in enumerate(alphas):
        for k,(lo,hi) in enumerate(preimages((Q(j,K),Q(j+1,K)),r)):
            n=nr[j*r+k]
            H=N*a/r
            q=floor(H/w)
            require(q <= n, "coverage allocation needs more point centers than assigned")
            pos=[lo+(Q(1,2)+v)*w/N for v in range(q)]
            pos+=[pos[0] if pos else (lo+hi)/2]*(n-q)
            vals.extend(pos)
    require(len(vals) == N and all(0 <= x < 1 for x in vals), "constructed disk points have wrong count or range")
    u=union(sum((arc(v,w/(2*N)) for v in vals),[]))
    for j in range(K):
        I=(Q(j,K),Q(j+1,K))
        covered=sum((meet(a,b) for a in u for b in preimages(I,r)),Q(0))
        fold_count=sum(I[0]<=(v*r)%1<I[1] for v in vals)
        require(abs(covered-alphas[j]) <= r*w/N, "coverage error exceeds the per-preimage rounding bound")
        require(abs(Q(fold_count,N)-nu[j]) <= Q(r,N), "folded mass error exceeds the per-preimage rounding bound")
        realized+=1
print("exact finite folded-window identities:", checked)
print("exact rounded feasibility cells:", realized)
