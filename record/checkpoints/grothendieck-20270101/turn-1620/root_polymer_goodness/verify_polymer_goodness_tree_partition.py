#!/usr/bin/env python3
from itertools import combinations, product
from fractions import Fraction as F
from math import prod, comb, factorial
import random, json
rng=random.Random(31071)
counts={}
def ck(k,v=True):
    if not v: raise AssertionError(k)
    counts[k]=counts.get(k,0)+1

def forest(n,es,inds):
    roots=list(range(n))
    def get(x):
        while roots[x]!=x:
            roots[x]=roots[roots[x]]; x=roots[x]
        return x
    T=[]
    for i in sorted(inds):
        a,b=es[i]; a,b=get(a),get(b)
        if a!=b: roots[a]=b; T.append(i)
    return tuple(T),len({get(j) for j in range(n)})
def optional(n,es,T):
    return tuple(i for i in range(len(es)) if i not in T and forest(n,es,tuple(T)+(i,))[0]==T)
def subsets(xs):
    for mask in range(1<<len(xs)):
        yield tuple(x for j,x in enumerate(xs) if mask>>j&1)

def graph_data(n):
    es=tuple(combinations(range(n),2)); groups={}
    for E in subsets(tuple(range(len(es)))):
        T,c=forest(n,es,E)
        if c==1: groups.setdefault(T,set()).add(E)
    ck('cayley',len(groups)==n**(n-2))
    for T,E in groups.items():
        opt=optional(n,es,T)
        ref={tuple(sorted(T+X)) for X in subsets(opt)}
        ck('tree_interval_exact',E==ref)
        counts['connected_graphs_partitioned']=counts.get('connected_graphs_partitioned',0)+len(E)
    return es,groups

for n in range(2,7):
    es,G=graph_data(n)
    if n==6: continue
    for _ in range(8):
        B=[F(rng.randrange(8),7) for e in es]
        raw=sum((-1)**len(E)*prod(B[j] for j in E) for cl in G.values() for E in cl)
        tree=(-1)**(n-1)*sum(prod(B[j] for j in T)*prod(1-B[j] for j in optional(n,es,T)) for T in G)
        bound=sum(prod(B[j] for j in T) for T in G)
        ck('rational_connected_identity',raw==tree)
        ck('rational_tree_bound',abs(tree)<=bound)

def parts(xs):
    if not xs: yield []; return
    a,*tail=xs
    for P in parts(tail):
        yield [(a,)]+P
        for i in range(len(P)):
            yield P[:i]+[(a,)+P[i]]+P[i+1:]

def eval_words(laws,fn):
    return sum(prod(laws[i][w] for i,w in enumerate(W))*fn(W) for W in product(*(range(len(L)) for L in laws)))

for n in range(2,6):
    es,G=graph_data(n)
    for _ in range(4):
        laws=[]; selfb=[]
        for i in range(n):
            v=[rng.randrange(1,6) for _ in range(3)]; laws.append([F(x,sum(v)) for x in v]); selfb.append([F(rng.randrange(4),100) for _ in range(3)])
        def B(i,j,a,b): return F(1+((i+j)%3),100)*(a==b)
        eta=F(3,100)
        aa=[sum(laws[i][w]*(1-selfb[i][w]) for w in range(3)) for i in range(n)]
        for x in aa: ck('self_mass',x>=1-eta)
        Lp=[[laws[i][w]*(1-selfb[i][w])/aa[i] for w in range(3)] for i in range(n)]
        etp=eta/(1-eta)
        for i,j in es:
            for b in range(3):
                ck('directed_cap_left',sum(Lp[i][a]*B(i,j,a,b) for a in range(3))<=etp)
                ck('directed_cap_right',sum(Lp[j][a]*B(i,j,b,a) for a in range(3))<=etp)
        def raw_fn(W): return prod(1-selfb[i][W[i]] for i in range(n))*prod(1-B(i,j,W[i],W[j]) for i,j in es)
        raw=eval_words(laws,raw_fn)
        weights={}
        for r in range(2,n+1):
            for S in combinations(range(n),r):
                local=tuple(combinations(range(r),2))
                graphs=[]
                for E in subsets(tuple(range(len(local)))):
                    if forest(r,local,E)[1]==1: graphs.append(E)
                def conn(W): return sum((-1)**len(E)*prod(B(S[local[t][0]],S[local[t][1]],W[local[t][0]],W[local[t][1]]) for t in E) for E in graphs)
                ws=eval_words([Lp[i] for i in S],conn)
                weights[S]=ws
                ck('conditional_tree_polymer_weight',abs(ws)<=r**(r-2)*etp**(r-1))
        pol=prod(aa)*sum(prod(weights[tuple(sorted(S))] for S in P if len(S)>1) for P in parts(list(range(n))))
        ck('full_goodness_exact_polymer_factorization',pol==raw)
        ck('zero_word_negative_probability_excluded',0<=raw<=1)

# Three pair events share the same random color: edge independence would grossly overstate cancellation.
for colors in (2,3,7,13,31):
    # all three iid uniforms, B_ij=1_{Wi=Wj}. The directed cap is 1/colors.
    eta=F(1,colors); triangle=F(1,colors**2)
    ck('correlated_triangle_tree_cap',triangle==eta**2)
    ck('adverse_edge_independence_false',triangle>eta**3)

# Exact integrated-cycle duration/label quotient with arbitrary bounded loop weights.
for k in range(2,9):
    import itertools
    A={q:F(q+1,2*q) for q in range(2,k+1)}
    z=[F(1)]+[F(0)]*k
    for q in range(2,k+1):
        e=[F(0)]*(k+1)
        for j in range(k//q+1): e[j*q]=(A[q]/q)**j/factorial(j)
        z=[sum(z[i]*e[j-i] for i in range(j+1)) for j in range(k+1)]
    cyc=0
    for pi in itertools.permutations(range(k)):
        if any(pi[i]==i for i in range(k)): continue
        seen=set(); value=F(1)
        for i in range(k):
            if i in seen: continue
            q=0;j=i
            while j not in seen: seen.add(j);q+=1;j=pi[j]
            value*=A[q]
        cyc+=value
    ck('cycle_index_exact',cyc==factorial(k)*z[k])
    for d in (1,2,4):
        for p in (k*d,k*d+3,k*d+13):
            lhs=comb(p-k*d+k-1,k-1)*cyc
            rhs=k*F(p)**(k-1)*z[k]
            ck('duration_permutation_bound',lhs<=rhs)
print(json.dumps({'status':'PASS','counts':counts},sort_keys=True))
