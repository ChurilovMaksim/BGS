"""Independent exact finite single-seam rooted Euler checks, no asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import itertools, collections, math, json
from fractions import Fraction
def comp(p,q): return tuple(p[q[i]] for i in range(len(p)))
def one(p):
    seen=set(); i=0
    while i not in seen:seen.add(i);i=p[i]
    return len(seen)==len(p)
def key(x,k,H,r):
    m=len(x)
    a=tuple(tuple(sorted((x[u+i*H],x[u+i*H+1]) for i in range(k))) for u in range(H-1))
    short=tuple(sorted((x[(a+1)*H-1],x[(a+1)*H]) for a in range(k-1)))
    long=(x[k*H-1],*x[k*H:],x[0])
    return a,short,long
checks=collections.Counter()
for n,k,H,r in [(2,2,2,1),(3,2,2,1),(3,2,3,1),(3,3,2,1),(3,3,2,2),(4,2,3,1),(4,3,2,1),(3,3,3,1)]:
    words=list(itertools.product(range(n),repeat=k*H+r))
    sizes=collections.Counter(key(x,k,H,r) for x in words)
    for x in words:
        hits=[]; good=True
        for u in range(H):
            group=collections.defaultdict(list)
            for i in range(k): group[x[u+i*H]].append(i)
            repeats=[a for a in group.values() if len(a)>1]
            if repeats:
                if len(repeats)!=1 or len(repeats[0])!=2:good=False
                else:hits.append((u,repeats[0]))
        active=sum(len(set(x[u+i*H] for i in range(k)))<k for u in range(H))
        B=sizes[key(x,k,H,r)]
        assert B<=k*math.factorial(k)**active;checks["bounded_multiplicity"]+=1
        sites={u for u,_ in hits}
        if 0 in sites or H-1 in sites or any(u+1 in sites for u in sites):good=False
        if good:
            ways=0
            sig=tuple((a+1)%k for a in range(k))
            for bits in itertools.product((0,1),repeat=len(hits)):
                p=tuple(range(k))
                for bit,(_,pair) in zip(bits,hits):
                    if bit:
                        a,b=pair;tr=list(range(k));tr[a],tr[b]=tr[b],tr[a]
                        p=comp(tuple(tr),p)
                ways+=one(comp(sig,p))
            assert B==ways,(n,k,H,r,x,B,ways)
            checks["unique_distinguished_root"]+=1
# Exact possible loop count for independent permutations per column:
for k in range(2,7):
    perms=list(itertools.permutations(range(k)))
    for p in perms:
        for d in range(1-k,k):
            if d==0:continue
            # It is enough to compare a permutation to identity by relabeling.
            assert sum(p[i]-i==d for i in range(k))<=k-1
            checks["nonzero_displacement_loop_bound"]+=1
# Herglotz seam Gram entries: use rational orthogonal one-site 2x2
# rotation with trace 6/5, exactly normalized. Compare boundary contractions
# via explicit tensor permutation matrix for k=2,3,4.
import numpy as np
for k in range(2,5):
    xs=list(itertools.product(range(2),repeat=k));ix={x:i for i,x in enumerate(xs)}
    n=2**k
    I=np.eye(n,dtype=object);U=np.array([[Fraction(3,5),Fraction(-4,5)],[Fraction(4,5),Fraction(3,5)]],dtype=object)
    def pm(p):
        a=np.zeros((n,n),dtype=object)
        for j,x in enumerate(xs):a[ix[tuple(x[p.index(i)] for i in range(k))],j]=1
        return a
    R=pm(tuple((i+1)%k for i in range(k)))
    for r in (1,2,3):
        Ur=np.linalg.matrix_power(U,r)
        C=np.kron(Ur,np.eye(2**(k-1),dtype=object))
        V=R@C
        for p in itertools.permutations(range(k)):
            P=pm(p);v=(P.T@V@P@V.T).trace()/Fraction(n)
            if comp(p,tuple((i+1)%k for i in range(k)))==comp(tuple((i+1)%k for i in range(k)),p):
                want=1 if p==tuple(range(k)) else (Ur.trace()/2)**2
                assert v==want;checks["commuting_seam_pairing"]+=1
print(json.dumps({"checks":dict(checks),"scope":"finite exact checks only"},sort_keys=True))
