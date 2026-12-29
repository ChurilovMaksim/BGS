if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools,json,random

def subsets(xs):
    for k in range(1,len(xs)+1):
        yield from itertools.combinations(xs,k)

def clusters(starts,m,r,K):
    gaps=[(starts[(i+1)%len(starts)]-a)%m or m for i,a in enumerate(starts)]
    cuts=[i for i,d in enumerate(gaps) if d>r-K+1]
    if not cuts:return None
    out=[]
    for cut in cuts:
        first=(cut+1)%len(starts); i=first; length=r; chain=[0]
        while gaps[i]<=r-K+1:
            length+=gaps[i];i=(i+1)%len(starts);chain.append(length-r)
        out.append((starts[first],length,max(0,r-gaps[cut]),chain))
    return sorted(out)

def check_geometry(starts,m,r,K):
    ints=clusters(starts,m,r,K)
    original={(j+d)%m for j in starts for d in range(r)}
    if ints is None:
        assert len(original)==m
        # Every cyclic K-block starts in a selected window with enough room.
        for j in range(m):
            assert any((j-a)%m<=r-K for a in starts)
        return
    visited=[]
    for start,length,trim,chain in ints:
        assert 0<=trim<=K-2 and length>=r and length<=m+K-2
        for off in range(length-K+1):
            assert any(a<=off<=a+r-K for a in chain)
        visited.extend((start+i)%m for i in range(trim,length))
    assert len(visited)==len(set(visited)) and set(visited)==original

geo=0
for m in range(5,14):
    for K in range(2,5):
        for r in range(2*K+1,m+1):
            for starts in subsets(tuple(range(m))):
                check_geometry(starts,m,r,K);geo+=1

def key(starts,labels,m,r,K):
    ints=clusters(starts,m,r,K)
    if ints is None:return ('full',labels)
    return ('split',tuple((a,tuple(labels[(a+i)%m] for i in range(l)),trim) for a,l,trim,_ in ints))

def weight(Q,probs):
    z=F(1);m=len(probs)
    if Q[0]=='full':
        for j,a in enumerate(Q[1]):z*=probs[j][a]
    else:
        visited=set()
        for start,word,trim in Q[1]:
            for i,a in enumerate(word):
                if i<trim:continue
                j=(start+i)%m
                assert j not in visited
                visited.add(j);z*=probs[j][a]
    return z

rng=random.Random(44); cases=0; coeffs=0
for m in range(5,9):
    for K in range(2,4):
        for r in range(2*K+1,m+1):
            for mode in range(2):
                patterns=list(itertools.product(range(2),repeat=r))
                L={p for p in patterns if rng.randrange(3)==0 or mode==0}
                probs=[]
                for j in range(m):
                    a=F(rng.randrange(1,8),8);probs.append((a,1-a))
                direct=F(0); terms=set()
                for labels in itertools.product(range(2),repeat=m):
                    starts=tuple(j for j in range(m) if tuple(labels[(j+i)%m] for i in range(r)) in L)
                    if starts:
                        w=F(1)
                        for j,a in enumerate(labels):w*=probs[j][a]
                        direct+=w
                    for selected in subsets(starts):
                        terms.add((selected,key(selected,labels,m,r,K)))
                coeff={}
                for selected,Q in terms:
                    coeff[Q]=coeff.get(Q,0)+(-1)**(len(selected)+1)
                assert all(abs(v)<= (m if Q[0]=='full' else 1) for Q,v in coeff.items())
                assert sum((v*weight(Q,probs) for Q,v in coeff.items()),F(0))==direct
                cases+=1;coeffs+=len(coeff)
print(json.dumps({'status':'PASS','cluster_geometry_cases':geo,'exact_categorical_cases':cases,'grouped_coefficients':coeffs},sort_keys=True))
