import itertools, json, random

def require(c, label):
    if not c: raise RuntimeError(label)

def check(n,r):
    N=len(n); ys=set()
    for d in itertools.product(range(r+1),repeat=N):
        y=tuple(n[i]+d[i-1]-d[i] for i in range(N))
        if min(y)>=0: ys.add(y)
    sq=lambda y:sum(v*v for v in y)
    opts=[y for y in ys if sq(y)==min(map(sq,ys))]
    L=[sum(sorted(y,reverse=True)[:k]) for y in opts for k in range(N+1)]
    require(len({tuple(sorted(y)) for y in opts})==1,'sorted minimizer')
    E=[]
    for K in range(N+1):
        cut=max(sum(n[i]-K for i in range(N) if S>>i&1)-r*sum(bool(S>>i&1) and not bool(S>>((i+1)%N)&1) for i in range(N)) for S in range(1<<N))
        e=min(sum(max(v-K,0) for v in y) for y in ys)
        require(e==cut,'mincut')
        require(all(sum(max(v-K,0) for v in y)==cut for y in opts),'simultaneous hinge')
        E.append(e)
    for K in range(N+1):
        require(min(sum(max(v-K,0)**2 for v in y) for y in ys)==E[K]+2*sum(E[K+1:]),'square')
    for y in opts:
        require(all(all(sum(sorted(y,reverse=True)[:k])<=sum(sorted(z,reverse=True)[:k]) for k in range(N+1)) for z in ys),'majorization')
    return len(ys),N+1

if __name__=='__main__':
    rng=random.Random(137); count=profiles=cuts=0
    for N in range(1,7):
        for trial in range(36):
            n=[0]*N
            for i in range(N): n[rng.randrange(N)]+=1
            r=rng.randrange(min(3,N)+1)
            p,k=check(n,r);count+=1;profiles+=p;cuts+=k
    # Disconnected overload cut can strictly beat every single interval.
    n=(3,0,0,3,0,0);r=1;N=6;K=1
    p,k=check(n,r)
    full=max(sum(n[i]-K for i in range(N) if S>>i&1)-r*sum(bool(S>>i&1) and not bool(S>>((i+1)%N)&1) for i in range(N)) for S in range(1<<N))
    one=max(0,max(sum(n[(i+j)%N]-K for j in range(l))-r for i in range(N) for l in range(1,N)))
    require(full==2 and one==1,'disconnected cut adverse')
    print(json.dumps({'cases':count+1,'feasible_profiles':profiles+p,'cut_levels':cuts+k,'disconnected_max':full,'single_interval_max':one,'status':'PASS'},sort_keys=True))
