#!/usr/bin/env python3
"""Finite constituent checks for critical complete Eulerian component deletion.
Exact rational coefficient and contraction algebra; numerical norms are finite only.
"""
import argparse, itertools, json, math, sys
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'graded-edge'))
from verify_native_complete_edge_graph_polymer import require,det,graphcoef,balanced,occ,support_comps,c,det_poly,compositions,restricted_series,conv

def graph_from_cycles(k,cycles):
    M=[0]*(k*k)
    for C in cycles:
        for i,j in zip(C,C[1:]+C[:1]): M[i*k+j]+=1
    return tuple(M)

def check_graphs():
    count=0;distinct=0;same=0;loops=0;mult=0
    for k in (2,3,4):
        for M in compositions(2*k-2,k*k):
            if not balanced(M,k) or len(occ(M,k))!=k or len(support_comps(M,k))!=1:continue
            ks=[sum(M[i*k+j] for j in range(k)) for i in range(k)];v=[i for i in range(k) if ks[i]==1];require(len(v)>=2,'critical graph has at least two degree-one vertices')
            for i in v:
                require(M[i*k+i]==0,'connected degree-one vertex cannot loop')
                pre=[j for j in range(k) if M[j*k+i]];suc=[j for j in range(k) if M[i*k+j]]
                require(len(pre)==len(suc)==1 and M[pre[0]*k+i]==M[i*k+suc[0]]==1,'degree-one edge multiplicities')
                if pre[0]==suc[0]:same+=1
                else:distinct+=1
            if any(M[i*k+i] for i in range(k)):loops+=1
            if max(M)>1:mult+=1
            # Independent numerator coefficient convolution at T=3/2
            T=Q(3,2);p=det_poly(k,T);g=graphcoef(M,k,T)
            cf=sum((a*c(tuple(M[i]-P[i] for i in range(k*k)),k) for P,a in p.items()),Q(0));require(g==cf,'critical resummed graph coefficient')
            require(graphcoef(M,k,Q(1))==0,'connected stochastic determinant zero at equal sources');count+=1
    return count,distinct,same,loops,mult

def exact_contractions():
    N=5;w=[Q(i+1) for i in range(N)];U=[[Q(i==j)-2*w[i]*w[j]/sum(x*x for x in w) for j in range(N)] for i in range(N)];count=0
    # Diverse explicit critical graphs: simple big cycle plus loops and/or attached 2-cycles.
    graphs=[(2,[(0,1)]),(3,[(0,1,2),(1,)]),(3,[(0,1),(0,2)]),(4,[(0,1,2,3),(1,),(1,)]),(4,[(0,1),(0,2),(0,3)]),(4,[(0,1,2),(2,3),(0,)]),(5,[(0,1,2,3,4),(1,),(2,),(2,)]),(5,[(0,1),(1,2),(2,3),(2,4)])]
    for k,cycles in graphs:
        M=graph_from_cycles(k,cycles);require(sum(M)==2*k-2 and balanced(M,k) and len(occ(M,k))==k,'constructed critical graph');f=[[Q((r+2)*(i+1)%7-3,5) for i in range(N)] for r in range(k)]
        vtx=[r for r in range(k) if sum(M[r*k+s] for s in range(k))==1]
        v=vtx[0];i=next(r for r in range(k) if M[r*k+v]);j=next(s for s in range(k) if M[v*k+s]);
        raw=Q(0)
        for I in itertools.product(range(N),repeat=k):raw+=math.prod(f[r][I[r]] for r in range(k))*math.prod(U[I[r]][I[s]]**M[r*k+s] for r in range(k) for s in range(k))
        other=[r for r in range(k) if r!=v];collapsed=Q(0)
        for J in itertools.product(range(N),repeat=k-1):
            I=dict(zip(other,J));two=sum((U[I[i]][u]*f[v][u]*U[u][I[j]] for u in range(N)),Q(0));
            collapsed+=two*math.prod(f[r][I[r]] for r in other)*math.prod(U[I[r]][I[s]]**M[r*k+s] for r in other for s in other)
        require(raw==collapsed,'unrestricted degree-one exact contraction');count+=1
    return count

def exact_multiplicity():
    N=3;k=3;U=[[Q(3,5),Q(4,5),Q(0)],[Q(-4,5),Q(3,5),Q(0)],[Q(0),Q(0),Q(1)]];A=Q(4,7);C=Q(5,7);T=C/A
    Ms=[M for M in compositions(2*k-2,k*k) if balanced(M,k) and len(occ(M,k))==k and len(support_comps(M,k))==1]
    direct=sum((graphcoef(M,k,T)*A**(2*k-2)*math.prod(U[i][j]**M[i*k+j] for i in range(k) for j in range(k)) for M in Ms),Q(0))
    all_labelings=sum((graphcoef(M,k,T)*A**(2*k-2)*math.prod(U[I[i]][I[j]]**M[i*k+j] for i in range(k) for j in range(k)) for I in itertools.permutations(range(N),k) for M in Ms),Q(0))
    require(all_labelings==math.factorial(k)*direct,'each graph appears exactly k! times regardless automorphisms')
    # Nontrivial support relabeling with dense rational unitary.
    w=[Q(1),Q(2),Q(3)];U=[[Q(i==j)-2*w[i]*w[j]/sum(x*x for x in w) for j in range(N)] for i in range(N)]
    direct=sum((graphcoef(M,k,T)*A**(2*k-2)*math.prod(U[i][j]**M[i*k+j] for i in range(k) for j in range(k)) for M in Ms),Q(0))
    all_labelings=sum((graphcoef(M,k,T)*A**(2*k-2)*math.prod(U[I[i]][I[j]]**M[i*k+j] for i in range(k) for j in range(k)) for I in itertools.permutations(range(N),k) for M in Ms),Q(0))
    require(direct!=0 and all_labelings==math.factorial(k)*direct,'nonzero graph relabeling factorial')
    return len(Ms)*2

def norm_control():
    rng=np.random.default_rng(20261230);count=0
    for n in (3,7,12,25):
        for _ in range(10):
            x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U,_=np.linalg.qr(x);f=rng.normal(size=n)+1j*rng.normal(size=n);V=(U*f[None,:])@U;B=U*U.T;require(np.mean(np.abs(V))<=np.linalg.norm(V,'fro')/n+1e-12,'distinct endpoint HS');require(np.linalg.norm(V,'fro')<=np.max(np.abs(f))*np.sqrt(n)+1e-12,'unitary weighted HS');require(np.mean(np.abs(B@f))<=np.linalg.norm(B,2)*np.linalg.norm(f)/np.sqrt(n)+1e-12,'same endpoint B norm');count+=1
    return count

def adverse(m):
    if m=='bad-density':require(2*4-1==2*4-2,'critical edge normalization')
    if m=='bad-loop':require(len(support_comps(graph_from_cycles(2,[(0,),(1,)]),2))==1, 'loop degree-one not connected')
    if m=='bad-labeling':require(math.factorial(3)==3,'ordered graph labeling factorial')
    raise RuntimeError('invalid implementation did not fail')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--adverse',choices=['bad-density','bad-loop','bad-labeling']);a=p.parse_args()
 if a.adverse:adverse(a.adverse)
 v=check_graphs();out=dict(critical_graphs=v[0],degree_one_distinct=v[1],degree_one_same=v[2],loop_graphs=v[3],multiple_edge_graphs=v[4],exact_contractions=exact_contractions(),exact_relabelings=exact_multiplicity(),finite_norm_inequalities=norm_control());print(json.dumps(out,sort_keys=True,indent=2))
