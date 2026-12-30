#!/usr/bin/env python3
"""Finite exact graph coefficients and compression-completed deletion, not native asymptotic verification."""
import argparse, itertools, math, json
from fractions import Fraction as Q
from collections import defaultdict
import numpy as np

def require(c,msg):
    if not bool(c):raise RuntimeError(msg)

def parity(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def det(M):
    n=len(M);return sum((Q(parity(p))*math.prod(M[i][p[i]] for i in range(n)) for p in itertools.permutations(range(n))),Q(0))
def compositions(m,k):
    if k==1:yield (m,);return
    for i in range(m+1):
        for p in compositions(m-i,k-1):yield (i,)+p

def balanced(M,n):return all(sum(M[i*n+j] for j in range(n))==sum(M[j*n+i] for j in range(n)) for i in range(n))
def occ(M,n):return [i for i in range(n) if sum(M[i*n+j] for j in range(n))]
def c(M,n):
    if min(M)<0 or not balanced(M,n):return Q(0)
    return Q(math.prod(math.factorial(sum(M[i*n+j] for j in range(n))) for i in range(n)),math.prod(math.factorial(v) for v in M))
def det_poly(n,T):
    d=defaultdict(Q)
    for k in range(n+1):
        for S in itertools.combinations(range(n),k):
            for p in itertools.permutations(range(k)):
                m=[0]*(n*n)
                for i in range(k):m[S[i]*n+S[p[i]]]=1
                d[tuple(m)]+=(-T)**k * parity(p)
    return d

def graphcoef(M,n,T):
    S=occ(M,n);P=[[Q(M[i*n+j],sum(M[i*n+l] for l in range(n))) for j in S] for i in S]
    return c(M,n)*det([[(Q(i==j)-T*P[i][j]) for j in range(len(S))] for i in range(len(S))])
def support_comps(M,n):
    s=set(occ(M,n));comps=[]
    while s:
        todo=[s.pop()];out=[]
        while todo:
            j=todo.pop();out.append(j)
            nxt={k for k in s if M[j*n+k] or M[k*n+j]};todo+=list(nxt);s-=nxt
        comps.append(tuple(sorted(out)))
    return comps

def exact_coeffs():
    count=0;bad=0;factor=0
    for n,maxm in ((1,9),(2,8),(3,5)):
        for T in (Q(1),Q(9,7),Q(1,2),Q(2)):
            poly=det_poly(n,T)
            for m in range(maxm+1):
                for M in compositions(m,n*n):
                    cf=sum((a*c(tuple(M[i]-K[i] for i in range(n*n)),n) for K,a in poly.items()),Q(0))
                    if not balanced(M,n):require(cf==0,'unbalanced monomial');bad+=1;continue
                    g=graphcoef(M,n,T);require(cf==g,'all edge graph determinant resummation');count+=1
                    comp=support_comps(M,n)
                    if len(comp)>1:
                        H=Q(1)
                        for S in comp:H*=graphcoef(tuple(M[i*n+j] for i in S for j in S),len(S),T)
                        require(H==g,'connected components multiply');factor+=1
    return count,bad,factor

def conv(a,b,m):return [sum((a[j]*b[k-j] for j in range(k+1)),Q(0)) for k in range(m+1)]
def restricted_series(U,S,A,C,m):
    n=len(S);num=[Q(0)]*(m+1);den=[Q(0)]*(m+1);num[0]=den[0]=Q(1)
    for k in range(1,min(n,m)+1):
        u=sum((det([[U[S[i]][S[j]] for j in I] for i in I]) for I in itertools.combinations(range(n),k)),Q(0))
        num[k]=(-C)**k*u;den[k]=(-A)**k*u
    f=[Q(1)]+[Q(0)]*m
    for k in range(1,m+1):f[k]=num[k]-sum((den[j]*f[k-j] for j in range(1,k+1)),Q(0))
    return f

def polymer_tests():
    m=6;n=3;v=[Q(1),Q(2),Q(3)];norm=sum(x*x for x in v);U=[[Q(i==j)-2*v[i]*v[j]/norm for j in range(n)] for i in range(n)];A=Q(4,7);C=Q(5,7);T=C/A
    sets=[S for k in range(1,n+1) for S in itertools.combinations(range(n),k)];B={S:[Q(0)]*(m+1) for S in sets};f=[Q(0)]*(m+1);trim=[Q(0)]*(m+1);cells=0
    for d in range(m+1):
        for M in compositions(d,n*n):
            if not balanced(M,n):continue
            v=A**d*graphcoef(M,n,T)*math.prod(U[i][j]**M[i*n+j] for i in range(n) for j in range(n));f[d]+=v
            comps=support_comps(M,n);bad=[S for S in comps if sum(M[i*n+j] for i in S for j in S)>=2*len(S)-1]
            if not bad:trim[d]+=v
            if len(comps)==1 and bad:B[bad[0]][d]+=v
            cells+=1
    require(f==restricted_series(U,tuple(range(n)),A,C,m),'independent ordinary coefficient exact')
    rhs=[Q(0)]*(m+1);families=0
    for k in range(1,len(sets)+1):
        for fam in itertools.combinations(sets,k):
            allv=[i for S in fam for i in S]
            if len(set(allv))!=len(allv):continue
            v=restricted_series(U,tuple(i for i in range(n) if i not in allv),A,C,m)
            for S in fam:v=conv(v,B[S],m)
            for j in range(m+1):rhs[j]+=(-1)**(k+1)*v[j]
            families+=1
    require([a-b for a,b in zip(f,trim)]==rhs,'complete compression-completed inclusion-exclusion')
    return cells,families

def scalar_checks():
    cnt=0
    for A,C,x,y in itertools.product((Q(1,4),Q(2,5)),(Q(1,2),Q(4,5)),(Q(-1),Q(-1,2),Q(0),Q(3,5),Q(1)),(Q(0),Q(1,3),Q(4,5))):
        if x*x+y*y>1:continue
        num=1-2*C*x+C*C*(x*x+y*y);den=1-2*A*x+A*A*(x*x+y*y)
        require(num*(1+A)**2<=den*(1+C)**2<=den*C/A*(1+A)**2,'compression scalar square bound');cnt+=1
    return cnt

def adverse(mode):
    if mode=='bad-determinant':require(graphcoef((0,1,1,0),2,Q(2))==Q(1),'two-cycle determinant sign')
    if mode=='bad-compression':require(Q(9,5)/Q(5,4)<=Q(1),'compression cannot use unit bound')
    if mode=='bad-overlap':require(len(set([0,1,1,2]))==4,'overlapping polymers excluded')
    raise RuntimeError('invalid implementation did not fail')

def main():
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=['bad-determinant','bad-compression','bad-overlap']);args=p.parse_args()
    if args.adverse:adverse(args.adverse)
    g,u,f=exact_coeffs();pc,pf=polymer_tests();print(json.dumps(dict(graph_coefficients=g,unbalanced=u,component_products=f,polymer_graphs=pc,disjoint_families=pf,scalar_compression=scalar_checks()),sort_keys=True,indent=2))
if __name__=='__main__':main()
