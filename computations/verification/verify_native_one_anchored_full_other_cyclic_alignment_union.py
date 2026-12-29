if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from fractions import Fraction as F
import json

def words(k,n): return product(range(k),repeat=n)
def cyclic_sub(w,j,r): return tuple(w[(j+i)%len(w)] for i in range(r))
def starts(u,v): return [j for j in range(len(v)) if cyclic_sub(v,j,len(u))==u]
def cluster_coef(pos,r):
    b=[-1]
    P=[-1]
    for j in range(1,len(pos)):
        b.append(-sum(b[i] for i in range(j) if pos[j]-pos[i]<r))
        P.append(P[-1]+b[-1])
    assert all(v in (-1,0) for v in P)
    return b[-1]
counts={'indicator':0,'cluster_coefficient':0,'cover_injection':0,'vector_error_l1':0,'greedy_cumulative':0}
for n in range(1,8):
    for r in range(1,n+1):
        for v in words(2,n):
            obs=set(cyclic_sub(v,j,r) for j in range(n))
            assert len(obs)<=n
            for u in words(2,r):
                S=starts(u,v)
                ie=sum((-1)**(k+1) for k in range(1,len(S)+1) for _ in combinations(S,k))
                assert ie==(u in obs)
                counts['indicator']+=1
        for ell in range(r,n+1):
            # For each possible linear covering start list with prescribed endpoints,
            # reconstruction from u is unique and the first r symbols recover u.
            if ell==r:
                lists=[(0,)]
            else:
                lists=[(0,)+s+(ell-r,) for k in range(ell-r) for s in combinations(range(1,ell-r),k)]
            for p in lists:
                if any(b-a>=r for a,b in zip(p,p[1:])): continue
                image=set()
                for u in words(2,r):
                    v=[None]*ell
                    ok=True
                    for j in p:
                        for k,a in enumerate(u):
                            if v[j+k] not in (None,a): ok=False
                            v[j+k]=a
                    if not ok: continue
                    assert None not in v and tuple(v[:r])==u
                    assert tuple(v) not in image
                    image.add(tuple(v))
                    counts['cover_injection']+=1
                # all valid selected endpoints, check exact coefficient recurrence.
                direct=sum((-1)**len(S) for k in range(len(p)+1)
                           for S in combinations(p,k)
                           if S and S[0]==p[0] and S[-1]==p[-1]
                           and all(b-a<r for a,b in zip(S,S[1:])))
                assert direct==cluster_coef(p,r) and abs(direct)<=1
                counts['cluster_coefficient']+=1
                # Greedy jumps for cumulative coefficient.
                for j in range(len(p)):
                    # If the recurrence references P_{-1}=0, except P_0=-1:
                    # Use exact direct recursion and compare via the greedy chain.
                    def g(k):
                        if k==0:return -1
                        if k<0:return 0
                        pred=[t for t in range(k) if p[k]-p[t]>=r]
                        return g(pred[-1] if pred else -1)
                    explicit=sum(cluster_coef(p[:i+1],r) for i in range(j+1))
                    assert explicit==g(j)
                    counts['greedy_cumulative']+=1
        # exact l1 incidence error bound
        E=[(v,F((-1)**sum(v),2**n)) for v in words(2,n)]
        lhs=sum(abs(sum(w for v,w in E if starts(u,v))) for u in words(2,r))
        assert lhs<=n*sum(abs(w) for _,w in E)
        counts['vector_error_l1']+=1
print(json.dumps(counts,sort_keys=True))
