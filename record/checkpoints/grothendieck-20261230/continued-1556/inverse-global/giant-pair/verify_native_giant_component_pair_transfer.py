#!/usr/bin/env python3
"""Finite exact constituent checks. No asymptotic or native-map convergence claim."""
import argparse,itertools,json,math,sys
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'graded-edge'))
from verify_native_complete_edge_graph_polymer import require,det,c,balanced,support_comps,occ

def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def powers(U,m):
    n=len(U);out=[[[Q(i==j) for j in range(n)] for i in range(n)],U]
    for _ in range(2,m+1):out.append(mul(out[-1],U))
    return out

def parts(k):
    if k==0:yield ();return
    for p in parts(k-1):
        yield p+((k-1,),)
        for j in range(len(p)):yield p[:j]+(p[j]+(k-1,),)+p[j+1:]
def mu(p):return math.prod((-1)**(len(b)-1)*math.factorial(len(b)-1) for b in p)
def quot(E,p):
    f={v:i for i,b in enumerate(p) for v in b};return [(f[i],f[j],d) for i,j,d in E]
def graph_sum(E,k,P,distinct=False):
    n=len(P[1]);its=itertools.permutations(range(n),k) if distinct else itertools.product(range(n),repeat=k)
    return sum((math.prod(P[d][I[i]][I[j]] for i,j,d in E) for I in its),Q(0))
def collapse(E,k,P):
    E=list(E);V=set(range(k));steps=0
    while len(V)>1:
        v=next((v for v in V if sum(i==v for i,j,d in E)==1),None)
        if v is None:break
        a=next(e for e in E if e[1]==v);b=next(e for e in E if e[0]==v)
        require(a!=b and a[0]!=v and b[1]!=v,'degree-one isolated loop in connected graph')
        E.remove(a);E.remove(b);E.append((a[0],b[1],a[2]+b[2]));V.remove(v);steps+=1
    f={v:i for i,v in enumerate(sorted(V))};return graph_sum([(f[i],f[j],d) for i,j,d in E],len(V),P),steps

def trace_cycle_counts(k,m):
    D={}
    for I in itertools.product(range(k),repeat=m):
        if len(set(I))!=k:continue
        M=[0]*(k*k)
        for i,j in zip(I,I[1:]+I[:1]):M[i*k+j]+=1
        M=tuple(M);D[M]=D.get(M,0)+1
    return D

def derivative(M,k):
    n=[sum(M[i*k+j] for j in range(k)) for i in range(k)];P=[[Q(M[i*k+j],n[i]) for j in range(k)] for i in range(k)];H=[[Q(i==j)-P[i][j] for j in range(k)] for i in range(k)]
    require(det(H)==0,'zero component at contrast zero')
    return c(M,k)*sum((det([[(-P[i][j] if j==l else H[i][j]) for j in range(k)] for i in range(k)]) for l in range(k)),Q(0))

def check_graphs():
    checks=0;rows=0
    for k in range(1,5):
        for m in range(k,7):
            D=trace_cycle_counts(k,m);W=Q(0)
            for M,count in D.items():
                require(balanced(M,k) and len(occ(M,k))==k and len(support_comps(M,k))==1,'cycle graph connected Eulerian')
                d=derivative(M,k);require(d==Q(-count),'graph derivative single cycle coefficient');require(abs(d)<=2**(k-1)*c(M,k),'stochastic derivative bound');W+=c(M,k);checks+=1
            require(W<=math.comb(m-1,k-1)*k**m<=2**m*k**m,'row multinomial majorant');rows+=1
    return checks,rows

def check_contractions():
    U=[[Q(i==j)-Q(2*(i+1)*(j+1),30) for j in range(4)] for i in range(4)]
    graphs=[(1,[(0,0,3)]),(2,[(0,1,1),(1,0,2)]),(3,[(0,1,1),(1,2,2),(2,0,1)]),(3,[(0,1,1),(1,0,1),(0,2,2),(2,0,1)]),(4,[(0,1,1),(1,2,1),(2,3,1),(3,0,1),(0,0,2)]),(4,[(0,1,1),(1,2,1),(2,0,1),(2,3,1),(3,2,1),(0,2,1),(2,0,1)])]
    P=powers(U,8);z=0;steps=0
    for k,E in graphs:
        require(sum(abs(mu(p)) for p in parts(k))==math.factorial(k),'partition factorial mass')
        all_sum=Q(0)
        for p in parts(k):
            Eq=quot(E,p);x=graph_sum(Eq,len(p),P);y,n=collapse(Eq,len(p),P);require(x==y,'full power collapse including quotient loop');all_sum+=mu(p)*x;z+=1;steps+=n
        require(all_sum==graph_sum(E,k,P,True),'partition Mobius distinct-label contraction')
    return z,steps,len(graphs)

def check_pair():
    U=[[Q(i==j)-Q(2*(i+1)*(j+1),30) for j in range(4)] for i in range(4)];n=len(U);A=Q(3,5);P=powers(U,7);cases=0;diff=0
    for K in (1,2,3):
        f=[];b=[];g=[]
        for m in range(1,8):
            pm=sum(P[m][i][i] for i in range(n));f.append(-A**m*pm/n)
            small=Q(0);large=Q(0)
            for I in itertools.product(range(n),repeat=m):
                x=math.prod(U[i][j] for i,j in zip(I,I[1:]+I[:1]))
                if len(set(I))<=K:small+=x
                else:large+=x
            b.append(-A**m*small/n);g.append(-A**m*large/n)
            require(f[-1]==b[-1]+g[-1] and abs(f[-1])<=A**m,'exact original support partition of physical pair derivative');cases+=1
        delta=abs(sum(x*x for x in f)-sum(x*x for x in g));l1=sum(abs(x) for x in b);require(delta<=2*l1+l1*l1,'pair boundary coefficientwise l1 transfer');require(delta>0,'nonvacuous pair difference');diff+=1
    return cases,diff

def adverse(t):
    if t=='no-mobius':require(sum(mu(p) for p in parts(3))==1,'wrong partition Mobius identity')
    if t=='wrong-sign':require(derivative((1,),1)==1,'wrong single cycle derivative sign')
    if t=='omit-clock':
        U=[[Q(3,5),Q(4,5)],[Q(-4,5),Q(3,5)]];P=powers(U,3);require(graph_sum([(0,1,1),(1,0,2)],2,P)==graph_sum([(0,0,2)],1,P),'wrong collapsed clock')
    if t=='omit-cross':require(abs(Q(1)**2-Q(0)**2)<=Q(1,10),'wrong boundary pair cross term')
    raise RuntimeError('invalid implementation did not fail')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=['no-mobius','wrong-sign','omit-clock','omit-cross']);a=p.parse_args()
    if a.adverse:adverse(a.adverse)
    g,r=check_graphs();q,s,d=check_contractions();c1,c2=check_pair();print(json.dumps(dict(graph_derivative_coefficients=g,multinomial_rows=r,quotient_graph_contractions=q,degree_one_steps=s,mobius_sums=d,pair_coefficients=c1,nonvacuous_pair_differences=c2),indent=2,sort_keys=True))
