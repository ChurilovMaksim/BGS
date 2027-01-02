from itertools import product
from fractions import Fraction
import math,json
from collections import Counter
res=dict(window=0,grid=0,degree=0,arc=0,gap=0,rot=0,ie=0)
def partition(m,w):
    B=m//w; return [tuple(range(i*w,(i+1)*w if i<B-1 else m)) for i in range(B)]
def rotate(p,a,m): return [tuple((t+a)%m for t in s) for s in p]
for ell in (1,2,3):
    for m in range(8*ell,13*ell):
        p=partition(m,ell)
        for a,b in product(range(m),repeat=2):
            A=rotate(p,a,m)
            W={(b+t)%m for t in range(4*ell)}
            if not any(set(I)<=W for I in A): raise ValueError('window')
            res['window']+=1
        p=partition(m,4*ell)
        if min(map(len,p))<4*ell or max(map(len,p))>8*ell: raise ValueError('partition')
        for a,b in [(0,0),(1,2),(m-1,m-1)]:
            P,Q=rotate(p,a,m),rotate(p,b,m)
            grids=[tuple(product(I,J)) for I in P for J in Q]
            O=sum(grids,())
            if len(O)!=m*m or len(set(O))!=m*m: raise ValueError('all edges')
            res['grid']+=1
            base=sum((tuple(product(I,J)) for I in p for J in p),())
            if O!=tuple(((x+a)%m,(y+b)%m) for x,y in base): raise ValueError('shift')
            res['rot']+=1
            K=min(128*ell*ell,m*m-1)
            for i in range(0,m*m,max(1,m//4)):
                A=[O[(i+j)%len(O)] for j in range(1,K+1)]
                if max(max(Counter(z[s] for z in A).values(),default=0) for s in (0,1))>80*ell: raise ValueError('degree')
                res['degree']+=1
                pts=[O[i]]+A
                for shore in (0,1):
                    if not all(min((z[shore]-O[i][shore])%m,(O[i][shore]-z[shore])%m)<=80*ell for z in pts): raise ValueError('arc')
                    res['arc']+=1
            for pick in product((0,-1),repeat=len(grids)):
                S=[O.index(g[k]) for g,k in zip(grids,pick)]
                S=sorted(S)
                G=[(S[(i+1)%len(S)]-t)%len(O) or len(O) for i,t in enumerate(S)]
                if sum(G)!=len(O) or max(G)>128*ell*ell: raise ValueError('gap')
                res['gap']+=1
for B in range(1,4):
 for M in range(1,3):
  for vals in product((Fraction(0),Fraction(1,2),Fraction(1)),repeat=B*M):
   exact=1-math.prod(1-x for x in vals)
   s=Fraction(0)
   for mask in range(1,1<<(B*M)):
    k=mask.bit_count()
    s+=(-1)**(k+1)*math.prod(v for i,v in enumerate(vals) if mask>>i&1)
   if exact!=s: raise ValueError('ie')
   res['ie']+=1
print(json.dumps(res,sort_keys=True))
