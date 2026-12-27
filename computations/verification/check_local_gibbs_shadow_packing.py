#!/usr/bin/env python3
"""Exact graph packing, variable-lag and short-lag reconstruction controls.
No synthetic finite word test establishes the analytic Gibbs pressure bound.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from random import Random
import json

def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def mm(A,B):return tuple(tuple(sum(a*b for a,b in zip(row,c)) for c in zip(*B)) for row in A)
def eye(d):return tuple(tuple(Q(int(i==j)) for j in range(d)) for i in range(d))
def inverse(A):
    d=len(A);M=[list(map(Q,A[i]))+list(eye(d)[i]) for i in range(d)]
    for k in range(d):
        p=next(i for i in range(k,d) if M[i][k])
        M[k],M[p]=M[p],M[k]
        v=M[k][k];M[k]=[a/v for a in M[k]]
        for i in range(d):
            if i==k:continue
            u=M[i][k]
            M[i]=[a-u*b for a,b in zip(M[i],M[k])]
    return tuple(tuple(r[d:]) for r in M)
def pw(A,n):
    if n<0:return pw(inverse(A),-n)
    B=eye(len(A))
    for _ in range(n):B=mm(B,A)
    return B
def diff_id(A):return tuple(tuple(a-int(i==j) for j,a in enumerate(row)) for i,row in enumerate(A))
def tor(x):return tuple(a%1 for a in x)
def center(x):return tuple((a+Q(1,2))%1-Q(1,2) for a in x)

def graph_controls():
    rng=Random(18761881);ncase=0;total_chunks=0;maxin=0;maxout=0
    def trial(m,r,s,candidates):
        nonlocal ncase,total_chunks,maxin,maxout
        segs=[];targets=[]
        for i,t,k,j in candidates:
            segs.append({(i,(t+v)%m) for v in range(s)})
            targets.append({(k,(t+j+v)%m) for v in range(s)})
        n=len(segs)
        assert all(not segs[i]&targets[i] for i in range(n))
        assert all(not segs[i]&segs[j] for i in range(n) for j in range(i))
        out=[{j for j in range(n) if targets[i]&segs[j]} for i in range(n)]
        inc=[{i for i in range(n) if j in out[i]} for j in range(n)]
        assert all(len(q)<=2 for q in out)
        maxin=max(maxin,max(map(len,inc),default=0));maxout=max(maxout,max(map(len,out),default=0))
        adj=[out[i]|inc[i] for i in range(n)]
        todo=set(range(n));kept=set()
        while todo:
            k=min(todo,key=lambda i:(len(adj[i]&todo),i))
            assert len(adj[k]&todo)<=6
            kept.add(k);todo-=adj[k]|{k}
        assert 7*len(kept)>=n
        missing=set().union(*(segs[i] for i in kept))
        seen_targets=set().union(*(targets[i] for i in kept))
        assert not missing&seen_targets and len(missing)==s*len(kept)
        ncase+=1;total_chunks+=n
    for _ in range(600):
        r=rng.randint(1,4);m=rng.randint(10,100);s=rng.randint(1,max(1,m//8))
        candidates=[]
        for i in range(r):
            t0=rng.randrange(m)
            for c in range(m//s):
                if rng.randrange(3)==0:continue
                t=(t0+c*s)%m;k=rng.randrange(r)
                js=[j for j in range(m) if k!=i or min(j,m-j)>=2*s]
                if not js:continue
                j=rng.choice(js);candidates.append((i,t,k,j))
        trial(m,r,s,candidates)
    # Huge indegree (all targets land on one source), small outdegree.
    m=80;s=2;r=2
    trial(m,r,s,[(0,t,1,(-t)%m) for t in range(0,m,s)]+[(1,0,0,0)])
    assert maxin>=40 and maxout<=2
    return dict(graph_cases=ncase,source_chunks=total_chunks,max_indegree=maxin,max_outdegree=maxout)

def finite_grid(A,m,D):
    B=pw(A,m);d=len(A)
    return [tuple(Q(x,D) for x in v) for v in product(range(D),repeat=d)
            if all(t.denominator==1 for t in sub(mv(B,tuple(Q(x,D) for x in v)),
                                                 tuple(Q(x,D) for x in v)))]

def inverse_controls():
    native=((3,-4),(-2,3));cat=((2,1),(1,1));negative=((-2,-1),(-1,-1))
    J=((2,1,1,0),(1,1,0,1),(0,0,2,1),(0,0,1,1))
    systems=[(native,2,8),(native,3,14),(native,4,48),(cat,3,4),(negative,2,5),(J,3,16)]
    ncase=nonzero=vertices=negative_lags=0;pts=0
    for A,m,D in systems:
        d=len(A);G=finite_grid(A,m,D);pts+=len(G)
        for jj in range(1,m):
            j=jj if jj<=m//2 else jj-m
            dlag=abs(j);B=pw(A,j);inv=inverse(diff_id(B))
            assert mm(inv,diff_id(B))==eye(d)
            for x in G:
                # Any time may be the source start (G is L-invariant).
                u=center(sub(mv(B,x),x));y=u;ell=0
                for l in range(1,m+1):
                    y=mv(A,y)
                    if y!=center(y):break
                    ell=l
                if not ell:continue
                r=mv(inv,u);z=sub(x,r)
                assert tor(mv(pw(A,dlag),z))==tor(z)
                assert tor(add(z,r))==tor(x)
                for k in range(ell+1):
                    A_k=pw(A,k)
                    uk=mv(A_k,u)
                    assert uk==center(uk)
                    assert mv(A_k,r)==mv(inv,uk)
                    assert tor(add(mv(A_k,z),mv(A_k,r)))==tor(mv(A_k,x))
                    vertices+=1
                nonzero+=int(any(u))
                negative_lags+=int(j<0)
                ncase+=1
    assert nonzero>0 and negative_lags>0
    return dict(exact_grid_periodic_points=pts,short_lag_reconstructions=ncase,
                nonzero_displacements=nonzero,negative_lags=negative_lags,run_vertex_equalities=vertices)

def weighted_binary_control():
    """Abstract finite Bernoulli model only, checking the local deletion budget."""
    m=8;p=(Q(2,3),Q(1,3))
    # Two tapes, target choices share a fixed observed tape interval.
    D={0,1,4,5};pairs={0:1,1:2,4:1,5:2}
    assert len(D)==4
    full=Q(0);direct=Q(0)
    for x in product((0,1),repeat=m):
        for y in product((0,1),repeat=m):
            w=Q(1)
            for v in x+y:w*=p[v]
            full+=w
            if all(x[t]==y[u] for t,u in pairs.items()):direct+=w
    assert full==1
    assert direct<=p[0]**len(D)
    # The forbidden identity case has weight 1 at every support length.
    return dict(abstract_weight=str(direct),local_bound=str(p[0]**len(D)),identity_weight=str(full))
if __name__=="__main__":
    print(json.dumps({**graph_controls(),**inverse_controls(),**weighted_binary_control()},
                     sort_keys=True,indent=2))
