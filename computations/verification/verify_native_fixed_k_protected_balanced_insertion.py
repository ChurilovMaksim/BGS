"""Exact finite marker/count controls and numerical sign-margin checks.
This does not establish shadowing, weighted periodic mass, or W6 phase bounds.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction
from itertools import combinations
import math
import random

P,Q=1,2

def target(colors,p,qs,r,s,A):
    d=len(colors)
    # Intrinsic labels of source dates are represented by their integer index;
    # inserted dates have None. Rotate to p-cut for cyclic comparison.
    visits={p:(P,r+int(A))}
    ordered=sorted(qs,key=lambda t:(t-p)%d)
    for j,t in enumerate(ordered):
        visits[t]=(Q,s+int(not A and j==0))
    out=[]
    for i,c in enumerate(colors):
        if i in visits:
            z,l=visits[i]
            out.extend([(z,None)]*l)
        out.append((c,i))
    return out

def recover(out,r,s):
    m=len(out)
    # Maximal cyclic color runs.
    starts=[]
    for i,(c,_) in enumerate(out):
        if c and out[(i-1)%m][0]!=c:
            starts.append(i)
    marked=[]
    for i in starts:
        c=out[i][0]
        l=1
        while l<m and out[(i+l)%m][0]==c:
            l+=1
        if l >= (r if c==P else s)+1:
            marked.append((i,c,l))
    p_run=[z for z in marked if z[1]==P]
    assert len(p_run)==1
    # Delete first l-1 entries of each run, preserving final source date.
    deleted=set()
    cuts=[]
    for i,c,l in marked:
        d0=[(i+j)%m for j in range(l-1)]
        assert all(out[j][1] is None for j in d0)
        assert not deleted.intersection(d0)
        deleted.update(d0)
        cuts.append((out[(i+l-1)%m][1],c,l-1))
    start=(p_run[0][0]+p_run[0][2]-1)%m
    retained=[out[(start+j)%m][1] for j in range(m) if (start+j)%m not in deleted]
    assert None not in retained
    return tuple(retained),tuple(sorted(cuts))

def run():
    rng=random.Random(20261230)
    marker_checks=bin_checks=phase_checks=scale_checks=0
    for d in [18,25,33,45]:
        colors=[0]*d
        for j in range(1,d,3):
            colors[j]=P if (j//3)%3==0 else Q
        ps=[i for i,c in enumerate(colors) if c==P]
        qs=[i for i,c in enumerate(colors) if c==Q]
        for k in range(2,min(6,len(qs)+1)):
            for r,s in [(3,4),(4,6),(6,3)]:
                seen=set()
                for p in ps:
                    for chosen in combinations(qs,k-1):
                        for A in [True,False]:
                            out=target(colors,p,chosen,r,s,A)
                            m=len(out)
                            v=rng.randrange(m)
                            shifted=out[v:]+out[:v]
                            ret,cuts=recover(shifted,r,s)
                            assert ret==tuple((p+i)%d for i in range(d))
                            q_first=min(chosen,key=lambda j:(j-p)%d)
                            expected=[(p,P,r+int(A))]+[(t,Q,s+int(not A and t==q_first)) for t in chosen]
                            assert cuts==tuple(sorted(expected))
                            assert (ret,cuts) not in seen
                            seen.add((ret,cuts))
                            marker_checks+=1
    for M in [17,21,80,500,7000]:
        for _ in range(20):
            counts=[0]*8
            for _ in range(M):
                counts[rng.randrange(8)]+=1
            q=sum(c*c for c in counts)
            assert 8*q>=M*M
            assert sum(c*(c-1) for c in counts)==q-M
            bin_checks+=1
    for _ in range(5000):
        j=rng.randrange(8)
        x=Fraction(j,8)+Fraction(rng.randrange(10000),80000)
        y=Fraction(j,8)+Fraction(rng.randrange(10000),80000)
        assert abs(x-y)<Fraction(1,8)
        err=rng.uniform(-.1,.1)
        assert math.cos(math.pi+2*math.pi*float(x-y)+err)<-.6
        assert math.cos(2*math.pi*float(x-y)+err)>.6
        phase_checks+=1
    for n in range(1,151):
        N=41**n
        # exact critical factor products for each fixed k; ceilings
        # selected by rational comparisons.
        for k in [2,3,5,10,20]:
            factors=[]
            for lam,e in [(Fraction(57,10),1),(Fraction(59,10),k-1)]:
                b=3
                r=max(0,int(n*math.log(41)/math.log(float(lam))))
                while lam**r<N:
                    r+=1
                while r and lam**(r-1)>=N:
                    r-=1
                factor=N/lam**(r+b)
                assert 1/lam**(b+1)<factor<=1/lam**b
                factors.append((factor,e,lam))
            v=math.prod(x**e for x,e,_ in factors)
            assert math.prod(1/lam**(4*e) for _,e,lam in factors)<v<=math.prod(1/lam**(3*e) for _,e,lam in factors)
            scale_checks+=1
    print(f"PASS {marker_checks} shifted intrinsic markers/recoveries, {bin_checks} exact bin counts, {phase_checks} two-sided coherent sign checks, {scale_checks} exact fixed-k critical scales")
if __name__=="__main__":
    run()
