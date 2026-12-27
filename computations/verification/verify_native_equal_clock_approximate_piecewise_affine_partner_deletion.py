#!/usr/bin/env python3
"""Finite constituent checks of actual bare root fibers, bidirectional
cell-tuple packing, and approximate Fourier-statistic/entropy margins.
No simulation of native Gibbs tails or of unmarked complex phases."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import defaultdict,deque
import math,json,random
import numpy as np
L=np.array([[3,-4],[-2,3]],dtype=np.int64);Bfam=[np.array(x,dtype=np.int64) for x in (((-1,0),(0,-1)),((1,-2),(-1,1)),((1,0),(0,-1)),((-1,0),(0,1)),((-1,2),(1,-1)))];I=np.eye(2,dtype=np.int64)
def roots(m):
    B=np.linalg.matrix_power(L,m)-I;D=abs(int(B[0,0]*B[1,1]-B[0,1]*B[1,0]));gens=((int(B[1,1])%D,-int(B[1,0])%D),(-int(B[0,1])%D,int(B[0,0])%D));S={(0,0)};q=deque(S)
    while q:
        x=q.popleft()
        for g in gens:
            y=((x[0]+g[0])%D,(x[1]+g[1])%D)
            if y not in S:S.add(y);q.append(y)
    assert len(S)==D;return D,np.array(sorted(S),dtype=np.int64)

def fiber_controls():
    rng=np.random.default_rng(625);cases=0;pairs=0;worst=0
    for m in (2,3,4):
        D,G=roots(m);n=len(G);orbits=np.array([G@np.linalg.matrix_power(L,j).T%D for j in range(m)])
        for _ in range(5):
            bx=[Bfam[int(a)] for a in rng.integers(0,len(Bfam),size=m)];a0,b0=rng.integers(0,n,size=2);v=np.array([(orbits[j,b0]-bx[j]@orbits[j,a0])%D for j in range(m)])
            masks=np.zeros((n,n),dtype=np.uint16);tol=max(0,D//500)
            for j in range(m):
                target=(orbits[j]@bx[j].T+v[j])%D
                diff=(orbits[j,None,:,:]-target[:,None,:])%D;diff=np.minimum(diff,D-diff);bad=np.max(diff,axis=2)>tol;masks|=bad.astype(np.uint16)<<j
            assert masks[a0,b0]==0
            # fixed physical cells of sup diameter <1/20, integer exact indexing
            cell=(orbits*80)//D;cell=cell[:,:,0]*80+cell[:,:,1];K=80**2
            for E in np.unique(masks):
                cols=[j for j in range(m) if int(E)&(1<<j)];xx,yy=np.where(masks==E)
                A=defaultdict(set);B=defaultdict(set)
                for x,y in zip(xx,yy):
                    cy=tuple(int(cell[j,y]) for j in cols);cx=tuple(int(cell[j,x]) for j in cols)
                    assert cy not in A[x] and cx not in B[y];A[x].add(cy);B[y].add(cx)
                assert max((len(t) for t in A.values()),default=0)<=K**len(cols)
                assert max((len(t) for t in B.values()),default=0)<=K**len(cols)
                worst=max(worst,max((len(t) for t in A.values()),default=0));cases+=1;pairs+=len(xx)
    return cases,pairs,worst

def margin_entropy_controls():
    rng=random.Random(72);n=0;nn=0
    for _ in range(360):
        q=rng.randrange(1,30);k=rng.randrange(1,10);eps=rng.random()*1e-4;D=[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for j in range(q)];x=[rng.random() for j in range(q)];y=[a+rng.uniform(-eps,eps) for a in x]
        sz=sum((d.conjugate()*complex(math.cos(2*math.pi*k*a),-math.sin(2*math.pi*k*a))).real for d,a in zip(D,x));sy=sum((d.conjugate()*complex(math.cos(2*math.pi*k*a),-math.sin(2*math.pi*k*a))).real for d,a in zip(D,y));assert abs(sz-sy)<=2*math.pi*k*eps*sum(abs(d) for d in D)+1e-10;n+=1
    for m,K in product(range(2,81),(2,8,64,1000)):
        for et in (.02,.05,.1,.2):
            s=sum(math.comb(m,k)*K**k for k in range(math.floor(et*m)+1));entropy=-et*math.log(et)-(1-et)*math.log(1-et);assert math.log(s)<=math.log(m+1)+m*(entropy+et*math.log(K))+1e-10;nn+=1
    return n,nn
if __name__=='__main__':
    n,p,w=fiber_controls();a,e=margin_entropy_controls();print(json.dumps({'exact_bidirectional_fiber_bad_sets':n,'root_pairs':p,'max_observed_fiber':w,'fourier_lipschitz_controls':a,'unknown_bad_entropy_controls':e,'status':'PASS'},sort_keys=True))
