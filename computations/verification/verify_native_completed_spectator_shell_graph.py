if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations, product
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import comb
import json, random

def require(c, label):
    if not c: raise RuntimeError(label)

def subsets(k,r): return list(combinations(range(k),r))
def contr(A): return {A[:i]+A[i+1:]: (-1)**i for i in range(len(A))}
def dot(A,B): return sum(x*B.get(i,0) for i,x in A.items())

def gram(k,r):
    A=subsets(k,r); B=subsets(k,r+1)
    W={}
    for X in A:
        for Y in A:
            W[X,Y]=(F(int(X==Y))-F(dot(contr(X),contr(Y)),k))**2
    for X in B:
        for Y in B: W[X,Y]=F(dot(contr(X),contr(Y)),k)**2
    for X in A:
        for Y in B:
            w=-F(contr(Y).get(X,0)**2,k)
            W[X,Y]=w;W[Y,X]=w
    return {i:x for i,x in W.items() if x}

def edges(k,r, wrong=False):
    W=defaultdict(F)
    def edge(A,B,w):
        W[A,A]+=w;W[B,B]+=w;W[A,B]-=w;W[B,A]-=w
    A=subsets(k,r); B=subsets(k,r+1)
    for X in A:
        for j in range(k):
            if j not in X: edge(X,tuple(sorted((*X,j))),F(1,k))
    for Xs in (A,B):
        for X,Y in combinations(Xs,2):
            if len(set(X)^set(Y))==2: edge(X,Y,F(1 if wrong else -1,k*k))
    return {i:x for i,x in W.items() if x}

def comps(s,k):
    if k==1:
        yield (s,);return
    for i in range(s+1):
        for other in comps(s-i,k-1): yield (i,*other)

def profile(k,s,c,L):
    A={i for i,t in enumerate(c) if t==2}; B=A|{i for i,t in enumerate(c) if t==1}
    table=defaultdict(list)
    for e in comps(s,k):
        p=tuple(L+x for x in e)
        a=sum(p[i] for i in A);b=sum(p[i] for i in B)
        table[a+b].append((a,b,e))
    return table

counts=Counter(); adverse=Counter()
for k in range(2,10):
    for r in range(k):
        G=gram(k,r); E=edges(k,r)
        require(G==E, ('graph',k,r));counts['graph_exact_coefficients']+=len(G)
        for X in list(subsets(k,r))+list(subsets(k,r+1)):
            require(sum(w for (Y,Z),w in G.items() if Y==X)==0,('row',k,r,X));counts['graph_zero_rows']+=1
        if 0<r<k-1:
            require(G!=edges(k,r,True),('wrong_sign',k,r));adverse['wrong_swap_sign']+=1
for k in range(3,8):
    for s in range(1,9):
        for c in sorted(set(product(range(3),repeat=k))):
            # sort profiles by multiplicities to avoid irrelevant permutations
            if tuple(sorted(c))!=c or min(c)==max(c): continue
            L=3;tab=profile(k,s,c,L); total=comb(s+k-1,k-1)
            for q,v in tab.items():
                require(len(v)<=comb(s+k-2,k-2),('shell',k,s,c,q));counts['shell_counts']+=1
                if 1 not in c:
                    r=c.count(2); t=(q//2)-r*L
                    def choose(x,n): return comb(x+n-1,n-1) if n>0 and x>=0 else int(n==0 and x==0)
                    pred=choose(t,r)*choose(s-t,k-r) if q%2==0 else 0
                    require(pred==len(v),('parity',k,s,c,q));counts['diagonal_parity']+=1
            if c.count(0)>=2 and c.count(1)>=2:
                # Exact finite reindexing at a common shell, incl signed polynomial weights.
                i,j=c.index(1),c.index(0); i2=next(t for t,x in enumerate(c) if x==1 and t!=i);j2=next(t for t,x in enumerate(c) if x==0 and t!=j)
                t1=[int(x==i)-int(x==j) for x in range(k)];t2=[int(x==i2)-int(x==j2) for x in range(k)]
                A={i for i,t in enumerate(c) if t==2}; B=A|{i for i,t in enumerate(c) if t==1}
                def shell(q,u,v):return sum((a+u)*(b+v) for a,b,e in tab.get(q-u-v,[]))
                for q in range(min(tab),max(tab)+3):
                    # Enlarge common shell by all translated points from each of four shells.
                    S=set()
                    for u,v in product(range(2),repeat=2):
                        for a,b,e in tab.get(q-u-v,[]):S.add(tuple(e[x]+u*t1[x]+v*t2[x] for x in range(k)))
                    def reindexed(e,u,v):
                        e2=tuple(e[x]-u*t1[x]-v*t2[x] for x in range(k))
                        if min(e2)<0:return 0
                        a=sum(L+e2[x] for x in A);b=sum(L+e2[x] for x in B)
                        return (a+u)*(b+v)
                    direct=sum((-1)**(u+v)*shell(q,u,v) for u,v in product(range(2),repeat=2))
                    replay=sum(sum((-1)**(u+v)*reindexed(e,u,v) for u,v in product(range(2),repeat=2)) for e in S)
                    require(direct==replay,('two_shift',k,s,c,q));counts['double_shift_exact']+=1
                    for e in S:
                        inds=[int(all(e[x]-u*t1[x]-v*t2[x]>=0 for x in range(k))) for u,v in product(range(2),repeat=2)]
                        mixed=inds[0]-inds[1]-inds[2]+inds[3]
                        if mixed:
                            require(any(e[x] in (-1,0,1) for x in (i,j)) and any(e[x] in (-1,0,1) for x in (i2,j2)),('corner',e));counts['disjoint_boundary_corner']+=1
print(json.dumps({'counts':dict(counts),'adverse':dict(adverse),'pass':True},sort_keys=True))
