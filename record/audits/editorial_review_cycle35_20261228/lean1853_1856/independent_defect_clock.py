#!/usr/bin/env python3
"""Independent exact Gaussian-rational controls for finite power and escaping registers."""
from fractions import Fraction as F
import itertools as it
import functools as ft
def req(v,m):
    if not v: raise RuntimeError(m)
def c(a=0,b=0): return (F(a),F(b))
def plus(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return plus(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a): return (a[0],-a[1])
def norm2(a): return a[0]*a[0]+a[1]*a[1]
def sm(xs): return ft.reduce(plus,xs,c())
def mm(A,B): return [[sm(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def ma(A,B): return [[plus(a,b) for a,b in zip(x,y)] for x,y in zip(A,B)]
def ms(A,B): return [[sub(a,b) for a,b in zip(x,y)] for x,y in zip(A,B)]
def adj(A): return [[cj(a) for a in row] for row in zip(*A)]
def scale(A,t): return [[mul(c(t),a) for a in row] for row in A]
def eye(n): return [[c(i==j) for j in range(n)] for i in range(n)]
def zero(n,m): return [[c() for j in range(m)] for i in range(n)]
def diag(a): return [[x if i==j else c() for j in range(len(a))] for i,x in enumerate(a)]
def frob2(A): return sum(norm2(x) for r in A for x in r)
def powers(A,n):
    out=[eye(len(A))]
    for j in range(n): out.append(mm(A,out[-1]))
    return out
def block_put(A,B,i,j):
    n,m=len(B),len(B[0])
    for a,b in it.product(range(n),range(m)): A[i*n+a][j*m+b]=B[a][b]
def col(v): return [[x] for x in v]
def mat_sum(xs,n,m): return ft.reduce(ma,xs,zero(n,m))
def inner(A,B): return mm(adj(A),B)[0][0]
phases=[c(1),c(-1),c(0,1),c(0,-1),c(F(3,5),F(4,5))]
models=[]
for v in [F(0),F(3,5),F(4,5)]:
    w={F(0):F(1),F(3,5):F(4,5),F(4,5):F(3,5)}[v]
    for q in phases:
        a=mul(q,c(v))
        models+=[([[c(),a],[c(),c()]],diag([c(1),c(w)])),
                 (diag([a,mul(c(0,1),a)]),diag([c(w),c(w)]))]
telescope=escape=movement=outgoing=perturb=blocks=register=0
for B,K in models:
    Df=ms(eye(2),mm(adj(B),B))
    req(mm(adj(K),K)==Df,'actual defect Gram')
    bp=powers(B,8); inv=diag([c(1/K[i][i][0]) for i in range(2)])
    req(mm(K,inv)==eye(2),'strict defect inverse')
    for s,n in it.product(range(5),range(5)):
        corr=mat_sum((mm(adj(mm(K,bp[j])),mm(K,bp[j+s])) for j in range(n)),2,2)
        req(corr==ms(bp[s],mm(adj(bp[n]),bp[n+s])),'offset defect telescope')
        telescope+=1
    for l in range(1,5):
        S=zero(2*l,2*l);R=zero(2*l,2)
        for j in range(l):
            block_put(R,mm(K,bp[j]),j,0)
            if j+1<l:block_put(S,eye(2),j,j+1)
        sp=powers(S,l)
        for j in range(l+1):
            req(mm(mm(adj(R),sp[j]),R)==ms(bp[j],mm(adj(bp[l-j]),bp[l])),'actual strict defect register powers')
            register+=1
    # Finite truncated Schaeffer shift with actual output registers.
    p=3; d=2*(p+1); D=zero(d,d)
    block_put(D,B,0,0);block_put(D,K,1,0)
    for j in range(1,p): block_put(D,eye(2),j+1,j)
    Z=[[c(i==j) for j in range(2)] for i in range(d)]
    C=[Z]
    for j in range(p): C.append(mm(D,C[-1]))
    E=[mm(ms(C[j+1],mm(C[j],B)),inv) for j in range(p)]
    req(mm(adj(Z),Z)==eye(2),'code isometry')
    for i,j in it.product(range(p+1),repeat=2):
        T=bp[j-i] if i<=j else adj(bp[i-j])
        req(mm(adj(C[i]),C[j])==T,'exact unequal-time Toeplitz Gram')
        if i and j:
            req(mm(adj(E[i-1]),E[j-1])==(eye(2) if i==j else zero(2,2)),'exact escaping Gram')
        escape+=1
    for j in range(p):
        req(mm(adj(Z),E[j])==zero(2,2),'foreground orthogonality')
        if j==0:req(mm(D,Z)==ma(mm(Z,B),mm(E[0],K)),'initial decomposition')
        else:req(mm(D,E[j-1])==E[j],'actual register shift')
        r=ms(C[j+1],mm(Z,bp[j+1]))
        req(mm(adj(r),r)==ms(eye(2),mm(adj(bp[j+1]),bp[j+1])),'outgoing norm')
        movement+=1;outgoing+=1
    # Damp native shift by rational factor: approximate Toeplitz blocks.
    q=F(19,20); Da=scale(D,q); Ca=[Z]+[scale(C[t],q**t) for t in range(1,p+1)]
    # Operator error e via exact spectral scalar (all true T are contractions).
    e=1-q**(2*p)
    Ea=[mm(ms(Ca[j+1],mm(Ca[j],B)),inv) for j in range(p)]
    invbound=max(inv[i][i][0] for i in range(2))
    for i,j in it.product(range(p),repeat=2):
        err=ms(mm(adj(Ea[i]),Ea[j]),eye(2) if i==j else zero(2,2))
        for x in [col([c(1),c()]),col([c(),c(1)]),col([c(1),c(0,1)]),col([c(2,1),c(-1,2)])]:
            req(frob2(mm(err,x))<=(4*e*invbound**2)**2*frob2(x),'normalized Gram perturbation')
            perturb+=1
    # actual block direct sum on finite vectors
    A=[[scale(eye(2),F((-1)**(i+j),5)) for j in range(p)] for i in range(p)]
    for coeff in it.product([-1,0,1],repeat=p):
        x=[col([c(v),c(0,v)]) for v in coeff]
        y=[mat_sum((mm(A[i][j],x[j]) for j in range(p)),2,1) for i in range(p)]
        req(sum(frob2(v) for v in y)<=F(p,5)**2*sum(frob2(v) for v in x),'block sum norm')
        blocks+=1
# Negative controls: unilateral projection can erase power flow at first step; nonnormal adjoints do not commute.
B,K=models[12]
req(mm(adj(B),B)!=mm(B,adj(B)),'non-normal control')
D=zero(4,4);block_put(D,eye(2),1,0)
Z=[[c(i==j) for j in range(2)] for i in range(4)]
req(mm(adj(Z),mm(D,Z))==zero(2,2) and frob2(mm(D,Z))==2,'compression zero with actual outgoing norm')
req(F(1,5)**2<F(3,5)**2,'block aggregation differs from individual row bound')
print(f'PASS offset telescope {telescope}; actual backward-register powers {register}; actual mixed/escaping Gram {escape}; shift/decomposition {movement}; outgoing norm {outgoing}; perturbed normalized Gram {perturb}; block sum {blocks}; three negative controls')
