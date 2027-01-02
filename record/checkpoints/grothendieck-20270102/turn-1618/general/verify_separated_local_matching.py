import itertools as I, math, json, random

def require(c):
    if not c: raise RuntimeError('failed')
def parts(n):
    if not n: yield ();return
    for p in parts(n-1):
        yield p+((n-1,),)
        for j in range(len(p)):
            yield p[:j]+(p[j]+(n-1,),)+p[j+1:]
def mu(p): return math.prod((-1)**(len(c)-1)*math.factorial(len(c)-1) for c in p)
def equal(p,l):return all(all(l[x]==l[c[0]] for x in c) for c in p)
rng=random.Random(5823); counts=dict(mobius=0,stirling=0,rank_probability=0,signed_average=0,ranks=0)
for k in range(1,7):
    P=list(parts(k)); coeff=[0]*k
    for p in P: coeff[k-len(p)]+=abs(mu(p))
    ref=[1]+[0]*(k-1)
    for i in range(k):
        for r in range(k-1,0,-1):ref[r]+=i*ref[r-1]
    require(ref==coeff);counts['stirling']+=k
    for l in I.product(range(3),repeat=k):
        require(sum(mu(p) for p in P if equal(p,l))==int(len(set(l))==k));counts['mobius']+=1
    for p in P:
        for q in P:
            J={i for c in p+q if len(c)>1 for i in c}; require(len(J)<=2*(2*k-len(p)-len(q)));counts['ranks']+=1
for H,b,k in [(3,2,2),(4,2,3),(4,3,3),(5,2,4)]:
    dates=list(I.permutations(range(H*b),k));P=list(parts(k))
    ev={p:[d for d in dates if equal(p,[i//b for i in d])] for p in P}
    for p,dd in ev.items():
        r=k-len(p);require(len(dd)*H**r<=len(dates)*2**r if H*b>=2*k else True);counts['rank_probability']+=1
    if k>2:continue
    for _ in range(8):
        # Signed root amplitudes and deterministic realized categorical labels.
        X=[[rng.randrange(3) for _ in range(H*b)] for _ in range(3)]
        Y=[[rng.randrange(3) for _ in range(H*b)] for _ in range(2)]
        sx=[rng.randrange(-5,6) for _ in X]; sy=[rng.randrange(-5,6) for _ in Y]
        good=lambda d:len({i//b for i in d})==k
        hist=lambda X,Y,a,c:int(all(X[i]==0 or X[i]!=Y[j] for i,j in zip(a,c)))
        for x,s in zip(X,sx):
            for y,t in zip(Y,sy):
                lhs=sum(s*t*hist(x,y,a,c) for a in dates if good(a) for c in dates if good(c))
                rhs=sum(mu(p)*mu(q)*sum(s*t*hist(x,y,a,c) for a in ev[p] for c in ev[q]) for p in P for q in P)
                require(lhs==rhs);counts['signed_average']+=1
print(json.dumps(counts,sort_keys=True))
