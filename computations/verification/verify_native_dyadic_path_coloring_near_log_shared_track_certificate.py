if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import json
import random
from bisect import bisect_left

def cd(i,j,n): return min((i-j)%n,(j-i)%n)
def wd(w,i,l): return tuple(w[(i+k)%len(w)] for k in range(l))
def eligible(w,R,Lp):
    n=len(w)
    U=[wd(w,i,Lp) for i in range(n)]
    E={i for i in range(n) if all(U[i]!=U[(i+d)%n] for d in range(-R+1,R) if d)}
    return E,U
def enc(u,K):
    a=0
    for v in u:a=K*a+v
    return a
def conflict(S,t,n):
    S=sorted(S)
    prev={}; nxt={}
    for k,i in enumerate(S):
        p=S[k-1]; q=S[(k+1)%len(S)]
        prev[i]=p if p!=i and (i-p)%n<t else None
        nxt[i]=q if q!=i and (q-i)%n<t else None
    return prev,nxt
def coloring(S,prev,C,ids):
    colors={i:ids[i] for i in S}
    rounds=0
    while C>16:
        b=(C-1).bit_length()
        new={}
        for i in S:
            p=prev[i]
            if p is None:new[i]=2*b
            else:
                x=colors[i]^colors[p]
                assert x
                bit=(x&-x).bit_length()-1
                new[i]=2*bit+((colors[i]>>bit)&1)
        colors=new; C=2*b+1; rounds+=1
        assert all(0<=colors[i]<C for i in S)
        assert all(p is None or colors[i]!=colors[p] for i,p in prev.items())
    return colors,C,rounds
def spaced(S,s,n):
    z=sorted(S)
    return len(z)<2 or all((z[(k+1)%len(z)]-i)%n>=s for k,i in enumerate(z))
def covered(E,S,R,n):
    z=sorted(S)
    if not z:return not E
    for i in E:
        k=bisect_left(z,i)
        if min(cd(i,z[k%len(z)],n),cd(i,z[k-1],n))>=4*R:return False
    return True
def select(w,R,Lp,K,counts):
    n=len(w); E,U=eligible(w,R,Lp); S=set(E); ids=[enc(u,K) for u in U]; s=1;D=Lp+R
    while s<R:
        t=min(2*s,R)
        assert spaced(S,s,n)
        prev,nxt=conflict(S,t,n)
        assert all(prev[i] is None or ids[i]!=ids[prev[i]] for i in S)
        colors,C,q=coloring(S,prev,K**Lp,ids)
        new=set()
        for c in range(C):
            for i in S:
                if colors[i]!=c:continue
                if prev[i] not in new and nxt[i] not in new:new.add(i)
        assert spaced(new,t,n)
        assert all(i in new or prev[i] in new or nxt[i] in new for i in S)
        S=new;s=t;D+=t*(q+C+1); counts['stage']+=1
    assert covered(E,S,R,n)
    assert S<=E
    counts['coverage']+=len(E)
    return S,D
counts={'stage':0,'coverage':0,'locality':0,'rotation':0,'period_exception':0}
for n in range(5,11):
    for w in product(range(2),repeat=n):
        R=2
        if n<=2*R:continue
        Lp=4*R
        S,D=select(w,R,Lp,2,counts)
        w2=w[1:]+w[:1]
        Q,_=select(w2,R,Lp,2,counts)
        assert Q=={(i-1)%n for i in S}
        counts['rotation']+=1
        E,_=eligible(w,R,Lp)
        for i in set(range(n))-E:
            assert any(wd(w,i,Lp)==wd(w,(i+d)%n,Lp) for d in range(-R+1,R) if d)
            counts['period_exception']+=1
rng=random.Random(741231)
for R in (3,5,9,16,31):
    Lp=4*R;K=3;n=3000
    for _ in range(2):
        w=[rng.randrange(K) for _ in range(n)]
        S,D=select(w,R,Lp,K,counts)
        if n>2*D+1:
            i=rng.randrange(n);v=w.copy()
            for j in range(n):
                if cd(i,j,n)>D:v[j]=rng.randrange(K)
            T,_=select(v,R,Lp,K,counts)
            assert (i in S)==(i in T)
            counts['locality']+=1
print(json.dumps(counts,sort_keys=True))
