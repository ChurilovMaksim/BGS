"""Independent exact grid counterexample search for conditional character pullback."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools as I
import math
import collections
import random
import sympy as sp

L=sp.Matrix([[3,-4],[-2,3]])
rng=random.Random(301)

def group(gens,d,dim):
    z=(0,)*dim; out={z}; todo=[z]
    while todo:
        x=todo.pop()
        for y in gens:
            w=tuple((a+b)%d for a,b in zip(x,y))
            if w not in out:
                out.add(w);todo.append(w)
    return out

def native(m,d):
    D=L**m-sp.eye(2); inv=D.inv()
    gs=tuple(tuple(int(d*inv[i,j])%d for i in range(2)) for j in range(2))
    assert all((d*inv[i,j]).q==1 for i in range(2) for j in range(2))
    G=group(gs,d,2);det=abs(int(D.det()));assert len(G)==det
    return gs,G,det

def column(r,d):
    cs=[rng.choice([-3,-2,-1,0,1,2,3]) for i in range(r)]
    if not any(cs):
        cs[0]=1
    mat=[tuple(tuple(int(v)%d for v in row) for row in (c*L**rng.randint(-5,5)).tolist()) for c in cs]
    def C(x):
        return tuple(sum(a*b for a,b in zip(row,x))%d for block in mat for row in block)
    return cs,C

def sig(c,gens,d):
    return tuple(sum(a*b for a,b in zip(c,g))%d for g in gens)

cases=ntheta=nK=nchars=0
for r,d,periods,ncases in [(1,56,[1,2,3],100),(2,8,[1,2],100)]:
    small={m:native(m,d) for m in periods}
    dual2=list(I.product(range(d),repeat=2)); dual=list(I.product(range(d),repeat=2*r))
    for _ in range(ncases):
        m=rng.choice(periods); gs,G,_=small[m]; cs,C=column(r,d)
        others=[(rng.choice(periods),column(r,d)[1]) for _ in range(rng.randint(0,3))]
        bgens=[B(g) for n,B in others for g in small[n][0]]; B=group(bgens,d,2*r)
        K=sorted(x for x in G if C(x) in B)
        det=next(abs(c)**2 for c in cs if c)
        for n,_ in others:
            det*=small[math.gcd(m,n)][2]
        assert all(det%(d//math.gcd(d,*k))==0 for k in K)
        allpull={sig(a,gs,d):sig(a,K,d) for a in dual2}; expected=collections.defaultdict(set)
        for p,theta in allpull.items():
            expected[theta].add(p)
        bins=collections.defaultdict(collections.Counter)
        imagegens=[C(x) for x in gs]
        for a in dual:
            bins[sig(a,bgens,d)][sig(a,imagegens,d)]+=1
        for values in bins.values():
            assert len(set(values.values()))==1
            fixed={allpull[v] for v in values};assert len(fixed)==1
            assert set(values)==expected[next(iter(fixed))]
            ntheta+=1;nchars+=len(values)
        nK+=len(K);cases+=1
print('PASS',cases,'native finite multi-row pullback cases;',ntheta,'conditioning fibers;',nchars,'distinct pullback members over fibers;',nK,'K points with exact denominator divisibility')
checks=0
for r in range(1,13):
    for s in range(2*r,4*r+2):
        for p in range(s//2+1):
            u=s-2*p;b=max(0,2*r-2*p)
            for q in range(u//2+1):
                assert q-p-b<=s//2-2*r<=0;checks+=1
for n,m,p,q in I.product(range(1,16),range(1,16),range(1,6),range(1,6)):
    assert math.gcd(p*n,q*m)<=p*q*math.gcd(n,m);checks+=1
print('PASS',checks,'integer exponent/ratio checks')
