#!/usr/bin/env python3
"""Independent finite tests for genuine cat quotient geometry, ordered tuple
factorization, and frozen ratio floor. Finite phase controls, not true high
clock arithmetic suppression or proof of the signed limit."""
import sys
if sys.flags.optimize or not __debug__:raise RuntimeError('optimized Python refused')
from itertools import product,combinations
from collections import Counter,deque
from math import factorial,prod,comb
from fractions import Fraction as F
import json
def ck(x,s):
    if not x:raise ArithmeticError(s)
def L(x):a,b=x;return 3*a-4*b,-2*a+3*b
def cm(x,D):return tuple(t%D for t in x)
def torus(m):
    A,B=(1,0),(0,1)
    for _ in range(m):A,B=L(A),L(B)
    a,c=1-A[0],-A[1];b,d=-B[0],1-B[1];D=abs(a*d-b*c)
    st=[(d,-c),(-b,a)];zero=(0,0);G={zero};Q=deque([zero])
    while Q:
        z=Q.popleft()
        for v in st:
            w=cm(tuple(a+b for a,b in zip(z,v)),D)
            if w not in G:G.add(w);Q.append(w)
    ck(len(G)==D,'torus determinant')
    return D,sorted(G)
def tor():
    blocks=nontrivial=pairs=0
    for m in range(1,6):
        D,G=torus(m)
        for N in (3,5,7,9,15,21,29,41):
            rad=lambda z:cm(tuple(N*a for a in z),D)
            K=[x for x in G if rad(x)==(0,0)];nontrivial+=len(K)>1
            qlab={};chain={}
            for x in G:
                y=x;orb=[];quot=[]
                for t in range(m):
                    orb.append(y);quot.append(rad(y));y=cm(L(y),D)
                ck(y==x,'cyclic root');qlab[x]=min(quot);chain[x]=min(orb)
            n=Counter(qlab.values());ck(max(n.values())<=m*len(K)<=m*N*N,'component upper')
            for x in G:
                ck(qlab[x]==qlab[cm(L(x),D)],'orbit edge inside block')
                for k in K:
                    v=cm(tuple(a+b for a,b in zip(x,k)),D)
                    ck(qlab[v]==qlab[x],'radical edge inside block');pairs+=1
            for z,k in n.items():
                y=z;orbit=set()
                for _ in range(m):orbit.add(y);y=cm(L(y),D)
                ck(k==len(K)*len(orbit),'exact quotient fiber component cardinal')
            blocks+=len(n)
    return dict(true_cat_quotient_components=blocks,actual_nontrivial_radical_group_cases=nontrivial,actual_radical_pairs=pairs)
def toys():
    nb=layers=multic=sameshore=0
    for (D,k,step,r) in [(4,2,3,3),(6,3,5,3),(8,4,3,2),(5,5,4,2),(7,1,2,2)]:
        G=list(range(D));geo={}
        for x in G:
            o={x};y=step*x%D
            while y not in o:o.add(y);y=step*y%D
            geo[x]=min(o)
        def block(x):
            o={x%k};y=step*x%k
            while y not in o:o.add(y);y=step*y%k
            return min(o)
        classes=[[x for x in G if block(x)==i]for i in sorted(set(map(block,G)))]
        z={x:(-1 if geo[x]%2 else 1)*(1+geo[x]%3) for x in G}
        def jet(W,V):
            U=tuple(W)+tuple(V)
            h=sum(U[a]!=U[b] and (U[a]-U[b])%k==0 for a,b in combinations(range(len(U)),2))
            j=sum((Counter(map(geo.get,W))&Counter(map(geo.get,V))).values())
            return j,h,prod(z[x] for x in U)
        direct=Counter()
        for w in product(G,repeat=r):
            for v in product(G,repeat=r):
                j,h,wt=jet(w,v);direct[j,h]+=wt;nb+=1;multic+=h>1
                cross=sum(x!=y and (x-y)%k==0 for x in w for y in v)
                sameshore+=h>cross
        C={(0,0,0,0):F(1)}
        for U in classes:
            local=Counter()
            for a,b in product(range(r+1),repeat=2):
                for w in product(U,repeat=a):
                    for v in product(U,repeat=b):
                        j,h,wt=jet(w,v);local[a,b,j,h]+=F(wt,factorial(a)*factorial(b))
            new=Counter()
            for (A,B,J,H),v in C.items():
                for (a,b,j,h),wt in local.items():
                    if A+a<=r and B+b<=r:new[A+a,B+b,J+j,H+h]+=v*wt
            C=new
        for j,h in product(range(r+1),range(comb(2*r,2)+1)):
            ck(factorial(r)**2*C.get((r,r,j,h),0)==direct[j,h],'full two-marker quotient orbit identity');layers+=1
        ck(sum(direct.values())==sum(z.values())**(2*r),'unrestricted residual')
    ck(multic>0 and sameshore>0,'non-witness and same-shore negatives')
    return dict(ordered_tuples=nb,exact_double_marker_cells=layers,multiple_collision_tuples=multic,same_shore_witness_controls=sameshore)
def freeze():
    ct=ang=0
    for x in map(F,(4,8,F(23,2),100,220,511,1000)):
        v0,v1=F(1),x-1
        for n in range(1,int(x//4)+1):
            R=v1/v0
            ck(R>=1 and R+1/R>=x/n-2,'exact outer root ratio without taking square roots');ct+=1
            v0,v1=v1,((x-2*n-1)*v1-n*v0)/(n+1)
    for n,rho in product(range(1,65),[F(k,16) for k in range(1,17)]):
        p=n*rho;x=n*(1+rho)**2/rho
        ck(p*x==(n+p)**2 and x>=4*p,'optimal frozen mixed radius')
        for y in (F(0),F(1,4),F(2,3),F(1)):
            ck(p-2*p*y*y+2*(n+p)*y<=2*n+p,'endpoint angular maximizer');ang+=1
    return dict(frozen_exact_larger_root_ratios=ct,optimized_frozen_complex_angle_controls=ang)
print(json.dumps(dict(scope='true finite cat geometry; synthetic signed roots for coefficient controls; no evaluation of limiting trace',**tor(),**toys(),**freeze()),indent=2,sort_keys=True))
