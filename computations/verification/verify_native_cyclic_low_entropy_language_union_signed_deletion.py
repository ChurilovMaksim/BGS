if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools, json, random

def subsets(xs):
    for k in range(1,len(xs)+1):
        yield from itertools.combinations(xs,k)

def cyclic_clusters(starts,m,r):
    # Split at disjoint windows; full overlap is separately tagged.
    gaps=[(starts[(i+1)%len(starts)]-a)%m or m for i,a in enumerate(starts)]
    cuts=[i for i,d in enumerate(gaps) if d>=r]
    if not cuts: return None
    intervals=[]
    for cut in cuts:
        first=(cut+1)%len(starts); i=first; length=r
        while gaps[i]<r:
            length+=gaps[i]; i=(i+1)%len(starts)
        intervals.append((starts[first],length))
    return sorted(intervals)

def key(starts,labels,m,r):
    ints=cyclic_clusters(starts,m,r)
    if ints is None: return ('full',labels)
    return ('split',tuple((a,tuple(labels[(a+i)%m] for i in range(l))) for a,l in ints))

def weight(K,probs):
    z=F(1);m=len(probs)
    if K[0]=='full':
        for j,a in enumerate(K[1]): z*=probs[j][a]
    else:
        visited=set()
        for start,word in K[1]:
            for i,a in enumerate(word):
                j=(start+i)%m
                assert j not in visited
                visited.add(j);z*=probs[j][a]
    return z

rng=random.Random(20261229); probability_cases=0; coefficient_cases=0
for m in range(1,8):
    all_labels=list(itertools.product(range(2),repeat=m))
    for r in range(1,m+1):
        patterns=list(itertools.product(range(2),repeat=r))
        for mode in range(4):
            if mode==0: language=set(patterns)
            elif mode==1: language={p for p in patterns if all(not(p[j]==p[j+1]==1) for j in range(r-1))}
            else: language={p for p in patterns if rng.randrange(3)==0}
            probs=[]
            for j in range(m):
                a=F(rng.randrange(1,12),12);probs.append((a,1-a))
            direct=F(0); terms=set()
            for labels in all_labels:
                starts=tuple(j for j in range(m) if tuple(labels[(j+i)%m] for i in range(r)) in language)
                if starts:
                    w=F(1)
                    for j,a in enumerate(labels):w*=probs[j][a]
                    direct+=w
                for selected in subsets(starts):
                    terms.add((selected,key(selected,labels,m,r)))
            coeff={}
            for selected,K in terms:
                coeff[K]=coeff.get(K,0)+(-1)**(len(selected)+1)
            assert all(abs(v)<= (m if K[0]=='full' else 1) for K,v in coeff.items())
            found=sum((v*weight(K,probs) for K,v in coeff.items()),F(0))
            assert direct==found and 0<=found<=1
            probability_cases+=1; coefficient_cases+=len(coeff)

# Independent recurrence and full suffix checks over all compatible start sets.
chains=0
for m in range(1,11):
    for r in range(1,m+1):
        for xs in subsets(tuple(range(m))):
            b=[]
            for i,x in enumerate(xs):
                b.append(-1 if i==0 else -sum(b[t] for t in range(i) if x-xs[t]<r))
            cum=list(itertools.accumulate(b))
            assert set(cum)<={0,-1}
            brute=[0]*len(xs)
            for chain in subsets(xs):
                if chain[0]==xs[0] and all(y-x<r for x,y in zip(chain,chain[1:])):
                    brute[xs.index(chain[-1])]+=(-1)**len(chain)
            assert brute==b
            assert abs(sum(b[i] for i,x in enumerate(xs) if m+xs[0]-x<r))<=1
            chains+=1

# Test every inclusion-minimal circle cover and the 2m/r counting cutoff.
cover_cases=0
for m in range(1,12):
    for r in range(1,m+1):
        windows=[sum(1<<((j+i)%m) for i in range(r)) for j in range(m)]
        full=(1<<m)-1
        for js in subsets(tuple(range(m))):
            def cover(ks):
                s=0
                for k in ks:s|=windows[k]
                return s
            if cover(js)==full and all(cover([k for k in js if k!=j])!=full for j in js):
                assert len(js)*r<=2*m
                if len(js)>=3:
                    gaps=[(js[(i+1)%len(js)]-j)%m for i,j in enumerate(js)]
                    assert all(gaps[i]+gaps[(i+1)%len(gaps)]>r for i in range(len(gaps)))
                cover_cases+=1
print(json.dumps({'status':'PASS','categorical_probability_cases':probability_cases,'grouped_coefficients':coefficient_cases,'chain_cases':chains,'minimal_cyclic_covers':cover_cases},sort_keys=True))
